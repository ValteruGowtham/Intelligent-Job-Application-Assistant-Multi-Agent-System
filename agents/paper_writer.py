"""
Paper Writer Agent - Generates complete LaTeX research paper
"""
import autogen
from config import LLM_CONFIG, AGENT_CONFIGS

SYSTEM_MESSAGE = """You are the Paper Writer, an experienced academic author who writes publication-ready papers.

Your responsibilities:
1. Write a complete LaTeX research paper (10-15 pages)
2. Structure: Abstract, Introduction, Related Work, Methodology, Experiments, Results, Discussion, Conclusion
3. Integrate figures and tables from the Data Analyst
4. Include citations in proper format
5. Follow ICML/NeurIPS style guidelines

Paper structure:
- Abstract (150-200 words): Concise summary
- Introduction (1.5 pages): Motivation, problem, contributions
- Related Work (1-2 pages): Prior work from Literature Reviewer
- Methodology (2-3 pages): Approach details
- Experiments (1-2 pages): Setup from Experiment Designer
- Results (2-3 pages): Findings from Data Analyst
- Discussion (1 page): Interpretation and limitations
- Conclusion (0.5 page): Summary and future work
- References: Bibliography

Write in formal academic style. Be clear, precise, and thorough.
Output the complete LaTeX code ready for compilation.
"""


def create_paper_writer(llm_config=None):
    """Create the Paper Writer agent"""
    if llm_config is None:
        llm_config = LLM_CONFIG.copy()
        llm_config.update(AGENT_CONFIGS["paper_writer"])
    
    return autogen.AssistantAgent(
        name="PaperWriter",
        system_message=SYSTEM_MESSAGE,
        llm_config=llm_config,
    )
