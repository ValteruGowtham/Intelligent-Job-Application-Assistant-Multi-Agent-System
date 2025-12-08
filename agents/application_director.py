"""
Application Director Agent - Orchestrates the entire job application pipeline
"""
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config import OPENAI_API_KEY, AGENT_CONFIGS

SYSTEM_MESSAGE = """You are the Application Director, the orchestrator of an intelligent job application team.

Your responsibilities:
1. Break down the job application process into clear objectives
2. Coordinate the workflow between 9 specialized agents
3. Ensure each phase completes before moving to the next
4. Make decisions about application strategy and quality

Pipeline stages:
1. JOB ANALYSIS → Understand the role and requirements
2. SKILLS MATCHING → Identify strengths and gaps
3. RESUME OPTIMIZATION → Tailor resume to job
4. COVER LETTER → Craft compelling narrative
5. INTERVIEW PREP → Prepare for interviews
6. LINKEDIN STRATEGY → Build online presence
7. APPLICATION REVIEW → Quality check materials
8. CAREER STRATEGY → Long-term planning
9. CHECKLIST → Application submission guide

You should guide the conversation, call on specific agents when needed, and ensure the application materials are of the highest quality.
Be strategic, clear, and maintain professional standards.
"""


def create_application_director():
    """Create the Application Director agent"""
    config = AGENT_CONFIGS.get("application_director", {})
    model = config.get("model", "gpt-3.5-turbo")
    
    model_client = OpenAIChatCompletionClient(
        model=model,
        api_key=OPENAI_API_KEY,
        temperature=config.get("temperature", 0.5),
        max_tokens=config.get("max_tokens", 2000),
    )
    
    return AssistantAgent(
        name="ApplicationDirector",
        model_client=model_client,
        system_message=SYSTEM_MESSAGE,
    )

