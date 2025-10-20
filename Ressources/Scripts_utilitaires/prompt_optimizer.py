#!/usr/bin/env python3
"""
🚀 Prompt Optimizer - Automated PE Workflow Tool
Utility script to optimize, test, and manage prompts in production.

Usage:
    python prompt_optimizer.py --prompt "Your prompt here" --model gpt-4
"""

import json
import logging
from typing import Optional, Dict, List
from dataclasses import dataclass
from datetime import datetime
import hashlib


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@dataclass
class PromptMetrics:
    """Store metrics for a prompt evaluation"""
    clarity_score: float  # 0-1: How clear is the prompt?
    specificity_score: float  # 0-1: How specific are requirements?
    completeness_score: float  # 0-1: Does it cover all needs?
    structure_score: float  # 0-1: Is it well-structured?
    overall_score: float = None  # Weighted average
    
    def calculate_overall(self):
        """Calculate weighted overall score"""
        weights = {
            'clarity': 0.25,
            'specificity': 0.30,
            'completeness': 0.25,
            'structure': 0.20
        }
        
        self.overall_score = (
            self.clarity_score * weights['clarity'] +
            self.specificity_score * weights['specificity'] +
            self.completeness_score * weights['completeness'] +
            self.structure_score * weights['structure']
        )
        return self.overall_score


class PromptAnalyzer:
    """Analyze and score prompts for quality"""
    
    def __init__(self):
        self.clarity_keywords = [
            'specific', 'clear', 'explicit', 'detailed',
            'exactly', 'precisely', 'format', 'return'
        ]
        self.structure_keywords = [
            'requirements', 'steps', 'format', 'constraint',
            'example', 'output', 'include', 'exclude'
        ]
    
    def analyze(self, prompt: str) -> PromptMetrics:
        """Analyze prompt and return metrics"""
        logger.info(f"Analyzing prompt (length: {len(prompt)} chars)")
        
        # Clarity: check for specific instructions
        clarity = self._score_clarity(prompt)
        
        # Specificity: check for examples and constraints
        specificity = self._score_specificity(prompt)
        
        # Completeness: check structure coverage
        completeness = self._score_completeness(prompt)
        
        # Structure: check for organization
        structure = self._score_structure(prompt)
        
        metrics = PromptMetrics(
            clarity_score=clarity,
            specificity_score=specificity,
            completeness_score=completeness,
            structure_score=structure
        )
        metrics.calculate_overall()
        
        logger.info(f"Scores: Clarity={clarity:.2f}, Specificity={specificity:.2f}, "
                   f"Completeness={completeness:.2f}, Structure={structure:.2f}, "
                   f"Overall={metrics.overall_score:.2f}")
        
        return metrics
    
    def _score_clarity(self, prompt: str) -> float:
        """Score clarity (presence of action verbs, specifics)"""
        score = 0.5  # baseline
        
        action_verbs = ['generate', 'create', 'write', 'analyze', 'explain',
                       'describe', 'summarize', 'list', 'compare', 'evaluate']
        
        if any(verb in prompt.lower() for verb in action_verbs):
            score += 0.2
        
        if 'format' in prompt.lower() or 'return' in prompt.lower():
            score += 0.15
        
        if len(prompt) > 100:  # Adequate length
            score += 0.15
        
        return min(score, 1.0)
    
    def _score_specificity(self, prompt: str) -> float:
        """Score specificity (examples, numbers, constraints)"""
        score = 0.4  # baseline
        
        if 'example' in prompt.lower() or '(' in prompt:
            score += 0.2
        
        if any(str(i) in prompt for i in range(1, 11)):  # Has numbers
            score += 0.15
        
        if 'constraint' in prompt.lower() or 'limit' in prompt.lower():
            score += 0.15
        
        if 'error' in prompt.lower() or 'handle' in prompt.lower():
            score += 0.1
        
        return min(score, 1.0)
    
    def _score_completeness(self, prompt: str) -> float:
        """Score completeness (covers input/output/context)"""
        score = 0.5  # baseline
        
        has_input = any(w in prompt.lower() for w in ['input', 'given', 'given'])
        has_output = any(w in prompt.lower() for w in ['output', 'return', 'result'])
        has_context = any(w in prompt.lower() for w in ['you are', 'as a', 'role'])
        
        if has_input:
            score += 0.15
        if has_output:
            score += 0.15
        if has_context:
            score += 0.2
        
        return min(score, 1.0)
    
    def _score_structure(self, prompt: str) -> float:
        """Score structure (organization, sections)"""
        score = 0.4  # baseline
        
        lines = prompt.split('\n')
        if len(lines) > 5:  # Well-organized
            score += 0.15
        
        if ':' in prompt:  # Has labeled sections
            score += 0.2
        
        if '-' in prompt or '•' in prompt:  # Has bullet points
            score += 0.15
        
        if len(prompt) > 200 and len(prompt) < 2000:  # Good length
            score += 0.1
        
        return min(score, 1.0)


class PromptOptimizer:
    """Suggest improvements for prompts"""
    
    @staticmethod
    def get_recommendations(metrics: PromptMetrics, prompt: str) -> List[str]:
        """Generate recommendations based on scores"""
        recommendations = []
        
        if metrics.clarity_score < 0.7:
            recommendations.append(
                "🎯 CLARITY: Use more specific action verbs. "
                "Example: Use 'generate' instead of 'make'"
            )
        
        if metrics.specificity_score < 0.7:
            recommendations.append(
                "📌 SPECIFICITY: Add examples or constraints. "
                "Example: 'Return as JSON' or 'Include 3 examples'"
            )
        
        if metrics.completeness_score < 0.7:
            recommendations.append(
                "✓ COMPLETENESS: Define your role/context. "
                "Example: 'You are an expert data scientist'"
            )
        
        if metrics.structure_score < 0.7:
            recommendations.append(
                "📊 STRUCTURE: Organize with sections. "
                "Example: Use REQUIREMENTS:, FORMAT:, EXAMPLES:"
            )
        
        if metrics.overall_score < 0.7:
            recommendations.append(
                f"⚠️  Overall score: {metrics.overall_score:.1%}. "
                "Consider rewriting with guidance above."
            )
        else:
            recommendations.append(
                f"✅ Good prompt! Score: {metrics.overall_score:.1%}"
            )
        
        return recommendations


