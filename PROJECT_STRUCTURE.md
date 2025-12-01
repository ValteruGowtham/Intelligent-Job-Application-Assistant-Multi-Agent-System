# Project Structure

## Intelligent Job Application Assistant (Multi-Agent System)

This document explains the organization and purpose of each component in the project.

---

## Directory Tree

```
multi-agents/
├── agents/                      # AI agent definitions
│   ├── __init__.py
│   ├── application_director.py  # Orchestrates the pipeline
│   ├── job_analyzer.py          # Analyzes job postings
│   ├── resume_optimizer.py      # Creates tailored resumes
│   ├── cover_letter_writer.py   # Writes cover letters
│   ├── skills_matcher.py        # Matches skills to requirements
│   ├── interview_preparer.py    # Prepares interview Q&A
│   ├── linkedin_strategist.py   # Creates LinkedIn content
│   ├── application_reviewer.py  # Reviews application materials
│   └── career_advisor.py        # Provides career guidance
│
├── workflow/                    # Pipeline orchestration
│   ├── __init__.py
│   ├── pipeline.py             # Main application pipeline
│   └── enhanced_pipeline.py    # Advanced pipeline features
│
├── utils/                       # Utility functions
│   ├── __init__.py
│   ├── file_manager.py         # File I/O operations
│   └── [other utilities]
│
├── output/                      # Generated application materials
│   ├── resumes/                # Resume outputs
│   ├── cover_letters/          # Cover letter outputs
│   └── application_YYYYMMDD_HHMMSS/  # Timestamped runs
│       ├── 01_job_analysis.txt
│       ├── 02_skills_gap_analysis.txt
│       ├── 03_optimized_resume.txt
│       ├── 04_cover_letter.txt
│       ├── 05_interview_preparation.txt
│       ├── 06_linkedin_content.txt
│       ├── 07_application_review.txt
│       ├── 08_career_strategy.txt
│       └── 09_application_checklist.txt
│
├── templates/                   # Document templates
│   └── [resume and cover letter templates]
│
├── workspace/                   # Temporary working directory
│
├── main.py                     # Main entry point
├── config.py                   # Configuration settings
├── setup.py                    # Installation script
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (API keys)
├── .gitignore                  # Git ignore rules
│
├── README.md                   # Main documentation
├── QUICKSTART.md              # Quick start guide
├── PROJECT_STRUCTURE.md       # This file
└── GET_STARTED.md             # Getting started guide
```

---

## Core Components

### 1. Main Entry Point

**`main.py`**
- User interface and input collection
- Pipeline orchestration
- Output management
- Error handling

**Key Functions:**
- `print_banner()` - Welcome message
- `initialize_agents()` - Creates all 9 agents
- `get_user_input()` - Collects job and profile info
- `run_application_pipeline()` - Executes the full workflow
- `main()` - Entry point

---

### 2. Configuration

**`config.py`**
- OpenAI API configuration
- Agent-specific settings (temperature, max tokens)
- Output directory paths
- Application processing settings

**Key Variables:**
- `OPENAI_API_KEY` - Your API key from .env
- `LLM_CONFIG` - Base LLM configuration
- `AGENT_CONFIGS` - Per-agent customization
- `OUTPUT_DIR` - Where files are saved
- `APPLICATION_CONFIG` - Processing settings

---

### 3. Agents (`agents/`)

Each agent is a specialized AI with a specific role:

#### **Application Director** (`application_director.py`)
- **Role**: Orchestrator
- **Responsibilities**: Coordinates all other agents, manages workflow
- **Temperature**: 0.5 (focused)
- **Max Tokens**: 2000

#### **Job Analyzer** (`job_analyzer.py`)
- **Role**: Job posting analyst
- **Responsibilities**: Deep analysis of requirements, culture, expectations
- **Temperature**: 0.6 (balanced)
- **Max Tokens**: 3000

#### **Resume Optimizer** (`resume_optimizer.py`)
- **Role**: Resume writer
- **Responsibilities**: ATS-optimized, tailored resumes
- **Temperature**: 0.7 (creative)
- **Max Tokens**: 3500

#### **Cover Letter Writer** (`cover_letter_writer.py`)
- **Role**: Storyteller
- **Responsibilities**: Compelling, personalized cover letters
- **Temperature**: 0.8 (very creative)
- **Max Tokens**: 2500

#### **Skills Matcher** (`skills_matcher.py`)
- **Role**: Skills analyst
- **Responsibilities**: Gap analysis, strength identification
- **Temperature**: 0.5 (analytical)
- **Max Tokens**: 2000

#### **Interview Preparer** (`interview_preparer.py`)
- **Role**: Interview coach
- **Responsibilities**: Questions, answers, preparation tips
- **Temperature**: 0.6 (balanced)
- **Max Tokens**: 3000

#### **LinkedIn Strategist** (`linkedin_strategist.py`)
- **Role**: Social media expert
- **Responsibilities**: LinkedIn posts, profile optimization
- **Temperature**: 0.7 (creative)
- **Max Tokens**: 2000

#### **Application Reviewer** (`application_reviewer.py`)
- **Role**: Quality assurance
- **Responsibilities**: Reviews all materials for errors and optimization
- **Temperature**: 0.5 (precise)
- **Max Tokens**: 2500

#### **Career Advisor** (`career_advisor.py`)
- **Role**: Strategic advisor
- **Responsibilities**: Career guidance, follow-up strategies
- **Temperature**: 0.6 (balanced)
- **Max Tokens**: 2500

---

### 4. Workflow (`workflow/`)

