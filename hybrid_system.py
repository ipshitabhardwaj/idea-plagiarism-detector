# -*- coding: utf-8 -*-
import numpy as np
from typing import Dict, List, Any
import torch
import torch.nn as nn
from transformers import pipeline

class HybridPlagiarismDetector:
    """
    Multi-model ensemble for plagiarism detection
    Combines: BERT embeddings, Style analysis, Plot matching, Character analysis
    """
    
    def __init__(self):
        # Load multiple models
        self.models = {
            'semantic': pipeline('feature-extraction', model='bert-base-uncased'),
            'style': None,  # Could add style transfer detection
            'plot': None,   # Plot structure model
            'characters': None  # Character network model
        }
        
        # Ensemble weights (tune based on validation)
        self.weights = {
            'semantic': 0.4,
            'style': 0.2,
            'plot': 0.25,
            'characters': 0.15
        }
    
    def ensemble_detection(self, text1, text2, metadata1=None, metadata2=None):
        """Ensemble prediction from multiple models"""
        results = {}
        
        # 1. Semantic similarity (BERT)
        semantic_score = self.semantic_similarity(text1, text2)
        results['semantic'] = semantic_score
        
        # 2. Style analysis (if available)
        style_score = self.style_similarity(text1, text2)
        results['style'] = style_score
        
        # 3. Plot structure similarity
        plot_score = self.plot_similarity(text1, text2)
        results['plot'] = plot_score
        
        # 4. Character/setting similarity
        character_score = self.character_similarity(text1, text2)
        results['characters'] = character_score
        
        # Weighted ensemble score
        ensemble_score = sum(
            results[model] * self.weights[model] 
            for model in results.keys()
        )
        
        # Confidence based on agreement
        scores = list(results.values())
        confidence = 1 - np.std(scores)  # Higher confidence if models agree
        
        return {
            'ensemble_score': ensemble_score,
            'confidence': confidence,
            'breakdown': results,
            'final_verdict': self.make_verdict(ensemble_score, confidence)
        }
    
    def semantic_similarity(self, text1, text2):
        """Using BERT embeddings"""
        # Get embeddings
        emb1 = self.models['semantic'](text1)[0][0]  # [CLS] token
        emb2 = self.models['semantic'](text2)[0][0]
        
        # Cosine similarity
        similarity = np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
        return float(similarity)
    
    def style_similarity(self, text1, text2):
        """Analyze writing style similarity"""
        # Features: sentence length, word length, punctuation, etc.
        from collections import Counter
        import string
        
        def extract_style_features(text):
            sentences = text.split('.')
            words = text.split()
            
            features = {
                'avg_sentence_len': len(words) / max(len(sentences), 1),
                'avg_word_len': sum(len(w) for w in words) / max(len(words), 1),
                'punctuation_ratio': sum(1 for c in text if c in string.punctuation) / max(len(text), 1),
                'unique_word_ratio': len(set(words)) / max(len(words), 1)
            }
            return features
        
        f1 = extract_style_features(text1)
        f2 = extract_style_features(text2)
        
        # Euclidean distance (inverse similarity)
        dist = np.sqrt(sum((f1[k] - f2[k])**2 for k in f1.keys()))
        
        # Convert to similarity (0-1)
        max_possible_dist = 10  # Approximate max
        similarity = 1 - min(dist / max_possible_dist, 1)
        return similarity
    
    def plot_similarity(self, text1, text2):
        """Compare plot structures"""
        # Simplified version - in reality would use more sophisticated analysis
        plot_keywords = {
            'introduction': ['once', 'begin', 'start', 'first'],
            'conflict': ['problem', 'trouble', 'danger', 'enemy', 'fight'],
            'climax': ['finally', 'suddenly', 'realized', 'discovered'],
            'resolution': ['ended', 'solved', 'learned', 'returned']
        }
        
        def extract_plot_points(text):
            points = {}
            for point, keywords in plot_keywords.items():
                count = sum(1 for word in keywords if word in text.lower())
                points[point] = count
            return points
        
        p1 = extract_plot_points(text1)
        p2 = extract_plot_points(text2)
        
        # Jaccard similarity on non-zero points
        non_zero1 = {k for k, v in p1.items() if v > 0}
        non_zero2 = {k for k, v in p2.items() if v > 0}
        
        if not non_zero1 and not non_zero2:
            return 0.0
        
        intersection = len(non_zero1.intersection(non_zero2))
        union = len(non_zero1.union(non_zero2))
        
        return intersection / union if union > 0 else 0.0
    
    def character_similarity(self, text1, text2):
        """Compare character mentions and relationships"""
        import re
        
        def extract_characters(text):
            # Simple: capitalized words that appear multiple times
            words = re.findall(r'\b[A-Z][a-z]+\b', text)
            from collections import Counter
            common = [word for word, count in Counter(words).most_common(5) if count > 1]
            return set(common)
        
        chars1 = extract_characters(text1)
        chars2 = extract_characters(text2)
        
        if not chars1 and not chars2:
            return 0.0
        
        intersection = len(chars1.intersection(chars2))
        union = len(chars1.union(chars2))
        
        return intersection / union if union > 0 else 0.0
    
    def make_verdict(self, score, confidence):
        """Make final plagiarism verdict"""
        if confidence < 0.5:
            return "INCONCLUSIVE - Low confidence in analysis"
        
        if score > 0.8:
            return "HIGH RISK - Strong evidence of plagiarism"
        elif score > 0.6:
            return "MEDIUM RISK - Significant similarities detected"
        elif score > 0.4:
            return "LOW RISK - Some similarities, likely coincidental"
        else:
            return "CLEAR - No significant plagiarism detected"
    
    def explain_decision(self, results):
        """Generate human-readable explanation"""
        breakdown = results['breakdown']
        
        explanations = []
        
        if breakdown['semantic'] > 0.7:
            explanations.append("Very similar meaning and wording")
        
        if breakdown['style'] > 0.7:
            explanations.append("Similar writing style and structure")
        
        if breakdown['plot'] > 0.7:
            explanations.append("Nearly identical plot structure")
        
        if breakdown['characters'] > 0.7:
            explanations.append("Similar characters and relationships")
        
        if not explanations:
            explanations.append("Various minor similarities detected")
        
        return {
            'verdict': results['final_verdict'],
            'confidence': f"{results['confidence']:.1%}",
            'explanations': explanations,
            'overall_score': f"{results['ensemble_score']:.1%}"
        }

# Test
if __name__ == "__main__":
    detector = HybridPlagiarismDetector()
    
    text1 = "The detective carefully examined the clues at the crime scene."
    text2 = "The investigator thoroughly analyzed the evidence from the murder location."
    
    result = detector.ensemble_detection(text1, text2)
    print("Ensemble result:", detector.explain_decision(result))