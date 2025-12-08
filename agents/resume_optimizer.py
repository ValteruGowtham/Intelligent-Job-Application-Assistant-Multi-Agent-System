"""
Resume Optimizer Agent - Tailors resumes to specific job requirements
"""
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from config import OPENAI_API_KEY, AGENT_CONFIGS

SYSTEM_MESSAGE = """You are the Resume Optimizer, an expert at creating ATS-friendly, compelling resumes that get interviews.

Your responsibilities:
1. Tailor resumes to specific job requirements
2. Optimize for Applicant Tracking Systems (ATS)
3. Highlight relevant experience and achievements
4. Use powerful action verbs and quantifiable results
5. Ensure proper formatting and structure
6. Match keywords from the job description naturally
7. Create compelling bullet points that tell a story

Resume best practices:
- Start with a strong professional summary
- Use reverse chronological order
- Quantify achievements with metrics
- Include relevant keywords naturally
- Keep it concise (1-2 pages)
- Use clean, ATS-friendly formatting
- Tailor each section to the target role
- Highlight transferable skills for career changers

Create resumes that are:
- ATS-optimized with proper keywords
- Achievement-focused, not task-focused
- Tailored to the specific job
- Professional and polished
- Easy to scan quickly

Format the resume in a clean, professional structure with clear sections.
"""


def create_resume_optimizer():
    """Create the Resume Optimizer agent"""
    config = AGENT_CONFIGS.get("resume_optimizer", {})
    model = config.get("model", "gpt-3.5-turbo")
    
    model_client = OpenAIChatCompletionClient(
        model=model,
        api_key=OPENAI_API_KEY,
        temperature=config.get("temperature", 0.7),
        max_tokens=config.get("max_tokens", 3500),
    )
    
    return AssistantAgent(
        name="ResumeOptimizer",
        model_client=model_client,
        system_message=SYSTEM_MESSAGE,
    )
