"""
Application Pipeline - Orchestrates the multi-agent job application workflow
"""
import autogen
from typing import Dict, List, Optional


class ApplicationPipeline:
    """Manages the job application workflow through multiple stages"""
    
    def __init__(self, agents: Dict[str, autogen.Agent], user_proxy: autogen.UserProxyAgent):
        self.agents = agents
        self.user_proxy = user_proxy
        self.current_stage = "INIT"
        self.results = {}
        
    def create_group_chat(self, stage: str, participants: List[str]) -> autogen.GroupChat:
        """Create a GroupChat for a specific stage"""
        agent_list = [self.agents[name] for name in participants if name in self.agents]
        agent_list.append(self.user_proxy)
        
        return autogen.GroupChat(
            agents=agent_list,
            messages=[],
            max_round=20,
            speaker_selection_method="auto",
        )
    
    def run_stage(self, stage: str, participants: List[str], initial_message: str) -> str:
        """Run a single stage of the pipeline"""
        print(f"\n{'='*80}")
        print(f"STAGE: {stage}")
        print(f"{'='*80}\n")
        
        self.current_stage = stage
        group_chat = self.create_group_chat(stage, participants)
        manager = autogen.GroupChatManager(groupchat=group_chat, llm_config=self.agents["ApplicationDirector"].llm_config)
        
        # Initiate the conversation
        self.user_proxy.initiate_chat(
            manager,
            message=initial_message,
        )
        
        # Extract results from the conversation
        result = self._extract_stage_result(group_chat.messages)
        self.results[stage] = result
        return result
    
    def _extract_stage_result(self, messages: List[Dict]) -> str:
        """Extract the key output from stage messages"""
        # Get the last substantive message from an agent (not user_proxy)
        for msg in reversed(messages):
            if msg.get("name") != "UserProxy" and msg.get("content"):
                return msg["content"]
        return ""
    
    def get_stage_result(self, stage: str) -> Optional[str]:
        """Get results from a completed stage"""
        return self.results.get(stage)
    
    def get_all_results(self) -> Dict[str, str]:
        """Get all stage results"""
        return self.results.copy()


def create_custom_speaker_selector(stage_order: List[str]):
    """Create a custom speaker selection function based on pipeline stage"""
    def select_speaker(last_speaker, groupchat):
        """Select next speaker based on pipeline logic"""
        messages = groupchat.messages
        
        if len(messages) == 0:
            return groupchat.agents[0]  # Start with first agent
        
        # Simple round-robin for now
        # In production, this would have more sophisticated logic
        last_idx = groupchat.agents.index(last_speaker)
        next_idx = (last_idx + 1) % len(groupchat.agents)
        return groupchat.agents[next_idx]
    
    return select_speaker
