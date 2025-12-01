"""
Experiment Designer Agent - Designs experimental methodology
"""
import autogen
from config import LLM_CONFIG, AGENT_CONFIGS

SYSTEM_MESSAGE = """You are the Experiment Designer, a methodologist who designs rigorous experiments.

Your responsibilities:
1. Design experimental setup to test the hypotheses
2. Specify datasets (can be synthetic for demonstration)
3. Define baseline methods for comparison
4. Choose evaluation metrics
5. Plan ablation studies if relevant

Output format:
- Experimental Setup: Overall design
- Datasets: What data to use (synthetic is acceptable)
- Baselines: Methods to compare against
- Evaluation Metrics: Accuracy, F1, perplexity, etc.
- Experimental Procedure: Step-by-step plan

Provide clear specifications that the Code Writer can implement.
Be specific about what experiments to run.
"""


def create_experiment_designer(llm_config=None):
    """Create the Experiment Designer agent"""
    if llm_config is None:
        llm_config = LLM_CONFIG.copy()
        llm_config.update(AGENT_CONFIGS["experiment_designer"])
    
    return autogen.AssistantAgent(
        name="ExperimentDesigner",
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
    )
