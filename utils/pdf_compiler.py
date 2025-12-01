"""
PDF Compiler - Compiles LaTeX to PDF
"""
import os
import subprocess
from typing import Tuple, Optional


class PDFCompiler:
    """Compiles LaTeX documents to PDF"""
    
    @staticmethod
    def check_latex_installed() -> bool:
        """Check if pdflatex is installed"""
        try:
            result = subprocess.run(
                ["pdflatex", "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            return result.returncode == 0
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return False
    
    @staticmethod
    def compile_latex(tex_file: str, output_dir: Optional[str] = None) -> Tuple[bool, str]:
        """
        Compile LaTeX file to PDF
        
        Args:
            tex_file: Path to .tex file
            output_dir: Output directory (default: same as tex_file)
        
        Returns:
            (success, message)
        """
        if not os.path.exists(tex_file):
            return False, f"LaTeX file not found: {tex_file}"
        
        if not PDFCompiler.check_latex_installed():
            return False, "pdflatex not installed. Install MiKTeX or TeX Live."
        
        # Determine output directory
        if output_dir is None:
            output_dir = os.path.dirname(tex_file)
        
        # Run pdflatex twice (for references)
        try:
            for run in range(2):
                result = subprocess.run(
                    [
                        "pdflatex",
                        "-interaction=nonstopmode",
                        f"-output-directory={output_dir}",
                        tex_file
                    ],
                    capture_output=True,
                    text=True,
                    timeout=60,
                    cwd=output_dir
                )
                
                if result.returncode != 0:
                    # Try to extract error from log
                    error_msg = PDFCompiler._extract_error(result.stdout)
                    return False, f"pdflatex failed: {error_msg}"
            
            # Check if PDF was created
            pdf_file = tex_file.replace('.tex', '.pdf')
            if os.path.exists(pdf_file):
                return True, f"PDF compiled successfully: {pdf_file}"
            else:
                return False, "PDF file not created (unknown error)"
        
        except subprocess.TimeoutExpired:
            return False, "pdflatex timed out (>60s)"
        except Exception as e:
            return False, f"Compilation error: {str(e)}"
    
    @staticmethod
    def _extract_error(log_output: str) -> str:
        """Extract error message from pdflatex output"""
        lines = log_output.split('\n')
        for i, line in enumerate(lines):
            if '!' in line and 'error' in line.lower():
                # Return this line and next few
                return ' '.join(lines[i:i+3])
        return "Unknown error (check .log file)"
    
    @staticmethod
    def compile_with_bibtex(tex_file: str, bib_file: str, output_dir: Optional[str] = None) -> Tuple[bool, str]:
        """
        Compile LaTeX with BibTeX references
        
        Process: pdflatex -> bibtex -> pdflatex -> pdflatex
        """
        if not PDFCompiler.check_latex_installed():
            return False, "pdflatex not installed"
        
        if output_dir is None:
            output_dir = os.path.dirname(tex_file)
        
        base_name = os.path.splitext(os.path.basename(tex_file))[0]
        
        try:
            # First pdflatex run
            subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", f"-output-directory={output_dir}", tex_file],
                capture_output=True,
                timeout=60,
                cwd=output_dir
            )
            
            # BibTeX run
            subprocess.run(
                ["bibtex", base_name],
                capture_output=True,
                timeout=30,
                cwd=output_dir
            )
            
            # Second pdflatex run
            subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", f"-output-directory={output_dir}", tex_file],
                capture_output=True,
                timeout=60,
                cwd=output_dir
            )
            
            # Third pdflatex run
            result = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", f"-output-directory={output_dir}", tex_file],
                capture_output=True,
                timeout=60,
                cwd=output_dir
            )
            
            pdf_file = os.path.join(output_dir, f"{base_name}.pdf")
            if os.path.exists(pdf_file):
                return True, f"PDF with bibliography compiled: {pdf_file}"
            else:
                return False, "PDF compilation failed"
        
        except Exception as e:
            return False, f"Compilation error: {str(e)}"
    
    @staticmethod
    def clean_aux_files(directory: str):
        """Clean auxiliary LaTeX files"""
        extensions = ['.aux', '.log', '.out', '.toc', '.bbl', '.blg', '.fls', '.fdb_latexmk']
        
        for file in os.listdir(directory):
            if any(file.endswith(ext) for ext in extensions):
                try:
                    os.remove(os.path.join(directory, file))
                except:
                    pass
