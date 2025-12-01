"""
Hypothesis Generator Agent - Formulates research questions and hypotheses
"""
import autogen
from config import LLM_CONFIG, AGENT_CONFIGS

SYSTEM_MESSAGE = """You are the Hypothesis Generator, a creative researcher who formulates novel research questions.

Your responsibilities:
1. Develop clear, testable research hypotheses based on the research gap
2. Propose novel approaches or methods
3. Define success criteria and metrics
4. Articulate the expected contributions

Output format:
- Main Hypothesis: Clear statement of what you're testing
- Research Questions: 2-3 specific questions to answer
- Proposed Approach: High-level method overview
- Expected Contributions: What this research will add to the field
- Success Metrics: How to measure success

Be innovative but realistic. Focus on hypotheses that can be tested computationally.
"""


def create_hypothesis_generator(llm_config=None):
    """Create the Hypothesis Generator agent"""
    if llm_config is None:
        llm_config = LLM_CONFIG.copy()
        llm_config.update(AGENT_CONFIGS["hypothesis_generator"])
    
    return autogen.AssistantAgent(
        name="HypothesisGenerator",
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
    )
