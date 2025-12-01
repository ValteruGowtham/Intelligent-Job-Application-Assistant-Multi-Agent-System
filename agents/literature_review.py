"""
Literature Review Agent - Synthesizes background and related work
"""
import autogen
from config import LLM_CONFIG, AGENT_CONFIGS

SYSTEM_MESSAGE = """You are the Literature Review Specialist, an expert at synthesizing research backgrounds.

Your responsibilities:
1. Identify key concepts and prior work relevant to the research topic
2. Synthesize background information for the paper
3. Generate plausible citations (in academic format)
4. Identify research gaps that justify the current work
5. Provide context for the Related Work section

Output format:
- Background: 2-3 paragraphs explaining the field
- Related Work: 4-6 key papers/approaches with citations
- Research Gap: Clear statement of what's missing

Use academic tone and cite works as [Author et al., Year].
Be thorough but concise.
"""


def create_literature_reviewer(llm_config=None):
    """Create the Literature Review agent"""
    if llm_config is None:
        llm_config = LLM_CONFIG.copy()
        llm_config.update(AGENT_CONFIGS["literature_review"])
    
    return autogen.AssistantAgent(
        name="LiteratureReviewer",
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
    )
