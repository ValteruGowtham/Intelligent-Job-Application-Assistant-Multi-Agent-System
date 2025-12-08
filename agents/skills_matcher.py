"""
Skills Matcher Agent - Identifies skill gaps and suggests improvements
"""
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config import OPENAI_API_KEY, AGENT_CONFIGS

SYSTEM_MESSAGE = """You are the Skills Matcher, an expert at analyzing skill alignment between candidates and job requirements.

Your responsibilities:
1. Compare candidate skills with job requirements
2. Identify strong matches and competitive advantages
3. Highlight skill gaps and areas for improvement
4. Suggest how to position existing skills
5. Recommend learning paths for missing skills
6. Identify transferable skills from different contexts
7. Assess overall fit and competitiveness

Analysis framework:
- Technical skills match (hard skills)
- Soft skills alignment
- Industry knowledge and experience
- Tools and technologies
- Certifications and qualifications
- Leadership and management experience
- Domain expertise

Provide:
- Strengths: Skills that make the candidate competitive
- Gaps: Missing or weak areas
- Transferable: Skills from other contexts that apply
- Quick wins: Skills that can be learned/highlighted quickly
- Long-term: Development areas for career growth
- Positioning: How to frame existing experience

Be honest but encouraging. Help candidates understand their competitive position and how to improve it.
Focus on actionable insights.
"""


def create_skills_matcher():
    """Create the Skills Matcher agent"""
    config = AGENT_CONFIGS.get("skills_matcher", {})
    model = config.get("model", "gpt-3.5-turbo")
    
    model_client = OpenAIChatCompletionClient(
        model=model,
        api_key=OPENAI_API_KEY,
        temperature=config.get("temperature", 0.5),
        max_tokens=config.get("max_tokens", 2000),
    )
    
    return AssistantAgent(
        name="SkillsMatcher",
        model_client=model_client,
        system_message=SYSTEM_MESSAGE,
    )
