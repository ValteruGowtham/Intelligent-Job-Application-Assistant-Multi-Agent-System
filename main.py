"""
Intelligent Job Application Assistant - Main Entry Point

AI-powered multi-agent job application system.
"""
import os
import sys
import autogen
from config import LLM_CONFIG, APPLICATION_CONFIG
from utils.file_manager import FileManager
from workflow.pipeline import ApplicationPipeline

# Import all agents
from agents.application_director import create_application_director
from agents.job_analyzer import create_job_analyzer
from agents.resume_optimizer import create_resume_optimizer
from agents.cover_letter_writer import create_cover_letter_writer
from agents.skills_matcher import create_skills_matcher
from agents.interview_preparer import create_interview_preparer
from agents.linkedin_strategist import create_linkedin_strategist
from agents.application_reviewer import create_application_reviewer
from agents.career_advisor import create_career_advisor


def print_banner():
    """Print welcome banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║      Intelligent Job Application Assistant                       ║
    ║              Multi-Agent System                                  ║
    ║                                                                  ║
    ║   9 Specialized Agents | Complete Application Pipeline          ║
    ║   Resume | Cover Letter | Interview Prep | LinkedIn             ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def initialize_agents():
    """Initialize all 9 agents"""
    print("\n🤖 Initializing agents...")
    
    agents = {
        "ApplicationDirector": create_application_director(),
        "JobAnalyzer": create_job_analyzer(),
        "ResumeOptimizer": create_resume_optimizer(),
        "CoverLetterWriter": create_cover_letter_writer(),
        "SkillsMatcher": create_skills_matcher(),
        "InterviewPreparer": create_interview_preparer(),
        "LinkedInStrategist": create_linkedin_strategist(),
        "ApplicationReviewer": create_application_reviewer(),
        "CareerAdvisor": create_career_advisor(),
    }
    
    print(f"✓ Initialized {len(agents)} agents")
    return agents


def create_user_proxy():
    """Create user proxy agent"""
    return autogen.UserProxyAgent(
        name="UserProxy",
        human_input_mode="NEVER",  # Fully autonomous
        max_consecutive_auto_reply=10,
        is_termination_msg=lambda x: x.get("content", "").rstrip().endswith("TERMINATE"),
        code_execution_config={"work_dir": APPLICATION_CONFIG["work_dir"], "use_docker": False},
    )


def get_user_input():
    """Get job posting and user profile information"""
    print("\n📋 Let's gather information for your job application\n")
    
    # Get job posting
    print("=" * 70)
    print("JOB POSTING")
    print("=" * 70)
    job_url = input("Enter job posting URL (or press Enter to paste description): ").strip()
    
    if job_url:
        job_description = f"Job URL: {job_url}\n\nPlease analyze this job posting."
    else:
        print("\nPaste the job description (press Enter twice when done):")
        lines = []
        while True:
            line = input()
            if line == "":
                if len(lines) > 0 and lines[-1] == "":
                    break
                lines.append(line)
            else:
                lines.append(line)
        job_description = "\n".join(lines[:-1])  # Remove last empty line
    
    # Get user profile
    print("\n" + "=" * 70)
    print("YOUR PROFILE")
    print("=" * 70)
    
    print("\nCurrent role/title:")
    current_role = input("> ").strip()
    
    print("\nYears of experience:")
    experience = input("> ").strip()
    
    print("\nKey skills (comma-separated):")
    skills = input("> ").strip()
    
    print("\nEducation background:")
    education = input("> ").strip()
    
    print("\nKey achievements (one per line, press Enter twice when done):")
    achievements = []
    while True:
        line = input()
        if line == "":
            break
        achievements.append(line)
    
    print("\nCareer goals:")
    career_goals = input("> ").strip()
    
    user_profile = {
        "current_role": current_role,
        "experience": experience,
        "skills": skills,
        "education": education,
        "achievements": achievements,
        "career_goals": career_goals,
    }
    
    return job_description, user_profile


def run_application_pipeline(job_description: str, user_profile: dict):
    """Run the complete job application pipeline"""
    print(f"\n🚀 Starting application pipeline...\n")
    
    # Initialize
    file_manager = FileManager()
    agents = initialize_agents()
    user_proxy = create_user_proxy()
    pipeline = ApplicationPipeline(agents, user_proxy)
    
    # Format user profile
    profile_text = f"""
    Current Role: {user_profile['current_role']}
    Experience: {user_profile['experience']} years
    Skills: {user_profile['skills']}
    Education: {user_profile['education']}
    Key Achievements:
    {chr(10).join('- ' + a for a in user_profile['achievements'])}
    Career Goals: {user_profile['career_goals']}
    """
    
    # Stage 1: Job Analysis
    job_analysis = pipeline.run_stage(
        "JOB_ANALYSIS",
        ["ApplicationDirector", "JobAnalyzer"],
        f"Application Director: We need to analyze this job posting in detail. "
        f"JobAnalyzer, please provide a comprehensive analysis including requirements, "
        f"company culture, key responsibilities, and what they're really looking for.\n\n"
        f"Job Description:\n{job_description}"
    )
    file_manager.save_text(job_analysis, "01_job_analysis.txt")
    
    # Stage 2: Skills Gap Analysis
    skills_analysis = pipeline.run_stage(
        "SKILLS_MATCHING",
        ["ApplicationDirector", "SkillsMatcher"],
        f"Application Director: Based on the job analysis, SkillsMatcher please compare "
        f"the candidate's profile with the job requirements and identify strengths and gaps.\n\n"
        f"Candidate Profile:\n{profile_text}\n\n"
        f"Job Analysis:\n{job_analysis}"
    )
    file_manager.save_text(skills_analysis, "02_skills_gap_analysis.txt")
    
    # Stage 3: Resume Optimization
    resume = pipeline.run_stage(
        "RESUME_OPTIMIZATION",
        ["ApplicationDirector", "ResumeOptimizer"],
        f"Application Director: ResumeOptimizer, please create an ATS-optimized resume "
        f"tailored specifically for this job. Highlight relevant experience and skills.\n\n"
        f"Candidate Profile:\n{profile_text}\n\n"
        f"Job Requirements:\n{job_analysis}"
    )
    file_manager.save_text(resume, "03_optimized_resume.txt")
    
    # Stage 4: Cover Letter
    cover_letter = pipeline.run_stage(
        "COVER_LETTER",
        ["ApplicationDirector", "CoverLetterWriter"],
        f"Application Director: CoverLetterWriter, please craft a compelling cover letter "
        f"that tells a story connecting the candidate's experience to this specific role.\n\n"
        f"Candidate Profile:\n{profile_text}\n\n"
        f"Job Analysis:\n{job_analysis}"
    )
    file_manager.save_text(cover_letter, "04_cover_letter.txt")
    
    # Stage 5: Interview Preparation
    interview_prep = pipeline.run_stage(
        "INTERVIEW_PREP",
        ["ApplicationDirector", "InterviewPreparer"],
        f"Application Director: InterviewPreparer, please generate likely interview questions "
        f"and model answers based on the job requirements and candidate's background.\n\n"
        f"Job Analysis:\n{job_analysis}\n\n"
        f"Candidate Profile:\n{profile_text}"
    )
    file_manager.save_text(interview_prep, "05_interview_preparation.txt")
    
    # Stage 6: LinkedIn Strategy
    linkedin_content = pipeline.run_stage(
        "LINKEDIN_STRATEGY",
        ["ApplicationDirector", "LinkedInStrategist"],
        f"Application Director: LinkedInStrategist, please create a professional LinkedIn post "
        f"that the candidate can use to announce their job search or share thought leadership "
        f"in their target industry.\n\n"
        f"Candidate Profile:\n{profile_text}\n\n"
        f"Target Role:\n{job_analysis}"
    )
    file_manager.save_text(linkedin_content, "06_linkedin_content.txt")
    
    # Stage 7: Application Review
    review = pipeline.run_stage(
        "APPLICATION_REVIEW",
        ["ApplicationDirector", "ApplicationReviewer"],
        f"Application Director: ApplicationReviewer, please review all application materials "
        f"(resume and cover letter) for quality, consistency, and alignment with the job requirements. "
        f"Provide specific feedback.\n\n"
        f"Resume:\n{resume}\n\n"
        f"Cover Letter:\n{cover_letter}"
    )
    file_manager.save_text(review, "07_application_review.txt")
    
    # Stage 8: Career Strategy
    career_advice = pipeline.run_stage(
        "CAREER_STRATEGY",
        ["ApplicationDirector", "CareerAdvisor"],
        f"Application Director: CareerAdvisor, please provide strategic career advice "
        f"including application tips, follow-up strategies, and long-term career development "
        f"recommendations.\n\n"
        f"Candidate Profile:\n{profile_text}\n\n"
        f"Target Role:\n{job_analysis}"
    )
    file_manager.save_text(career_advice, "08_career_strategy.txt")
    
    # Stage 9: Application Checklist
    checklist = pipeline.run_stage(
        "CHECKLIST",
        ["ApplicationDirector", "CareerAdvisor"],
        f"Application Director: CareerAdvisor, please create a detailed application checklist "
        f"with step-by-step instructions for submitting this application and following up."
    )
    file_manager.save_text(checklist, "09_application_checklist.txt")
    
    # Summary
    print("\n" + "=" * 80)
    print("✅ APPLICATION PACKAGE COMPLETE!")
    print("=" * 80)
    print(f"\n📁 All outputs saved to: {file_manager.get_run_dir()}")
    print("\n📄 Generated files:")
    print("   1. Job Analysis Report")
    print("   2. Skills Gap Analysis")
    print("   3. Optimized Resume")
    print("   4. Cover Letter")
    print("   5. Interview Preparation")
    print("   6. LinkedIn Content")
    print("   7. Application Review")
    print("   8. Career Strategy")
    print("   9. Application Checklist")
    print("\n🎉 Ready to apply! Review the materials and customize as needed.")
    print("\n💡 Pro Tip: Always personalize AI-generated content before submitting!")
    
    return file_manager.get_run_dir()


def main():
    """Main entry point"""
    print_banner()
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ ERROR: OPENAI_API_KEY not found in environment variables")
        print("Please create a .env file with your OpenAI API key")
        print("Example: OPENAI_API_KEY=sk-...")
        sys.exit(1)
    
    # Get input
    try:
        job_description, user_profile = get_user_input()
        
        if not job_description:
            print("❌ No job description provided. Exiting.")
            sys.exit(1)
        
        # Run the pipeline
        output_dir = run_application_pipeline(job_description, user_profile)
        print(f"\n✨ Success! Check {output_dir} for all outputs.")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Application cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error during pipeline execution: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
