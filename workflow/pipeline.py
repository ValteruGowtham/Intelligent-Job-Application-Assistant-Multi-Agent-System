"""
Application Pipeline - Orchestrates the multi-agent job application workflow
"""
import asyncio
from typing import Dict, List
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from autogen_core import CancellationToken


class ApplicationPipeline:
    """Manages the job application workflow through multiple stages"""
    
    def __init__(self, agents: Dict[str, AssistantAgent]):
        self.agents = agents
        self.current_stage = "INIT"
        self.results = {}
        
    def run_stage(self, stage: str, participants: List[str], initial_message: str) -> str:
        """Run a single stage of the pipeline"""
        print(f"\n{'='*80}")
        print(f"STAGE: {stage}")
        print(f"{'='*80}\n")
        
        self.current_stage = stage
        
        # Get agent instances for this stage
        agent_list = [self.agents[name] for name in participants if name in self.agents]
        
        # Create team for this stage
        termination = TextMentionTermination("TERMINATE")
        team = RoundRobinGroupChat(
            participants=agent_list,
            termination_condition=termination,
            max_turns=20
        )
        
        # Run the conversation
        result = asyncio.run(self._run_team(team, initial_message))
        
        # Extract and store results
        output = self._extract_stage_result(result.messages)
        self.results[stage] = output
        return output
    
    async def _run_team(self, team, message):
        """Run the team conversation asynchronously"""
        return await team.run(task=message)
    
    def _extract_stage_result(self, messages: List) -> str:
        """Extract the key output from stage messages"""
        # Get the last substantive message from an agent
        for msg in reversed(messages):
            if hasattr(msg, 'content') and msg.content and not msg.source.startswith("User"):
                return msg.content
        return ""
    
    def get_stage_result(self, stage: str) -> str:
        """Get results from a completed stage"""
        return self.results.get(stage, "")
    
    def get_all_results(self) -> Dict[str, str]:
        """Get all stage results"""
        return self.results.copy()

