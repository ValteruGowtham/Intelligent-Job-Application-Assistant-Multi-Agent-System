# Quick Start Guide

## Intelligent Job Application Assistant

Get started in 5 minutes! This guide will help you create your first AI-powered job application package.

---

## Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- A job posting you want to apply to
- Your resume/CV information

---

## Installation

### Step 1: Run Setup

```bash
python setup.py
```

This will:
- Check Python version
- Create virtual environment
- Install dependencies
- Set up configuration files

### Step 2: Add Your API Key

1. Open the `.env` file in the project root
2. Add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

### Step 3: Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

---

## First Application

### Run the Assistant

```bash
python main.py
```

### Provide Information

You'll be prompted to enter:

1. **Job Posting**
   - Paste the job URL or description
   - Include all details from the posting

2. **Your Profile**
   - Current role and experience
   - Key skills
   - Education background
   - Notable achievements
   - Career goals

### Wait for Processing

The system will:
- Analyze the job posting (1-2 min)
- Match your skills (1 min)
- Optimize your resume (2-3 min)
- Write your cover letter (2-3 min)
- Prepare interview questions (2-3 min)
- Create LinkedIn content (1-2 min)
- Review everything (1-2 min)
- Provide career strategy (1-2 min)

**Total time: 10-20 minutes**

---

## Review Your Results

All files are saved in: `output/application_YYYYMMDD_HHMMSS/`

### Generated Files:

1. **01_job_analysis.txt** - Deep dive into the job requirements
2. **02_skills_gap_analysis.txt** - Your strengths and areas to improve
3. **03_optimized_resume.txt** - Tailored, ATS-friendly resume
4. **04_cover_letter.txt** - Personalized cover letter
5. **05_interview_preparation.txt** - Questions and model answers
6. **06_linkedin_content.txt** - Professional LinkedIn post
7. **07_application_review.txt** - Quality check feedback
8. **08_career_strategy.txt** - Strategic advice
9. **09_application_checklist.txt** - Step-by-step submission guide

---

## Next Steps

### 1. Review and Personalize

⚠️ **IMPORTANT**: Always review and customize AI-generated content!

- Add personal touches to the cover letter
- Verify all facts in the resume
- Practice interview answers in your own words
- Adjust LinkedIn post to your voice

### 2. Format for Submission

- Copy resume to a Word document or Google Doc
- Format according to the job application requirements
- Save as PDF (unless otherwise specified)
- Ensure cover letter matches company format

### 3. Apply

- Follow the checklist in `09_application_checklist.txt`
- Submit through the company's preferred method
- Save confirmation emails
- Track your application

### 4. Follow Up

- Use the follow-up templates provided
- Connect with recruiters on LinkedIn
- Post your LinkedIn content
- Continue networking

---

## Tips for Best Results

### Input Quality = Output Quality

✅ **DO:**
- Provide detailed job descriptions
- Be specific about your achievements
- Include quantifiable results
- Share your genuine career goals

❌ **DON'T:**
- Use vague or incomplete information
- Exaggerate or lie about experience
- Skip important details
- Rush through the input process

### Customization is Key

- Run the system for EACH job application
- Different jobs need different approaches
- Update your profile as you gain experience
- Refine based on what works

### Cost Management

- Use GPT-3.5-turbo for most applications ($0.05-$0.20 each)
- Upgrade to GPT-4 for important applications ($0.50-$2.00 each)
- Edit `config.py` to change models per agent

---

## Troubleshooting

### "API Key Not Found"
- Check your `.env` file exists
- Verify the key starts with `sk-`
- Ensure no extra spaces or quotes

### "Module Not Found"
- Activate the virtual environment
- Run `pip install -r requirements.txt`

### "Rate Limit Error"
- Wait a few minutes
- Check your OpenAI account has credits
- Reduce concurrent requests

### Poor Quality Output
- Provide more detailed input
- Try GPT-4 instead of GPT-3.5
- Review and manually improve results

---

## Getting Help

- Check the full README.md for detailed documentation
- Review example outputs in the `output/` directory
- Adjust agent configurations in `config.py`
- Read agent system messages in `agents/` folder

---

## Cost Estimate

**Per Application (GPT-3.5-turbo):**
- Tokens: 30,000-100,000
- Cost: $0.05-$0.20
- Time: 10-20 minutes

**Per Application (GPT-4):**
- Tokens: 30,000-100,000
- Cost: $0.50-$2.00
- Time: 10-20 minutes

**Monthly Budget Examples:**
- 10 applications: $0.50-$2.00 (GPT-3.5) or $5-$20 (GPT-4)
- 50 applications: $2.50-$10 (GPT-3.5) or $25-$100 (GPT-4)

---

## Success Checklist

Before submitting your application:

- [ ] Reviewed all AI-generated content
- [ ] Personalized the cover letter
- [ ] Verified resume accuracy
- [ ] Practiced interview answers
- [ ] Formatted documents professionally
- [ ] Checked for typos and errors
- [ ] Researched the company further
- [ ] Prepared questions to ask
- [ ] Updated LinkedIn profile
- [ ] Set up application tracking

---

## Ready to Land Your Dream Job! 🚀

Remember: This tool helps you create better applications faster, but **you** are the secret ingredient. Your unique experience, personality, and passion are what will ultimately land you the job.

Good luck! 💼✨
