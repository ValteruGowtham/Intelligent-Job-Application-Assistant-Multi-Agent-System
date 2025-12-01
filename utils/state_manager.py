"""
State Manager - Manages shared state and memory across agents
"""
import json
from typing import Dict, List, Any, Optional
from datetime import datetime


class ResearchState:
    """Manages the state of the research pipeline"""
    
    def __init__(self, research_prompt: str):
        self.research_prompt = research_prompt
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.current_stage = "INIT"
        self.iteration_count = {}
        self.stage_outputs = {}
        self.quality_scores = {}
        self.revision_history = []
        self.acceptance_status = {}
        
    def set_stage(self, stage: str):
        """Set current pipeline stage"""
        self.current_stage = stage
        if stage not in self.iteration_count:
            self.iteration_count[stage] = 0
    
    def increment_iteration(self, stage: str):
        """Increment iteration count for a stage"""
        if stage not in self.iteration_count:
            self.iteration_count[stage] = 0
        self.iteration_count[stage] += 1
        return self.iteration_count[stage]
    
    def save_stage_output(self, stage: str, output: str, metadata: Optional[Dict] = None):
        """Save output from a stage"""
        self.stage_outputs[stage] = {
            "output": output,
            "timestamp": datetime.now().isoformat(),
            "iteration": self.iteration_count.get(stage, 0),
            "metadata": metadata or {}
        }
    
    def get_stage_output(self, stage: str) -> Optional[str]:
        """Get output from a stage"""
        if stage in self.stage_outputs:
            return self.stage_outputs[stage]["output"]
        return None
    
    def set_quality_score(self, stage: str, score: float, criteria: Dict[str, float]):
        """Set quality score for a stage output"""
        self.quality_scores[stage] = {
            "overall": score,
            "criteria": criteria,
            "timestamp": datetime.now().isoformat()
        }
    
    def get_quality_score(self, stage: str) -> Optional[float]:
        """Get quality score for a stage"""
        if stage in self.quality_scores:
            return self.quality_scores[stage]["overall"]
        return None
    
    def is_accepted(self, stage: str, threshold: float = 7.0) -> bool:
        """Check if stage output meets acceptance criteria"""
        score = self.get_quality_score(stage)
        if score is None:
            return False
        return score >= threshold
    
    def add_revision(self, stage: str, reason: str, feedback: str):
        """Record a revision request"""
        self.revision_history.append({
            "stage": stage,
            "reason": reason,
            "feedback": feedback,
            "timestamp": datetime.now().isoformat(),
            "iteration": self.iteration_count.get(stage, 0)
        })
    
    def mark_accepted(self, stage: str):
        """Mark a stage as accepted"""
        self.acceptance_status[stage] = {
            "accepted": True,
            "timestamp": datetime.now().isoformat(),
            "final_iteration": self.iteration_count.get(stage, 0)
        }
    
    def get_context_summary(self) -> str:
        """Get a summary of current state for agents"""
        summary = f"""
=== RESEARCH STATE SUMMARY ===
Prompt: {self.research_prompt}
Current Stage: {self.current_stage}
Completed Stages: {list(self.stage_outputs.keys())}
Accepted Stages: {list(self.acceptance_status.keys())}

Quality Scores:
"""
        for stage, score_data in self.quality_scores.items():
            summary += f"  {stage}: {score_data['overall']:.1f}/10\n"
        
        if self.revision_history:
            summary += f"\nRevisions Requested: {len(self.revision_history)}\n"
        
        return summary
    
    def export_to_json(self) -> str:
        """Export state to JSON"""
        return json.dumps({
            "research_prompt": self.research_prompt,
            "timestamp": self.timestamp,
            "current_stage": self.current_stage,
            "iteration_count": self.iteration_count,
            "quality_scores": self.quality_scores,
            "acceptance_status": self.acceptance_status,
            "revision_history": self.revision_history,
            "stage_count": len(self.stage_outputs)
        }, indent=2)
    
    def save_to_file(self, filepath: str):
        """Save state to file"""
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(self.export_to_json())
