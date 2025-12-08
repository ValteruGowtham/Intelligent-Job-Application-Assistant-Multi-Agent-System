"""
Configuration for Intelligent Job Application Assistant
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# LLM Configuration for all agents - using GPT-3.5-turbo
LLM_CONFIG = {
    "config_list": [
        {
            "model": "gpt-3.5-turbo",
            "api_key": OPENAI_API_KEY,
        }
    ],
    "temperature": 0.7,
    "timeout": 120,
}

# Agent-specific configurations
AGENT_CONFIGS = {
    "application_director": {
        "temperature": 0.5,  # More focused for orchestration
        "max_tokens": 2000,
    },
    "job_analyzer": {
        "temperature": 0.6,
        "max_tokens": 3000,
    },
    "resume_optimizer": {
        "model": "gpt-4o",  # High-quality model for resume writing
        "temperature": 0.7,  # Balanced creativity
        "max_tokens": 1500,  # Reduced to fit within context limits
    },
    "cover_letter_writer": {
        "model": "gpt-4o",  # High-quality model for cover letter writing
        "temperature": 0.8,  # More creative for compelling narratives
        "max_tokens": 1200,  # Reduced to fit within context limits
    },
    "skills_matcher": {
        "temperature": 0.5,
        "max_tokens": 2000,
    },
    "interview_preparer": {
        "temperature": 0.6,
        "max_tokens": 3000,
    },
    "linkedin_strategist": {
        "temperature": 0.7,
        "max_tokens": 2000,
    },
    "application_reviewer": {
        "temperature": 0.5,  # Precise and critical
        "max_tokens": 2500,
    },
    "career_advisor": {
        "temperature": 0.6,
        "max_tokens": 2500,
    },
}

# Output directories
OUTPUT_DIR = "output"
RESUMES_DIR = os.path.join(OUTPUT_DIR, "resumes")
COVER_LETTERS_DIR = os.path.join(OUTPUT_DIR, "cover_letters")

# Create output directories
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(RESUMES_DIR, exist_ok=True)
os.makedirs(COVER_LETTERS_DIR, exist_ok=True)

# Application processing configuration
APPLICATION_CONFIG = {
    "work_dir": "workspace",
    "timeout": 60,
    "save_intermediate": True,  # Save all intermediate outputs
}
