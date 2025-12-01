"""
AutoGen Research Institute - Enhanced Main Entry Point

Fully autonomous multi-agent research paper generation with:
- Iterative self-correction loops
- Quality-based acceptance criteria  
- PDF compilation
- Jupyter notebook export
- GitHub repository structure
"""
import os
import sys
import autogen
from config import LLM_CONFIG, CODE_EXECUTION_CONFIG
from utils.file_manager import FileManager
from utils.state_manager import ResearchState
from utils.bibtex_generator import BibTeXGenerator
from utils.pdf_compiler import PDFCompiler
from utils.notebook_exporter import NotebookExporter
from utils.github_exporter import GitHubExporter
from workflow.enhanced_pipeline import create_enhanced_pipeline

# Import all agents
from agents.research_director import create_research_director
from agents.literature_review import create_literature_reviewer
from agents.hypothesis_generator import create_hypothesis_generator
from agents.experiment_designer import create_experiment_designer
from agents.code_writer import create_code_writer
from agents.data_analyst import create_data_analyst
from agents.paper_writer import create_paper_writer
from agents.peer_reviewer import create_peer_reviewer
from agents.rebuttal_writer import create_rebuttal_writer
from output.twitter_generator import generate_twitter_thread


def print_banner():
    """Print welcome banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║           AutoGen Research Institute v2.0                        ║
    ║           Enhanced Autonomous Multi-Agent Research System        ║
    ║                                                                  ║
    ║   ✓ Iterative Self-Correction  ✓ Quality Gates                  ║
    ║   ✓ PDF Compilation            ✓ Jupyter Notebooks              ║
    ║   ✓ GitHub Export              ✓ BibTeX References              ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝
    """
    print(banner)


def initialize_agents():
    """Initialize all 9 agents"""
    print("\n🤖 Initializing 9 specialized agents...")
    
    agents = {
        "ResearchDirector": create_research_director(),
        "LiteratureReviewer": create_literature_reviewer(),
        "HypothesisGenerator": create_hypothesis_generator(),
        "ExperimentDesigner": create_experiment_designer(),
        "CodeWriter": create_code_writer(),
        "DataAnalyst": create_data_analyst(),
        "PaperWriter": create_paper_writer(),
        "PeerReviewer": create_peer_reviewer(),
        "RebuttalWriter": create_rebuttal_writer(),
    }
    
    print(f"✓ Initialized {len(agents)} agents")
    return agents


def create_user_proxy():
    """Create user proxy agent for code execution"""
    return autogen.UserProxyAgent(
        name="UserProxy",
        human_input_mode="NEVER",  # Fully autonomous
        max_consecutive_auto_reply=10,
        is_termination_msg=lambda x: x.get("content", "").rstrip().endswith("TERMINATE"),
        code_execution_config=CODE_EXECUTION_CONFIG,
    )


