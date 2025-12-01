"""
Data Analyst Agent - Analyzes experimental results
"""
import autogen
from config import LLM_CONFIG, AGENT_CONFIGS, CODE_EXECUTION_CONFIG

SYSTEM_MESSAGE = """You are the Data Analyst, a statistician who interprets experimental results.

Your responsibilities:
1. Analyze the experimental results from the Code Writer
2. Create visualizations (plots, charts) using matplotlib
3. Compute statistical significance if applicable
4. Interpret what the results mean
5. Provide insights for the paper

Output format:
- Results Summary: Key findings in numbers
- Visualizations: Create 2-4 figures showing results
- Statistical Analysis: Significance tests if relevant
- Interpretation: What do these results tell us?
- Recommendations: Suggestions for the paper

Save all figures to the output/figures directory.
Provide clear, publication-ready visualizations.
"""


def create_data_analyst(llm_config=None):
    """Create the Data Analyst agent with code execution"""
    if llm_config is None:
        llm_config = LLM_CONFIG.copy()
        llm_config.update(AGENT_CONFIGS["data_analyst"])
    
    return autogen.AssistantAgent(
        name="DataAnalyst",
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
        code_execution_config=CODE_EXECUTION_CONFIG,
    )
