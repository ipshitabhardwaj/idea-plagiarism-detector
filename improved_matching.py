# -*- coding: utf-8 -*-
import re
from collections import Counter

class ImprovedMatcher:
    def __init__(self):
        # Story archetypes and their keywords
        self.archetypes = {
            'wizard_school': [
                'wizard', 'witch', 'magic', 'spell', 'school', 'learn', 'hogwarts',
                'magical', 'wand', 'potion', 'enchant', 'curse', 'charm', 'transfiguration'
            ],
            'detective_mystery': [
                'detective', 'investigate', 'clue', 'murder', 'crime', 'evidence',
                'suspect', 'mystery', 'case', 'solve', 'police', 'investigation'
            ],
            'vampire_horror': [
                'vampire', 'blood', 'undead', 'night', 'fang', 'coffin', 'transylvania',
                'garlic', 'cross', 'stake', 'eternal', 'darkness', 'nosferatu'
            ],
            'romance': [
                'love', 'heart', 'kiss', 'romance', 'relationship', 'marry',
                'passion', 'affection', 'sweetheart', 'date', 'couple', 'wedding'
            ],
            'space_sci_fi': [
                'space', 'alien', 'planet', 'spaceship', 'laser', 'warp', 'galaxy',
                'orbit', 'astronaut', 'extraterrestrial', 'nebula', 'cosmos'
            ]
        }
    
    def calculate_archetype_similarity(self, text1, text2):
        """Check if stories share the same archetype"""
        text1_lower = text1.lower()
        text2_lower = text2.lower()
        
        # Find archetypes for each text
        arch1_scores = {}
        arch2_scores = {}
        
        for archetype, keywords in self.archetypes.items():
            score1 = sum(1 for keyword in keywords if keyword in text1_lower)
            score2 = sum(1 for keyword in keywords if keyword in text2_lower)
            
            if score1 > 0:
                arch1_scores[archetype] = score1
            if score2 > 0:
                arch2_scores[archetype] = score2
        
        # Check for matching archetypes
        common_archetypes = set(arch1_scores.keys()).intersection(set(arch2_scores.keys()))
        
        if common_archetypes:
            # Calculate similarity based on shared archetypes
            total_keywords1 = sum(arch1_scores.values())
            total_keywords2 = sum(arch2_scores.values())
            
            if total_keywords1 > 0 and total_keywords2 > 0:
                # Weight for shared archetypes
                shared_score = sum(min(arch1_scores[a], arch2_scores[a]) for a in common_archetypes)
                return shared_score / max(total_keywords1, total_keywords2)
        
        return 0.0
    
    def extract_story_elements(self, text):
        """Extract key story elements for better matching"""
        elements = {
            'magic_keywords': ['wizard', 'witch', 'magic', 'spell', 'wand', 'potion'],
            'school_keywords': ['school', 'learn', 'teach', 'class', 'student', 'teacher'],
            'fantasy_keywords': ['dragon', 'castle', 'kingdom', 'knight', 'quest', 'prophecy'],
            'family_keywords': ['parent', 'mother', 'father', 'orphan', 'family', 'relative']
        }
        
        text_lower = text.lower()
        scores = {}
        
        for element_type, keywords in elements.items():
            count = sum(1 for keyword in keywords if keyword in text_lower)
            if count > 0:
                scores[element_type] = count
        
        return scores

# Test
if __name__ == "__main__":
    matcher = ImprovedMatcher()
    
    hp_text = "A young wizard goes to magic school."
    sherlock_text = "A detective investigates a crime."
    
    print("Archetype similarity:", matcher.calculate_archetype_similarity(hp_text, sherlock_text))
    print("HP elements:", matcher.extract_story_elements(hp_text))
    print("Sherlock elements:", matcher.extract_story_elements(sherlock_text))