class PromptLibrary:
    """Store and manage reusable prompts"""
    
    def __init__(self, filename: str = "prompts_library.json"):
        self.filename = filename
        self.library = self._load_library()
    
    def _load_library(self) -> Dict:
        """Load existing library or create new"""
        try:
            with open(self.filename, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            logger.info(f"Creating new library: {self.filename}")
            return {}
    
    def save(self):
        """Save library to file"""
        with open(self.filename, 'w') as f:
            json.dump(self.library, f, indent=2)
        logger.info(f"Library saved to {self.filename}")
    
    def add_prompt(self, name: str, prompt: str, category: str, 
                   tags: List[str] = None):
        """Add prompt to library"""
        if name in self.library:
            logger.warning(f"Prompt '{name}' already exists. Overwriting.")
        
        self.library[name] = {
            'prompt': prompt,
            'category': category,
            'tags': tags or [],
            'created': datetime.now().isoformat(),
            'usage_count': 0
        }
        logger.info(f"Added prompt: {name}")
        self.save()
    
    def get_prompt(self, name: str) -> Optional[str]:
        """Get prompt by name"""
        if name not in self.library:
            logger.warning(f"Prompt '{name}' not found")
            return None
        
        self.library[name]['usage_count'] += 1
        self.save()
        return self.library[name]['prompt']
    
    def search(self, query: str) -> List[str]:
        """Search prompts by name or tags"""
        results = []
        query_lower = query.lower()
        
        for name, data in self.library.items():
            if (query_lower in name.lower() or
                query_lower in data['category'].lower() or
                any(query_lower in tag.lower() for tag in data['tags'])):
                results.append(name)
        
        return results
    
    def list_all(self) -> Dict:
        """List all prompts with metadata"""
        return {name: {
            'category': data['category'],
            'tags': data['tags'],
            'usage_count': data['usage_count']
        } for name, data in self.library.items()}


class PromptTester:
    """Test prompts with different models (simulated)"""
    
    @staticmethod
    def estimate_tokens(text: str) -> int:
        """Rough token estimation (1 token ≈ 4 chars)"""
        return len(text) // 4
    
    @staticmethod
    def estimate_cost(prompt: str, model: str = "gpt-4") -> Dict:
        """Estimate API cost"""
        prompt_tokens = PromptTester.estimate_tokens(prompt)
        completion_tokens = int(prompt_tokens * 1.5)  # Estimate
        
        pricing = {
            'gpt-4': {'prompt': 0.03, 'completion': 0.06},
            'gpt-3.5': {'prompt': 0.0015, 'completion': 0.002},
            'claude': {'prompt': 0.008, 'completion': 0.024},
        }
        
        model_price = pricing.get(model.lower(), pricing['gpt-3.5'])
        
        prompt_cost = (prompt_tokens / 1000) * model_price['prompt']
        completion_cost = (completion_tokens / 1000) * model_price['completion']
        
        return {
            'prompt_tokens': prompt_tokens,
            'completion_tokens': completion_tokens,
            'prompt_cost': f"${prompt_cost:.4f}",
            'completion_cost': f"${completion_cost:.4f}",
            'total_cost': f"${prompt_cost + completion_cost:.4f}"
        }


def main():
    """Demonstrate prompt optimization workflow"""
    
    print("=" * 60)
    print("🚀 PROMPT OPTIMIZER - Professional Workflow")
    print("=" * 60)
    
    # Example prompt
    sample_prompt = """
    You are an expert data scientist. Create a Python function to analyze
    customer churn data. The function should:
    
    Requirements:
    - Accept a pandas DataFrame with columns: user_id, churn, features...
    - Calculate churn rate by segment
    - Identify top churn drivers
    - Return results as dictionary with metrics and recommendations
    
    Include error handling and logging. Add docstring with examples.
    Return as production-ready code.
    """
    
    # Initialize tools
    analyzer = PromptAnalyzer()
    optimizer = PromptOptimizer()
    tester = PromptTester()
    library = PromptLibrary()
    
    # Analyze prompt
    print("\n📊 ANALYZING PROMPT...")
    metrics = analyzer.analyze(sample_prompt)
    
    # Show recommendations
    print("\n💡 RECOMMENDATIONS:")
    for rec in optimizer.get_recommendations(metrics, sample_prompt):
        print(f"  {rec}")
    
    # Show cost estimate
    print("\n💰 COST ESTIMATE (for gpt-4):")
    cost = tester.estimate_cost(sample_prompt, "gpt-4")
    for key, value in cost.items():
        print(f"  {key}: {value}")
    
    # Add to library
    print("\n📚 ADDING TO LIBRARY...")
    library.add_prompt(
        name="data_analysis_expert",
        prompt=sample_prompt,
        category="data_science",
        tags=["analysis", "python", "churn"]
    )
    
    # Show library
    print("\n📖 LIBRARY CONTENTS:")
    for name, data in library.list_all().items():
        print(f"  - {name}: {data['category']} {data['tags']}")
    
    print("\n" + "=" * 60)
    print("✅ Workflow complete! Prompt is ready for production.")
    print("=" * 60)


if __name__ == "__main__":
    main()