**`pipeline.py`**
- **ApplicationPipeline class**: Manages multi-stage workflow
- **Methods**:
  - `create_group_chat()` - Sets up agent conversations
  - `run_stage()` - Executes a pipeline stage
  - `_extract_stage_result()` - Extracts output from conversations
  - `get_stage_result()` - Retrieves completed stage results

**Pipeline Stages:**
1. JOB_ANALYSIS
2. SKILLS_MATCHING
3. RESUME_OPTIMIZATION
4. COVER_LETTER
5. INTERVIEW_PREP
6. LINKEDIN_STRATEGY
7. APPLICATION_REVIEW
8. CAREER_STRATEGY
9. CHECKLIST

---

### 5. Utilities (`utils/`)

**`file_manager.py`**
- **FileManager class**: Handles all file operations
- **Methods**:
  - `save_text()` - Saves text files
  - `save_json()` - Saves JSON data
  - `get_run_dir()` - Returns current output directory

---

### 6. Output (`output/`)

**Structure:**
```
output/
├── application_20231201_143022/
│   ├── 01_job_analysis.txt
│   ├── 02_skills_gap_analysis.txt
│   ├── 03_optimized_resume.txt
│   ├── 04_cover_letter.txt
│   ├── 05_interview_preparation.txt
│   ├── 06_linkedin_content.txt
│   ├── 07_application_review.txt
│   ├── 08_career_strategy.txt
│   └── 09_application_checklist.txt
├── application_20231202_091545/
└── ...
```

Each run creates a timestamped directory with all outputs.

---

## Data Flow

```
User Input (Job + Profile)
    ↓
main.py
    ↓
ApplicationPipeline
    ↓
┌─────────────────────────────────────┐
│  Stage 1: Job Analysis              │
│  Agents: Director + JobAnalyzer     │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  Stage 2: Skills Matching           │
│  Agents: Director + SkillsMatcher   │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  Stage 3: Resume Optimization       │
│  Agents: Director + ResumeOptimizer │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  Stage 4: Cover Letter              │
│  Agents: Director + CoverWriter     │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  Stage 5: Interview Prep            │
│  Agents: Director + InterviewPrep   │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  Stage 6: LinkedIn Strategy         │
│  Agents: Director + LinkedInStrat   │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  Stage 7: Application Review        │
│  Agents: Director + AppReviewer     │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  Stage 8: Career Strategy           │
│  Agents: Director + CareerAdvisor   │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  Stage 9: Checklist                 │
│  Agents: Director + CareerAdvisor   │
└─────────────────────────────────────┘
    ↓
FileManager
    ↓
Output Files (9 documents)
```

---

## Configuration Files

### `.env`
```
OPENAI_API_KEY=sk-your-key-here
```

### `requirements.txt`
```
pyautogen>=0.2.0
openai>=1.0.0
python-dotenv>=1.0.0
matplotlib>=3.7.0
numpy>=1.24.0
pandas>=2.0.0
nbformat>=5.9.0
```

---

## Customization Points

### 1. Agent Behavior
Edit `agents/*.py` to modify:
- System messages (prompts)
- Agent personalities
- Output formats

### 2. Pipeline Stages
Edit `main.py` to:
- Add/remove stages
- Change stage order
- Modify stage prompts

### 3. Model Settings
Edit `config.py` to:
- Change GPT model (3.5 vs 4)
- Adjust temperature (creativity)
- Set max tokens (length)
- Configure per-agent settings

### 4. Output Format
Edit `utils/file_manager.py` to:
- Change file naming
- Add new output formats
- Organize files differently

---

## Extension Ideas

### Add New Agents
1. Create new file in `agents/`
2. Define system message
3. Add to `AGENT_CONFIGS` in `config.py`
4. Import in `main.py`
5. Add to pipeline stages

**Example New Agents:**
- Salary Negotiator
- Networking Assistant
- Portfolio Builder
- Reference Manager
- Application Tracker

### Add New Features
- PDF generation
- Email integration
- Job board scraping
- Application tracking database
- Analytics dashboard
- A/B testing different approaches

---

## Best Practices

### Code Organization
- One agent per file
- Clear separation of concerns
- Modular, reusable components
- Comprehensive error handling

### Configuration
- Environment variables for secrets
- Centralized config file
- Per-agent customization
- Easy to modify settings

### Output Management
- Timestamped directories
- Numbered files for ordering
- Clear, descriptive filenames
- Organized by application

### Documentation
- Inline comments for complex logic
- Docstrings for all functions
- README for users
- This file for developers

---

## Troubleshooting

### Common Issues

**Import Errors:**
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt`

**API Errors:**
- Check `.env` file exists and is correct
- Verify API key is valid
- Check OpenAI account has credits

**Pipeline Errors:**
- Review agent system messages
- Check stage configurations
- Verify all agents are initialized

**Output Issues:**
- Check `output/` directory permissions
- Verify `FileManager` configuration
- Review file paths in code

---

## Development Workflow

1. **Setup**: Run `setup.py`
2. **Configure**: Edit `config.py` and `.env`
3. **Develop**: Modify agents or pipeline
4. **Test**: Run `python main.py`
5. **Review**: Check output files
6. **Iterate**: Refine based on results

---

## Technology Stack

- **Framework**: Microsoft AutoGen
- **LLM**: OpenAI GPT-3.5-turbo / GPT-4
- **Language**: Python 3.8+
- **Dependencies**: See `requirements.txt`

---

This structure provides a solid foundation for an intelligent, multi-agent job application system. Customize and extend as needed for your specific use case!
