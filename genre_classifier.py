# -*- coding: utf-8 -*-
import re
from collections import Counter

class GenreClassifier:
    def __init__(self):
        self.genre_keywords = {
            'Fantasy': {
                'keywords': ['wizard', 'magic', 'spell', 'dragon', 'castle', 'kingdom', 
                           'witch', 'wand', 'potion', 'enchanted', 'mythical', 'quest'],
                'weight': 2.0  # Higher weight for fantasy keywords
            },
            'Science Fiction': {
                'keywords': ['space', 'alien', 'robot', 'future', 'planet', 'spaceship',
                           'technology', 'AI', 'cyber', 'quantum', 'laser', 'android'],
                'weight': 2.0
            },
            'Mystery': {
                'keywords': ['detective', 'murder', 'clue', 'secret', 'solve', 'crime',
                           'investigate', 'evidence', 'suspect', 'mystery', 'case'],
                'weight': 1.5
            },
            'Romance': {
                'keywords': ['love', 'heart', 'kiss', 'romance', 'marry', 'passion',
                           'relationship', 'date', 'sweetheart', 'affection', 'couple'],
                'weight': 1.5
            },
            'Horror': {
                'keywords': ['fear', 'ghost', 'monster', 'dark', 'scary', 'terror',
                           'horror', 'blood', 'dead', 'creepy', 'nightmare', 'haunted'],
                'weight': 1.5
            },
            'Adventure': {
                'keywords': ['journey', 'quest', 'explore', 'danger', 'treasure', 'adventure',
                           'expedition', 'discover', 'travel', 'mission', 'expedition'],
                'weight': 1.5
            }
        }
    
    def predict_genre(self, text):
        """Improved genre prediction with weighted keywords"""
        if not text:
            return [{'genre': 'Unknown', 'probability': 1.0}]
        
        text_lower = text.lower()
        scores = {}
        
        for genre, data in self.genre_keywords.items():
            score = 0
            keywords = data['keywords']
            weight = data['weight']
            
            for keyword in keywords:
                # Count occurrences with word boundaries
                occurrences = len(re.findall(r'\b' + keyword + r'\b', text_lower))
                score += occurrences * weight
            
            scores[genre] = score
        
        # Add bonus for multiple keywords from same genre
        for genre in scores:
            if scores[genre] > 3:  # If multiple keywords found
                scores[genre] *= 1.5
        
        # Normalize to probabilities
        total = sum(scores.values())
        if total > 0:
            for genre in scores:
                scores[genre] = scores[genre] / total
        else:
            # If no keywords found, use default
            return [{'genre': 'General Fiction', 'probability': 1.0}]
        
        # Convert to sorted list
        results = [{'genre': genre, 'probability': prob} 
                  for genre, prob in scores.items() if prob > 0.05]  # Filter very low scores
        
        results.sort(key=lambda x: x['probability'], reverse=True)
        
        return results[:3]

# Test
if __name__ == "__main__":
    classifier = GenreClassifier()
    
    hp_text = "A young wizard goes to magic school and learns spells."
    print("Harry Potter style:", classifier.predict_genre(hp_text))
    
    mystery_text = "A detective investigates a murder with strange clues."
    print("Mystery style:", classifier.predict_genre(mystery_text))