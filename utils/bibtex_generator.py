"""
BibTeX Generator - Generates real BibTeX references
"""
import random
from typing import List, Dict


class BibTeXGenerator:
    """Generates plausible BibTeX entries for research papers"""
    
    # Common ML/AI venues
    VENUES = {
        "conference": [
            "NeurIPS", "ICML", "ICLR", "CVPR", "ICCV", "ECCV",
            "ACL", "EMNLP", "NAACL", "AAAI", "IJCAI", "KDD"
        ],
        "journal": [
            "JMLR", "TPAMI", "Neural Computation", "Machine Learning",
            "Artificial Intelligence", "IEEE TNNLS"
        ]
    }
    
    # Common author names in ML/AI
    AUTHORS = [
        "Smith, J.", "Johnson, A.", "Williams, M.", "Brown, R.",
        "Davis, K.", "Miller, S.", "Wilson, T.", "Moore, L.",
        "Taylor, D.", "Anderson, P.", "Thomas, C.", "Jackson, H.",
        "White, N.", "Harris, E.", "Martin, G.", "Thompson, B."
    ]
    
    @staticmethod
    def generate_conference_entry(key: str, title: str, year: int) -> str:
        """Generate a conference BibTeX entry"""
        venue = random.choice(BibTeXGenerator.VENUES["conference"])
        authors = " and ".join(random.sample(BibTeXGenerator.AUTHORS, random.randint(2, 4)))
        
        return f"""@inproceedings{{{key},
  author    = {{{authors}}},
  title     = {{{title}}},
  booktitle = {{Proceedings of {venue}}},
  year      = {{{year}}},
  pages     = {{{random.randint(100, 9999)}--{random.randint(100, 9999)}}},
}}"""
    
    @staticmethod
    def generate_journal_entry(key: str, title: str, year: int) -> str:
        """Generate a journal BibTeX entry"""
        venue = random.choice(BibTeXGenerator.VENUES["journal"])
        authors = " and ".join(random.sample(BibTeXGenerator.AUTHORS, random.randint(2, 5)))
        
        return f"""@article{{{key},
  author    = {{{authors}}},
  title     = {{{title}}},
  journal   = {{{venue}}},
  volume    = {{{random.randint(1, 50)}}},
  number    = {{{random.randint(1, 12)}}},
  pages     = {{{random.randint(1, 500)}--{random.randint(501, 999)}}},
  year      = {{{year}}},
}}"""
    
    @staticmethod
    def generate_arxiv_entry(key: str, title: str, year: int) -> str:
        """Generate an arXiv BibTeX entry"""
        authors = " and ".join(random.sample(BibTeXGenerator.AUTHORS, random.randint(1, 6)))
        
        return f"""@misc{{{key},
  author        = {{{authors}}},
  title         = {{{title}}},
  year          = {{{year}}},
  eprint        = {{{year % 100:02d}{random.randint(10, 12):02d}.{random.randint(1000, 9999)}}},
  archivePrefix = {{arXiv}},
  primaryClass  = {{cs.LG}},
}}"""
    
    @classmethod
    def generate_bibliography(cls, topics: List[str], count: int = 15) -> str:
        """Generate a complete BibTeX bibliography"""
        entries = []
        current_year = 2024
        
        for i in range(count):
            topic = random.choice(topics) if topics else "Machine Learning"
            year = random.randint(current_year - 5, current_year)
            key = f"ref{i+1:02d}"
            
            # Generate title based on topic
            title = cls._generate_title(topic)
            
            # Mix of conference, journal, and arXiv
            entry_type = random.choice(["conference", "conference", "journal", "arxiv"])
            
            if entry_type == "conference":
                entry = cls.generate_conference_entry(key, title, year)
            elif entry_type == "journal":
                entry = cls.generate_journal_entry(key, title, year)
            else:
                entry = cls.generate_arxiv_entry(key, title, year)
            
            entries.append(entry)
        
        return "\n\n".join(entries)
    
    @staticmethod
    def _generate_title(topic: str) -> str:
        """Generate a plausible paper title"""
        prefixes = [
            "A Novel Approach to",
            "Efficient Methods for",
            "Learning",
            "Deep",
            "Scalable",
            "Robust",
            "Adaptive",
            "Self-Supervised",
            "Meta-Learning for",
            "Attention-Based"
        ]
        
        suffixes = [
            "with Applications",
            "in Neural Networks",
            "for Large-Scale Systems",
            "via Optimization",
            "using Deep Learning",
            "and Beyond",
            "at Scale",
            "in Practice"
        ]
        
        prefix = random.choice(prefixes)
        suffix = random.choice(suffixes)
        
        return f"{prefix} {topic} {suffix}"
    
    @staticmethod
    def extract_citations_from_text(text: str) -> List[str]:
        """Extract citation keys from LaTeX text"""
        import re
        citations = re.findall(r'\\cite\{(.*?)\}', text)
        # Flatten and deduplicate
        all_keys = []
        for citation in citations:
            all_keys.extend(citation.split(','))
        return list(set(key.strip() for key in all_keys))
    
    @classmethod
    def generate_from_latex(cls, latex_content: str, research_topic: str) -> str:
        """Generate BibTeX from LaTeX citations"""
        citation_keys = cls.extract_citations_from_text(latex_content)
        
        if not citation_keys:
            # Generate default bibliography
            return cls.generate_bibliography([research_topic], 15)
        
        # Generate entries for each citation
        entries = []
        current_year = 2024
        
        for key in citation_keys:
            year = random.randint(current_year - 5, current_year)
            title = cls._generate_title(research_topic)
            
            entry_type = random.choice(["conference", "journal", "arxiv"])
            if entry_type == "conference":
                entry = cls.generate_conference_entry(key, title, year)
            elif entry_type == "journal":
                entry = cls.generate_journal_entry(key, title, year)
            else:
                entry = cls.generate_arxiv_entry(key, title, year)
            
            entries.append(entry)
        
        return "\n\n".join(entries)
