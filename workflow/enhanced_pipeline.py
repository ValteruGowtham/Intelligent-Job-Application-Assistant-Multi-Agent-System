"""
Enhanced Research Pipeline with Iterative Revision Loops
"""
import autogen
from typing import Dict, List, Optional, Tuple
from utils.state_manager import ResearchState
from utils.quality_evaluator import QualityEvaluator


class EnhancedResearchPipeline:
    """
    Enhanced pipeline with:
    - Iterative self-correction loops
    - Quality-based acceptance criteria
    - State management and memory sharing
    """
    
    def __init__(self, agents: Dict[str, autogen.Agent], user_proxy: autogen.UserProxyAgent, research_prompt: str):
        self.agents = agents
        self.user_proxy = user_proxy
        self.state = ResearchState(research_prompt)
        self.evaluator = QualityEvaluator()
        
    def run_stage_with_revision(
        self,
        stage: str,
        participants: List[str],
        initial_message: str,
        max_iterations: Optional[int] = None
    ) -> str:
        """
        Run a stage with iterative revision until quality threshold is met
        
        Args:
            stage: Stage name
            participants: List of agent names
            initial_message: Initial prompt
            max_iterations: Maximum iterations (overrides default)
        
        Returns:
            Final accepted output
        """
        self.state.set_stage(stage)
        
        if max_iterations is None:
            max_iterations = self.evaluator.MAX_ITERATIONS.get(stage, 3)
        
        print(f"\n{'='*80}")
        print(f"STAGE: {stage}")
        print(f"{'='*80}\n")
        
        iteration = 0
        accepted = False
        final_output = ""
        
        while not accepted and iteration < max_iterations:
            iteration += 1
            self.state.increment_iteration(stage)
            
            print(f"\n--- Iteration {iteration}/{max_iterations} ---\n")
            
            # Prepare message with context
            if iteration == 1:
                message = initial_message
            else:
                # Include previous feedback for revision
                prev_output = self.state.get_stage_output(stage)
                last_revision = self.state.revision_history[-1] if self.state.revision_history else None
                
                message = f"""REVISION REQUIRED (Iteration {iteration})

Previous output did not meet quality standards.

Feedback: {last_revision['feedback'] if last_revision else 'Improve quality'}

Previous attempt:
{prev_output[:500]}...

Please revise and improve based on the feedback above.
"""
            
            # Add state context
            message += f"\n\n{self.state.get_context_summary()}"
            
            # Run the conversation
            output = self._run_conversation(stage, participants, message)
            
            # Evaluate quality
            score, criteria = self.evaluator.evaluate_stage(stage, output)
            self.state.set_quality_score(stage, score, criteria)
            self.state.save_stage_output(stage, output)
            
            print(f"\n📊 Quality Score: {score:.1f}/10")
            print(f"   Criteria: {criteria}")
            
            # Check acceptance
            should_accept, reason = self.evaluator.should_accept(stage, score, iteration)
            
            if should_accept:
                print(f"✅ ACCEPTED: {reason}")
                self.state.mark_accepted(stage)
                accepted = True
                final_output = output
            else:
                print(f"❌ REJECTED: {reason}")
                self.state.add_revision(stage, reason, f"Score {score:.1f} below threshold")
                
                if iteration < max_iterations:
                    print(f"🔄 Requesting revision...")
        
        return final_output
    
    def _run_conversation(self, stage: str, participants: List[str], message: str) -> str:
        """Run a group chat conversation"""
        agent_list = [self.agents[name] for name in participants if name in self.agents]
        agent_list.append(self.user_proxy)
        
        group_chat = autogen.GroupChat(
            agents=agent_list,
            messages=[],
            max_round=15,
            speaker_selection_method="auto",
        )
        
        manager = autogen.GroupChatManager(
            groupchat=group_chat,
            llm_config=self.agents[participants[0]].llm_config
        )
        
        # Initiate chat
        self.user_proxy.initiate_chat(manager, message=message)
        
        # Extract result
        return self._extract_result(group_chat.messages)
    
    def _extract_result(self, messages: List[Dict]) -> str:
        """Extract the key output from conversation messages"""
        # Get the last substantive message from an agent (not user_proxy)
        for msg in reversed(messages):
            if msg.get("name") != "UserProxy" and msg.get("content"):
                content = msg["content"]
                # Filter out TERMINATE messages
                if "TERMINATE" not in content:
                    return content
        return ""
    
    def get_state(self) -> ResearchState:
        """Get current pipeline state"""
        return self.state
    
    def export_state(self, filepath: str):
        """Export state to file"""
        self.state.save_to_file(filepath)


def create_enhanced_pipeline(
    agents: Dict[str, autogen.Agent],
    user_proxy: autogen.UserProxyAgent,
    research_prompt: str
) -> EnhancedResearchPipeline:
    """Create an enhanced pipeline instance"""
    return EnhancedResearchPipeline(agents, user_proxy, research_prompt)
