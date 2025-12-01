"""
Quality Evaluator - Evaluates outputs and enforces acceptance criteria
"""
import re
from typing import Dict, Tuple


class QualityEvaluator:
    """Evaluates quality of research outputs"""
    
    # Acceptance thresholds
    THRESHOLDS = {
        "LITERATURE_REVIEW": 7.0,
        "HYPOTHESIS": 7.0,
        "EXPERIMENT_DESIGN": 7.5,
        "CODE_IMPLEMENTATION": 7.0,
        "DATA_ANALYSIS": 7.5,
        "PAPER_WRITING": 8.0,
        "PEER_REVIEW": 7.0,
        "REBUTTAL": 7.5,
        "REVISION": 8.5,
    }
    
    MAX_ITERATIONS = {
        "LITERATURE_REVIEW": 3,
        "HYPOTHESIS": 3,
        "EXPERIMENT_DESIGN": 3,
        "CODE_IMPLEMENTATION": 4,
        "DATA_ANALYSIS": 3,
        "PAPER_WRITING": 5,
        "PEER_REVIEW": 2,
        "REBUTTAL": 3,
        "REVISION": 4,
    }
    
    @staticmethod
    def evaluate_literature_review(content: str) -> Tuple[float, Dict[str, float]]:
        """Evaluate literature review quality"""
        criteria = {
            "completeness": 0.0,
            "citations": 0.0,
            "gap_identification": 0.0,
            "clarity": 0.0,
        }
        
        # Check completeness (length, structure)
        if len(content) > 500:
            criteria["completeness"] = 8.0
        elif len(content) > 300:
            criteria["completeness"] = 6.0
        else:
            criteria["completeness"] = 4.0
        
        # Check for citations
        citation_count = len(re.findall(r'\[.*?\d{4}.*?\]', content))
        if citation_count >= 5:
            criteria["citations"] = 9.0
        elif citation_count >= 3:
            criteria["citations"] = 7.0
        else:
            criteria["citations"] = 5.0
        
        # Check for gap identification
        gap_keywords = ["gap", "missing", "lacking", "opportunity", "novel"]
        if any(keyword in content.lower() for keyword in gap_keywords):
            criteria["gap_identification"] = 8.0
        else:
            criteria["gap_identification"] = 5.0
        
        # Check clarity (sections, structure)
        if "background" in content.lower() and "related work" in content.lower():
            criteria["clarity"] = 8.0
        else:
            criteria["clarity"] = 6.0
        
        overall = sum(criteria.values()) / len(criteria)
        return overall, criteria
    
    @staticmethod
    def evaluate_paper(content: str) -> Tuple[float, Dict[str, float]]:
        """Evaluate paper quality"""
        criteria = {
            "structure": 0.0,
            "length": 0.0,
            "latex_quality": 0.0,
            "completeness": 0.0,
            "citations": 0.0,
        }
        
        # Check structure
        required_sections = ["abstract", "introduction", "methodology", "results", "conclusion"]
        sections_found = sum(1 for section in required_sections if section in content.lower())
        criteria["structure"] = (sections_found / len(required_sections)) * 10
        
        # Check length (LaTeX should be substantial)
        if len(content) > 5000:
            criteria["length"] = 9.0
        elif len(content) > 3000:
            criteria["length"] = 7.0
        else:
            criteria["length"] = 5.0
        
        # Check LaTeX quality
        if "\\begin{document}" in content and "\\end{document}" in content:
            criteria["latex_quality"] = 8.0
        elif "\\section" in content:
            criteria["latex_quality"] = 6.0
        else:
            criteria["latex_quality"] = 3.0
        
        # Check completeness
        if "\\bibliography" in content or "\\bibitem" in content:
            criteria["completeness"] = 8.0
        else:
            criteria["completeness"] = 6.0
        
        # Check citations
        citation_count = len(re.findall(r'\\cite\{.*?\}', content))
        if citation_count >= 10:
            criteria["citations"] = 9.0
        elif citation_count >= 5:
            criteria["citations"] = 7.0
        else:
            criteria["citations"] = 5.0
        
        overall = sum(criteria.values()) / len(criteria)
        return overall, criteria
    
    @staticmethod
    def evaluate_review(content: str) -> Tuple[float, Dict[str, float]]:
        """Evaluate peer review quality"""
        criteria = {
            "thoroughness": 0.0,
            "constructiveness": 0.0,
            "scores_present": 0.0,
            "actionable_feedback": 0.0,
        }
        
        # Check thoroughness
        if len(content) > 800:
            criteria["thoroughness"] = 8.0
        elif len(content) > 400:
            criteria["thoroughness"] = 6.0
        else:
            criteria["thoroughness"] = 4.0
        
        # Check for constructive elements
        if "strength" in content.lower() and "weakness" in content.lower():
            criteria["constructiveness"] = 8.0
        else:
            criteria["constructiveness"] = 5.0
        
        # Check for scores
        if any(keyword in content.lower() for keyword in ["score", "rating", "novelty", "soundness"]):
            criteria["scores_present"] = 9.0
        else:
            criteria["scores_present"] = 4.0
        
        # Check for actionable feedback
        if "suggest" in content.lower() or "recommend" in content.lower():
            criteria["actionable_feedback"] = 8.0
        else:
            criteria["actionable_feedback"] = 5.0
        
        overall = sum(criteria.values()) / len(criteria)
        return overall, criteria
    
    @staticmethod
    def evaluate_generic(content: str, min_length: int = 200) -> Tuple[float, Dict[str, float]]:
        """Generic evaluation for other stages"""
        criteria = {
            "length": 0.0,
            "structure": 0.0,
        }
        
        if len(content) > min_length * 2:
            criteria["length"] = 8.0
        elif len(content) > min_length:
            criteria["length"] = 7.0
        else:
            criteria["length"] = 5.0
        
        # Check for some structure (paragraphs, sections)
        if "\n\n" in content or ":" in content:
            criteria["structure"] = 7.0
        else:
            criteria["structure"] = 6.0
        
        overall = sum(criteria.values()) / len(criteria)
        return overall, criteria
    
    @classmethod
    def evaluate_stage(cls, stage: str, content: str) -> Tuple[float, Dict[str, float]]:
        """Evaluate content based on stage"""
        if stage == "LITERATURE_REVIEW":
            return cls.evaluate_literature_review(content)
        elif stage == "PAPER_WRITING":
            return cls.evaluate_paper(content)
        elif stage == "PEER_REVIEW":
            return cls.evaluate_review(content)
        elif stage == "REVISION":
            return cls.evaluate_paper(content)
        else:
            return cls.evaluate_generic(content)
    
    @classmethod
    def should_accept(cls, stage: str, score: float, iteration: int) -> Tuple[bool, str]:
        """Determine if output should be accepted"""
        threshold = cls.THRESHOLDS.get(stage, 7.0)
        max_iter = cls.MAX_ITERATIONS.get(stage, 3)
        
        if score >= threshold:
            return True, f"Quality score {score:.1f} meets threshold {threshold}"
        
        if iteration >= max_iter:
            return True, f"Maximum iterations ({max_iter}) reached, accepting current version"
        
        return False, f"Quality score {score:.1f} below threshold {threshold}, revision needed"
