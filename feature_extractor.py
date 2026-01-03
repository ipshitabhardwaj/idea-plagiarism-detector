# -*- coding: utf-8 -*-
import re
from collections import Counter
import math

class FeatureExtractor:
    def __init__(self):
        # Common literary themes with associated keywords
        self.themes = {
            'love_romance': ['love', 'heart', 'romance', 'passion', 'kiss', 'marry', 'wedding'],
            'revenge': ['revenge', 'vengeance', 'payback', 'retribution', 'avenge'],
            'betrayal': ['betray', 'traitor', 'trust', 'loyalty', 'deceive', 'backstab'],
            'coming_of_age': ['grow', 'mature', 'age', 'learn', 'experience', 'young', 'old'],
            'good_vs_evil': ['good', 'evil', 'moral', 'right', 'wrong', 'angel', 'devil'],
            'death': ['die', 'death', 'dead', 'kill', 'murder', 'grave', 'bury'],
            'family': ['family', 'father', 'mother', 'son', 'daughter', 'parent', 'child'],
            'friendship': ['friend', 'companion', 'ally', 'buddy', 'pal', 'loyal']
        }
        
        # Character archetypes
        self.archetypes = {
            'hero': ['brave', 'courage', 'save', 'protect', 'hero', 'champion'],
            'villain': ['evil', 'villain', 'enemy', 'dark', 'cruel', 'wicked'],
            'mentor': ['wise', 'teach', 'guide', 'old', 'experience', 'master'],
            'trickster': ['trick', 'joke', 'fool', 'mischief', 'clever', 'deceive'],
            'lover': ['love', 'romance', 'beautiful', 'handsome', 'passion', 'heart'],
            'outcast': ['alone', 'lonely', 'exile', 'stranger', 'different', 'reject']
        }
    
    def extract_plot_points(self, text):
        """Extract key plot elements"""
        sentences = re.split(r'[.!?]+', text.lower())
        
        plot_features = {
            'conflict_words': 0,
            'resolution_words': 0,
            'character_intros': 0,
            'dialogue_indicators': 0
        }
        
        conflict_keywords = ['fight', 'war', 'battle', 'argue', 'conflict', 'problem', 'enemy']
        resolution_keywords = ['solve', 'resolve', 'end', 'finish', 'win', 'lose', 'conclusion']
        dialogue_indicators = ['said', 'asked', 'replied', 'shouted', 'whispered', 'answered']
        
        for sentence in sentences:
            words = sentence.split()
            if any(word in words for word in conflict_keywords):
                plot_features['conflict_words'] += 1
            if any(word in words for word in resolution_keywords):
                plot_features['resolution_words'] += 1
            if any(word in words for word in dialogue_indicators):
                plot_features['dialogue_indicators'] += 1
        
        return plot_features
    
    def extract_themes(self, text):
        """Detect which themes are present"""
        text_lower = text.lower()
        theme_scores = {}
        
        for theme_name, keywords in self.themes.items():
            score = 0
            for keyword in keywords:
                score += text_lower.count(keyword)
            if score > 0:
                theme_scores[theme_name] = score
        
        # Normalize scores
        total = sum(theme_scores.values())
        if total > 0:
            return {k: v/total for k, v in theme_scores.items()}
        return {}
    
    def extract_character_archetypes(self, text):
        """Detect character archetypes present"""
        text_lower = text.lower()
        archetype_scores = {}
        
        for archetype, keywords in self.archetypes.items():
            score = 0
            for keyword in keywords:
                score += text_lower.count(keyword)
            if score > 0:
                archetype_scores[archetype] = score
        
        # Get top 3 archetypes
        sorted_archetypes = sorted(archetype_scores.items(), key=lambda x: x[1], reverse=True)[:3]
        return dict(sorted_archetypes)
    
    def extract_story_fingerprint(self, text):
        """Create a comprehensive fingerprint of the story"""
        words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
        word_freq = Counter(words)
        
        # Get top 50 words (excluding very common words)
        common_words = {'the', 'and', 'was', 'were', 'had', 'that', 'this', 'with', 'for', 'from'}
        keywords = [(word, count) for word, count in word_freq.most_common(100) 
                   if word not in common_words]
        
        fingerprint = {
            'word_vector': dict(keywords[:50]),  # Top 50 unique words
            'themes': self.extract_themes(text),
            'archetypes': self.extract_character_archetypes(text),
            'plot_features': self.extract_plot_points(text),
            'stats': {
                'word_count': len(words),
                'sentence_count': len(re.split(r'[.!?]+', text)),
                'avg_word_length': sum(len(w) for w in words) / len(words) if words else 0
            }
        }
        
        return fingerprint

# Test the extractor
if __name__ == "__main__":
    extractor = FeatureExtractor()
    
    test_text = """A young wizard discovers he has magical powers. He goes to a school for wizards 
    where he makes friends and enemies. He learns about a dark wizard who killed his parents. 
    With his friends, he fights against the dark forces."""
    
    fingerprint = extractor.extract_story_fingerprint(test_text)
    print("Themes found:", fingerprint['themes'])
    print("Archetypes:", fingerprint['archetypes'])
    print("Top keywords:", list(fingerprint['word_vector'].keys())[:10])