def run_enhanced_research_pipeline(research_prompt: str):
    """Run the complete enhanced research pipeline"""
    print(f"\n📝 Research Prompt: {research_prompt}\n")
    
    # Initialize
    file_manager = FileManager()
    agents = initialize_agents()
    user_proxy = create_user_proxy()
    pipeline = create_enhanced_pipeline(agents, user_proxy, research_prompt)
    
    print("\n🔄 Pipeline Mode: ITERATIVE with QUALITY GATES")
    print("   Each stage will iterate until acceptance criteria are met\n")
    
    # Stage 1: Literature Review (with iterations)
    lit_review = pipeline.run_stage_with_revision(
        "LITERATURE_REVIEW",
        ["ResearchDirector", "LiteratureReviewer"],
        f"Research Director: Conduct a comprehensive literature review for: '{research_prompt}'. "
        f"LiteratureReviewer, provide background, related work, and identify research gaps."
    )
    file_manager.save_text(lit_review, "01_literature_review.txt")
    
    # Stage 2: Hypothesis Generation (with iterations)
    hypothesis = pipeline.run_stage_with_revision(
        "HYPOTHESIS",
        ["ResearchDirector", "HypothesisGenerator"],
        f"Research Director: Formulate research hypotheses based on the literature review. "
        f"HypothesisGenerator, develop clear, testable hypotheses for: '{research_prompt}'"
    )
    file_manager.save_text(hypothesis, "02_hypothesis.txt")
    
    # Stage 3: Experiment Design (with iterations)
    exp_design = pipeline.run_stage_with_revision(
        "EXPERIMENT_DESIGN",
        ["ResearchDirector", "ExperimentDesigner"],
        f"Research Director: Design rigorous experiments to test our hypotheses. "
        f"ExperimentDesigner, create a detailed experimental plan."
    )
    file_manager.save_text(exp_design, "03_experiment_design.txt")
    
    # Stage 4: Code Implementation (with iterations)
    code_results = pipeline.run_stage_with_revision(
        "CODE_IMPLEMENTATION",
        ["ResearchDirector", "CodeWriter"],
        f"Research Director: Implement the experimental design. "
        f"CodeWriter, write and execute the code, generate results."
    )
    file_manager.save_text(code_results, "04_code_results.txt")
    
    # Stage 5: Data Analysis (with iterations)
    analysis = pipeline.run_stage_with_revision(
        "DATA_ANALYSIS",
        ["ResearchDirector", "DataAnalyst"],
        f"Research Director: Analyze experimental results comprehensively. "
        f"DataAnalyst, create visualizations and provide statistical insights."
    )
    file_manager.save_text(analysis, "05_data_analysis.txt")
    
    # Stage 6: Paper Writing (with iterations - higher threshold)
    paper = pipeline.run_stage_with_revision(
        "PAPER_WRITING",
        ["ResearchDirector", "PaperWriter"],
        f"Research Director: Write a publication-ready LaTeX paper (10-15 pages). "
        f"PaperWriter, incorporate all previous work in ICML/NeurIPS format.",
        max_iterations=5  # Allow more iterations for paper quality
    )
    file_manager.save_latex(paper, "06_paper_draft.tex")
    
    # Generate BibTeX from paper
    print("\n📚 Generating BibTeX references...")
    bibtex = BibTeXGenerator.generate_from_latex(paper, research_prompt)
    file_manager.save_text(bibtex, "references.bib")
    
    # Stage 7: Peer Review (with iterations)
    review = pipeline.run_stage_with_revision(
        "PEER_REVIEW",
        ["ResearchDirector", "PeerReviewer"],
        f"Research Director: Provide thorough peer review. "
        f"PeerReviewer, critically evaluate novelty, soundness, clarity, and significance."
    )
    file_manager.save_text(review, "07_peer_review.txt")
    
    # Stage 8: Rebuttal (with iterations)
    rebuttal = pipeline.run_stage_with_revision(
        "REBUTTAL",
        ["ResearchDirector", "RebuttalWriter"],
        f"Research Director: Write a comprehensive rebuttal. "
        f"RebuttalWriter, address all reviewer concerns and propose revisions."
    )
    file_manager.save_text(rebuttal, "08_rebuttal.txt")
    
    # Stage 9: Revision (with iterations - highest threshold)
    revised_paper = pipeline.run_stage_with_revision(
        "REVISION",
        ["ResearchDirector", "PaperWriter", "RebuttalWriter"],
        f"Research Director: Create the final revised paper. "
        f"PaperWriter, incorporate all feedback and improvements.",
        max_iterations=4
    )
    file_manager.save_latex(revised_paper, "09_paper_revised.tex")
    
    # Stage 10: Twitter Thread
    print("\n🐦 Generating Twitter thread...")
    twitter_agent = generate_twitter_thread(revised_paper)
    twitter_proxy = create_user_proxy()
    twitter_proxy.initiate_chat(
        twitter_agent,
        message=f"Create a viral Twitter thread (8-12 tweets) about this research. "
                f"Make it engaging for a general audience."
    )
    twitter_thread = twitter_agent.last_message()["content"]
    file_manager.save_text(twitter_thread, "10_twitter_thread.txt")
    
    # Export state
    print("\n💾 Saving pipeline state...")
    pipeline.export_state(os.path.join(file_manager.get_run_dir(), "pipeline_state.json"))
    
    # Generate Jupyter notebooks
    print("\n📓 Exporting Jupyter notebooks...")
    try:
        NotebookExporter.export_research_experiments(
            exp_design,
            code_results,
            analysis,
            file_manager.get_run_dir()
        )
    except Exception as e:
        print(f"⚠ Notebook export failed: {e}")
    
    # Compile PDF (if pdflatex available)
    print("\n📄 Attempting PDF compilation...")
    paper_tex = os.path.join(file_manager.get_run_dir(), "09_paper_revised.tex")
    bib_file = os.path.join(file_manager.get_run_dir(), "references.bib")
    
    if PDFCompiler.check_latex_installed():
        success, message = PDFCompiler.compile_with_bibtex(paper_tex, bib_file, file_manager.get_run_dir())
        if success:
            print(f"✅ {message}")
        else:
            print(f"⚠ {message}")
    else:
        print("⚠ pdflatex not installed - skipping PDF compilation")
        print("  Install MiKTeX or TeX Live to enable PDF generation")
    
    # Export GitHub repository
    print("\n📦 Exporting GitHub-ready repository...")
    try:
        repo_dir = os.path.join(file_manager.get_run_dir(), "github_repo")
        
        files_map = {
            "09_paper_revised.tex": "paper/paper.tex",
            "references.bib": "paper/references.bib",
            "09_paper_revised.pdf": "paper/paper.pdf",
            "experiments.ipynb": "notebooks/experiments.ipynb",
            "analysis.ipynb": "notebooks/analysis.ipynb",
            "07_peer_review.txt": "docs/peer_review.txt",
            "08_rebuttal.txt": "docs/rebuttal.txt",
            "10_twitter_thread.txt": "docs/twitter_thread.txt",
        }
        
        GitHubExporter.export_complete_repository(
            file_manager.get_run_dir(),
            repo_dir,
            research_prompt,
            "Autonomous Research Paper",  # Could extract title from paper
            files_map
        )
    except Exception as e:
        print(f"⚠ GitHub export failed: {e}")
    
    # Final summary
    state = pipeline.get_state()
    
    print("\n" + "="*80)
    print("✅ ENHANCED RESEARCH PIPELINE COMPLETE!")
    print("="*80)
    print(f"\n📁 All outputs saved to: {file_manager.get_run_dir()}")
    
    print("\n📊 Quality Summary:")
    for stage, score_data in state.quality_scores.items():
        score = score_data['overall']
        status = "✅" if score >= 7.0 else "⚠"
        print(f"   {status} {stage}: {score:.1f}/10")
    
    print(f"\n🔄 Total Revisions: {len(state.revision_history)}")
    print(f"📝 Iterations by Stage:")
    for stage, count in state.iteration_count.items():
        print(f"   {stage}: {count} iteration(s)")
    
    print("\n📄 Generated Files:")
    print("   1. Literature Review")
    print("   2. Hypothesis")
    print("   3. Experiment Design")
    print("   4. Code & Results")
    print("   5. Data Analysis")
    print("   6. Paper Draft (LaTeX)")
    print("   7. Peer Review")
    print("   8. Author Rebuttal")
    print("   9. Revised Paper (LaTeX + PDF)")
    print("   10. Twitter Thread")
    print("   11. BibTeX References")
    print("   12. Jupyter Notebooks")
    print("   13. GitHub Repository")
    print("   14. Pipeline State (JSON)")
    
    print("\n🎉 Ready for publication and GitHub!")
    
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
    
    # Get research prompt
    if len(sys.argv) > 1:
        research_prompt = " ".join(sys.argv[1:])
    else:
        print("\n💡 Example prompts:")
        print("   - Develop a novel attention mechanism for transformers")
        print("   - Create a new method for few-shot learning")
        print("   - Design an efficient neural architecture search algorithm")
        research_prompt = input("\n🔬 Enter your research idea (one sentence): ").strip()
    
    if not research_prompt:
        print("❌ No research prompt provided. Exiting.")
        sys.exit(1)
    
    # Run the enhanced pipeline
    try:
        output_dir = run_enhanced_research_pipeline(research_prompt)
        print(f"\n✨ Success! Check {output_dir} for all outputs.")
    except Exception as e:
        print(f"\n❌ Error during pipeline execution: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
