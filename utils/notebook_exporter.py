"""
Notebook Exporter - Exports code and experiments to Jupyter notebooks
"""
import json
import os
from typing import List, Dict, Any


class NotebookExporter:
    """Exports code and experiments to Jupyter notebook format"""
    
    @staticmethod
    def create_notebook(cells: List[Dict[str, Any]], metadata: Optional[Dict] = None) -> Dict:
        """Create a Jupyter notebook structure"""
        if metadata is None:
            metadata = {
                "kernelspec": {
                    "display_name": "Python 3",
                    "language": "python",
                    "name": "python3"
                },
                "language_info": {
                    "name": "python",
                    "version": "3.8.0"
                }
            }
        
        return {
            "cells": cells,
            "metadata": metadata,
            "nbformat": 4,
            "nbformat_minor": 4
        }
    
    @staticmethod
    def markdown_cell(content: str) -> Dict:
        """Create a markdown cell"""
        return {
            "cell_type": "markdown",
            "metadata": {},
            "source": content.split('\n')
        }
    
    @staticmethod
    def code_cell(code: str, outputs: Optional[List] = None) -> Dict:
        """Create a code cell"""
        return {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "source": code.split('\n'),
            "outputs": outputs or []
        }
    
    @staticmethod
    def extract_code_blocks(text: str) -> List[str]:
        """Extract code blocks from markdown-style text"""
        import re
        # Match ```python ... ``` blocks
        pattern = r'```(?:python)?\n(.*?)```'
        matches = re.findall(pattern, text, re.DOTALL)
        return matches
    
    @classmethod
    def create_experiment_notebook(
        cls,
        title: str,
        description: str,
        code_sections: List[Dict[str, str]],
        results: Optional[str] = None
    ) -> Dict:
        """
        Create an experiment notebook
        
        Args:
            title: Notebook title
            description: Experiment description
            code_sections: List of {"title": str, "code": str} dicts
            results: Results text
        """
        cells = []
        
        # Title cell
        cells.append(cls.markdown_cell(f"# {title}\n\n{description}"))
        
        # Setup cell
        cells.append(cls.markdown_cell("## Setup\n\nImport required libraries"))
        cells.append(cls.code_cell(
            "import numpy as np\n"
            "import pandas as pd\n"
            "import matplotlib.pyplot as plt\n"
            "import seaborn as sns\n\n"
            "# Set random seed for reproducibility\n"
            "np.random.seed(42)"
        ))
        
        # Code sections
        for section in code_sections:
            cells.append(cls.markdown_cell(f"## {section['title']}"))
            cells.append(cls.code_cell(section['code']))
        
        # Results
        if results:
            cells.append(cls.markdown_cell(f"## Results\n\n{results}"))
        
        return cls.create_notebook(cells)
    
    @classmethod
    def from_code_output(cls, code_text: str, title: str = "Experiment") -> Dict:
        """Create notebook from code output text"""
        code_blocks = cls.extract_code_blocks(code_text)
        
        if not code_blocks:
            # No code blocks found, treat entire text as code
            code_blocks = [code_text]
        
        cells = [
            cls.markdown_cell(f"# {title}\n\nAutomatically generated experiment notebook"),
        ]
        
        for i, code in enumerate(code_blocks, 1):
            cells.append(cls.markdown_cell(f"## Code Block {i}"))
            cells.append(cls.code_cell(code.strip()))
        
        return cls.create_notebook(cells)
    
    @staticmethod
    def save_notebook(notebook: Dict, filepath: str):
        """Save notebook to file"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(notebook, f, indent=2)
        print(f"✓ Saved notebook: {filepath}")
    
    @classmethod
    def export_research_experiments(
        cls,
        experiment_design: str,
        code_output: str,
        analysis_output: str,
        output_dir: str
    ):
        """Export complete research experiments to notebooks"""
        
        # Main experiment notebook
        experiment_nb = cls.create_experiment_notebook(
            title="Research Experiments",
            description=f"Experimental implementation\n\n{experiment_design[:500]}...",
            code_sections=[
                {"title": "Experiment Implementation", "code": code_output[:2000]},
            ],
            results=analysis_output[:1000]
        )
        
        exp_path = os.path.join(output_dir, "experiments.ipynb")
        cls.save_notebook(experiment_nb, exp_path)
        
        # Analysis notebook
        analysis_nb = cls.create_experiment_notebook(
            title="Data Analysis",
            description="Statistical analysis and visualization of experimental results",
            code_sections=[
                {"title": "Data Analysis", "code": analysis_output[:2000]},
            ]
        )
        
        analysis_path = os.path.join(output_dir, "analysis.ipynb")
        cls.save_notebook(analysis_nb, analysis_path)
        
        return [exp_path, analysis_path]
