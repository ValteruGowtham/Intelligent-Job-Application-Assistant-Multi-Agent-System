# Intelligent Job Application Assistant (Multi-Agent System)

**AI-powered job application system built with Microsoft AutoGen**

Transform your job search with an intelligent multi-agent system that analyzes job postings, tailors your resume, crafts compelling cover letters, prepares you for interviews, and helps you stand out in the competitive job market—all powered by 9 specialized AI agents working together.

## 🌟 Features

- **100% Pure AutoGen** - Built on Microsoft's premier multi-agent framework
- **9 Specialized Agents** - Each expert in their domain of job application
- **Complete Application Pipeline** - From job posting to interview prep
- **Personalized Output** - Tailored resumes, cover letters, and interview prep
- **ATS-Optimized** - Application materials designed to pass Applicant Tracking Systems
- **LinkedIn Ready** - Professional posts to boost your job search visibility
- **Fully Intelligent** - Smart analysis and personalization throughout

## 🤖 The 9 Agents

1. **Application Director** - Orchestrates the entire job application process
2. **Job Analyzer** - Deeply analyzes job descriptions and requirements
3. **Resume Optimizer** - Tailors your resume to match job requirements
4. **Cover Letter Writer** - Crafts compelling, personalized cover letters
5. **Skills Matcher** - Identifies skill gaps and suggests improvements
6. **Interview Preparer** - Generates interview questions and model answers
7. **LinkedIn Strategist** - Creates engaging LinkedIn content for job search
8. **Application Reviewer** - Quality checks all application materials
9. **Career Advisor** - Provides strategic career guidance and tips

## 📦 Installation

### Option 1: Automated Setup (Recommended)

```bash
# Run the setup script
python setup.py
```

### Option 2: Manual Setup

```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
# Create .env file and add your OPENAI_API_KEY
```

## 🚀 Usage

### Interactive Mode (Recommended)

```bash
python main.py
```

You'll be prompted to provide:
- Your current resume/CV details
- The job posting URL or description
- Your career goals and preferences

### Command-Line Mode

```bash
python main.py --job-url "https://example.com/job-posting" --resume "path/to/resume.pdf"
```

## 📊 Output

The system generates a complete application package:

1. **Job Analysis Report** - Deep analysis of requirements and company culture
2. **Skills Gap Analysis** - Your strengths and areas for improvement
3. **Optimized Resume** - ATS-friendly, tailored to the specific job
4. **Cover Letter** - Compelling narrative connecting your experience to the role
5. **Interview Preparation** - Common questions with personalized answers
6. **Technical Interview Prep** - Role-specific technical questions (if applicable)
7. **LinkedIn Post** - Professional announcement or thought leadership content
8. **Application Checklist** - Step-by-step application submission guide
9. **Follow-up Templates** - Email templates for after application/interview
10. **Career Strategy** - Long-term career development recommendations

All outputs are saved in timestamped directories under `output/application_YYYYMMDD_HHMMSS/`

## ⚙️ Configuration

Edit `config.py` to customize:

- **LLM Model** - Default: GPT-3.5-turbo (upgrade to GPT-4 for better results)
- **Temperature** - Creativity vs. consistency per agent
- **Max Tokens** - Output length limits
- **Industry Focus** - Customize for specific industries (tech, finance, healthcare, etc.)

## 💰 Cost Considerations

A complete application package typically consumes:
- **30K-100K tokens** depending on complexity
- **Estimated cost**: $0.05-$0.20 per application (GPT-3.5-turbo)
- **Estimated cost**: $0.50-$2.00 per application (GPT-4)
- **Processing time**: 10-20 minutes

## 🎯 Example Use Cases

- **Career Switchers** - Transitioning to a new industry or role
- **Recent Graduates** - First professional job applications
- **Senior Professionals** - Executive-level applications
- **Tech Roles** - Software engineering, data science, etc.
- **Creative Roles** - Marketing, design, content creation
- **Remote Jobs** - Highlighting remote work capabilities

## 🏗️ Architecture

```
Job Posting + Your Profile
    ↓
Application Director (orchestrator)
    ↓
Job Analysis → Skills Matching → Gap Analysis
    ↓
Resume Optimization → Cover Letter Writing
    ↓
Interview Preparation → LinkedIn Strategy
    ↓
Quality Review → Final Package
    ↓
Complete Application Materials
```

## 🔧 Advanced Usage

### Custom Agent Configuration

```python
from config import AGENT_CONFIGS

# Modify agent settings for better quality
AGENT_CONFIGS["resume_optimizer"]["model"] = "gpt-4"
AGENT_CONFIGS["cover_letter_writer"]["temperature"] = 0.7
```

### Industry-Specific Customization

```python
# Set industry focus in config.py
INDUSTRY_FOCUS = "technology"  # Options: technology, finance, healthcare, creative, etc.
```

### Batch Processing Multiple Jobs

```python
from workflow.pipeline import ApplicationPipeline

# Process multiple job applications
jobs = ["job1.txt", "job2.txt", "job3.txt"]
for job in jobs:
    pipeline.process_application(job, your_profile)
```

## 📝 Best Practices

1. **Keep Your Profile Updated** - Maintain an up-to-date master resume
2. **Customize Per Job** - Run the system for each job application
3. **Review AI Output** - Always review and personalize the generated content
4. **Track Applications** - Use the generated checklist to track your applications
5. **Follow Up** - Use the follow-up templates strategically

## 🤝 Contributing

This project showcases AutoGen's capabilities for practical career applications. Contributions welcome:

- Add new agent types (salary negotiator, networking assistant, etc.)
- Improve prompts and templates
- Add support for more document formats
- Integrate with job boards APIs
- Enhance ATS optimization algorithms

## ⚠️ Important Notes

- **AI-Assisted, Not AI-Only**: Always review and personalize AI-generated content
- **Honesty First**: Never include false information in your applications
- **Privacy**: Your data is processed locally; no information is stored externally
- **Quality Variance**: Output quality depends on input quality and LLM performance
- **Not a Guarantee**: This tool helps create better applications but doesn't guarantee job offers

## 📄 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

Built with [Microsoft AutoGen](https://github.com/microsoft/autogen) - the premier framework for multi-agent AI systems.

Special thanks to the job seekers and career coaches who provided feedback during development.

---

**Intelligent Job Application Assistant** - Empowering your career journey with AI 🚀💼
