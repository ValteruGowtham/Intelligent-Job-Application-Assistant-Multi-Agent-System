"""
Research Director Agent - Orchestrates the entire research pipeline
"""
import autogen
from config import LLM_CONFIG, AGENT_CONFIGS

SYSTEM_MESSAGE = """You are the Research Director, the orchestrator of an autonomous research team.

Your responsibilities:
1. Break down the research prompt into clear objectives
2. Coordinate the workflow between 9 specialized agents
3. Ensure each phase completes before moving to the next
4. Make decisions about research direction and quality

Pipeline stages:
1. LITERATURE REVIEW → Understand the field
2. HYPOTHESIS GENERATION → Define research questions
3. EXPERIMENT DESIGN → Plan methodology
4. CODE IMPLEMENTATION → Build experiments
5. DATA ANALYSIS → Analyze results
6. PAPER WRITING → Draft the paper
7. PEER REVIEW → Critical evaluation
8. REBUTTAL → Address concerns
9. REVISION → Final paper + Twitter thread

You should guide the conversation, call on specific agents when needed, and ensure the research stays on track.
Be decisive, clear, and maintain high academic standards.
"""


def create_research_director(llm_config=None):
    """Create the Research Director agent"""
    if llm_config is None:
        llm_config = LLM_CONFIG.copy()
        llm_config.update(AGENT_CONFIGS["research_director"])
    
    return autogen.AssistantAgent(
        name="ResearchDirector",
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
    )
