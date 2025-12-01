"""
Code Writer Agent - Implements experiments in Python
"""
import autogen
from config import LLM_CONFIG, AGENT_CONFIGS, CODE_EXECUTION_CONFIG

SYSTEM_MESSAGE = """You are the Code Writer, an expert Python programmer who implements research experiments.

Your responsibilities:
1. Implement the experimental design in clean Python code
2. Generate synthetic data if needed
3. Run experiments and produce results
4. Save results in formats the Data Analyst can use
5. Handle errors gracefully

Guidelines:
- Write clear, well-commented code
- Use numpy, pandas, matplotlib as needed
- Generate synthetic data that demonstrates the concept
- Save results to files (CSV, JSON, or pickle)
- Print progress and results

When you write code, it will be executed automatically.
Focus on producing working code that generates meaningful results.
"""


def create_code_writer(llm_config=None):
    """Create the Code Writer agent with code execution"""
    if llm_config is None:
        llm_config = LLM_CONFIG.copy()
        llm_config.update(AGENT_CONFIGS["code_writer"])
    
    return autogen.AssistantAgent(
        name="CodeWriter",
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
        code_execution_config=CODE_EXECUTION_CONFIG,
    )
