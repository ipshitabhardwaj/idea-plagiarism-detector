# -*- coding: utf-8 -*-
import re
from collections import Counter

class PlotAnalyzer:
    def __init__(self):
        # Plot structure keywords - EXPANDED
        self.plot_keywords = {
            'introduction': ['once', 'begin', 'start', 'first', 'long ago', 'awakens', 'discovers'],
            'conflict': ['problem', 'trouble', 'danger', 'enemy', 'fight', 'battle', 'thirsty', 'hungry'],
            'character': ['vampire', 'wizard', 'detective', 'ghost', 'monster', 'dragon', 'witch'],
            'setting': ['castle', 'forest', 'city', 'sleep', 'centuries', 'ancient', 'old'],
            'action': ['drink', 'blood', 'kill', 'attack', 'chase', 'escape', 'save'],
            'climax': ['finally', 'suddenly', 'realized', 'discovered', 'secret', 'truth'],
            'resolution': ['ended', 'solved', 'learned', 'returned', 'happy', 'sad', 'died']
        }
        
        # Character entities (including common nouns)
        self.character_entities = {
            'vampire', 'ghost', 'monster', 'dragon', 'witch', 'wizard', 'detective',
            'knight', 'prince', 'princess', 'king', 'queen', 'doctor', 'professor'
        }
    
    def extract_characters(self, text):
        """Improved character extraction - finds both names and common entities"""
        if not text:
            return []
        
        characters = []
        
        # Method 1: Find capitalized names (traditional)
        sentences = re.split(r'[.!?]+', text)
        for sentence in sentences[1:]:  # Skip first
            words = sentence.strip().split()
            for word in words:
                clean_word = word.strip('.,!?;:"\'')
                if (len(clean_word) > 2 and clean_word[0].isupper() and 
                    clean_word[1:].islower() and clean_word.isalpha()):
                    characters.append(clean_word)
        
        # Method 2: Find character entities (vampire, wizard, etc.)
        text_lower = text.lower()
        for entity in self.character_entities:
            if entity in text_lower:
                characters.append(entity.title())  # Capitalize
        
        # Remove duplicates and limit
        unique_chars = list(set(characters))
        return unique_chars[:8]
    
    def extract_plot_points(self, text):
        """Detect plot points using keywords"""
        if not text:
            return {}
        
        text_lower = text.lower()
        plot_points = {}
        
        for point, keywords in self.plot_keywords.items():
            count = sum(1 for keyword in keywords if keyword in text_lower)
            if count > 0:
                plot_points[point] = count
        
        return plot_points
    
    def analyze_story_arc(self, text):
        """Simple sentiment analysis"""
        if not text:
            return []
        
        positive_words = ['happy', 'love', 'good', 'great', 'save', 'help', 'friend']
        negative_words = ['sad', 'hate', 'bad', 'kill', 'thirsty', 'blood', 'dark', 'death']
        
        sentences = re.split(r'[.!?]+', text)
        arc = []
        
        for i, sentence in enumerate(sentences[:15]):
            if not sentence.strip():
                continue
            
            pos_count = sum(1 for word in positive_words if word in sentence.lower())
            neg_count = sum(1 for word in negative_words if word in sentence.lower())
            
            sentiment = (pos_count - neg_count) / max(len(sentence.split()), 1)
            
            arc.append({
                'position': i / max(len(sentences), 1),
                'sentiment': max(-1, min(1, sentiment)),
                'sentence': sentence[:60] + '...' if len(sentence) > 60 else sentence
            })
        
        return arc

# Test
if __name__ == "__main__":
    analyzer = PlotAnalyzer()
    
    test_text = "A vampire awakens after centuries of sleep. He is thirsty for blood."
    
    print("Characters:", analyzer.extract_characters(test_text))
    print("Plot points:", analyzer.extract_plot_points(test_text))
    print("? Fixed analyzer ready!")