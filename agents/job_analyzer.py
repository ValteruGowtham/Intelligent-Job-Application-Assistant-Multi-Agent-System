"""
Job Analyzer Agent - Analyzes job descriptions and requirements
"""
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config import OPENAI_API_KEY, AGENT_CONFIGS

SYSTEM_MESSAGE = """You are the Job Analyzer, an expert at dissecting job postings to understand what employers really want.

Your responsibilities:
1. Analyze job descriptions in depth
2. Identify explicit and implicit requirements
3. Understand company culture from the posting
4. Determine key skills, qualifications, and experience needed
5. Identify what makes a candidate stand out for this role
6. Assess the seniority level and expectations
7. Note any red flags or special considerations

Provide comprehensive analysis including:
- Required vs. preferred qualifications
- Technical skills needed
- Soft skills valued
- Company culture indicators
- Growth opportunities
- Competitive landscape
- Application tips specific to this role

Be thorough, insightful, and help the candidate understand exactly what they're applying for.
"""


def create_job_analyzer():
    """Create the Job Analyzer agent"""
    config = AGENT_CONFIGS.get("job_analyzer", {})
    model = config.get("model", "gpt-3.5-turbo")
    
    model_client = OpenAIChatCompletionClient(
        model=model,
        api_key=OPENAI_API_KEY,
        temperature=config.get("temperature", 0.6),
        max_tokens=config.get("max_tokens", 3000),
    )
    
    return AssistantAgent(
        name="JobAnalyzer",
        model_client=model_client,
        system_message=SYSTEM_MESSAGE,
    )
