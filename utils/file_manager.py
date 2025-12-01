"""
File management utilities for Intelligent Job Application Assistant
"""
import os
import json
from datetime import datetime


class FileManager:
    """Manages file operations for the job application pipeline"""
    
    def __init__(self, base_dir="output"):
        self.base_dir = base_dir
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.run_dir = os.path.join(base_dir, f"application_{self.timestamp}")
        os.makedirs(self.run_dir, exist_ok=True)
        
    def save_text(self, content, filename):
        """Save text content to file"""
        filepath = os.path.join(self.run_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✓ Saved: {filepath}")
        return filepath
    
    def save_json(self, data, filename):
        """Save JSON data to file"""
        filepath = os.path.join(self.run_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        print(f"✓ Saved: {filepath}")
        return filepath
    
    def save_latex(self, content, filename="paper.tex"):
        """Save LaTeX content"""
        return self.save_text(content, filename)
    
    def get_run_dir(self):
        """Get the current run directory"""
        return self.run_dir
