# -*- coding: utf-8 -*-
import os
from collections import Counter
import math
from preprocess import TextPreprocessor
from genre_classifier import GenreClassifier

class GenreAwareSimilarity:
    def __init__(self):
        self.preprocessor = TextPreprocessor()
        self.genre_classifier = GenreClassifier()
        
        # Genre-specific stopwords (common words in each genre)
        self.genre_stopwords = {
            'Fantasy': {'magic', 'spell', 'wizard', 'dragon', 'castle', 'king'},
            'Mystery': {'detective', 'clue', 'murder', 'crime', 'evidence', 'case'},
            'Romance': {'love', 'heart', 'kiss', 'romance', 'relationship', 'marry'},
            'Horror': {'fear', 'dark', 'blood', 'dead', 'ghost', 'monster'},
            'Science Fiction': {'space', 'alien', 'future', 'robot', 'planet', 'tech'}
        }
    
    def get_genre_filtered_vectors(self, text1, text2):
        """Create TF-IDF vectors with genre-aware filtering"""
        # Get genres for both texts
        genres1 = self.genre_classifier.predict_genre(text1)
        genres2 = self.genre_classifier.predict_genre(text2)
        
        # Get main genre for each
        main_genre1 = genres1[0]['genre'] if genres1 else 'General'
        main_genre2 = genres2[0]['genre'] if genres2 else 'General'
        
        # Preprocess both texts
        tokens1 = self.preprocessor.preprocess(text1)
        tokens2 = self.preprocessor.preprocess(text2)
        
        # Remove genre-specific common words
        if main_genre1 in self.genre_stopwords:
            tokens1 = [t for t in tokens1 if t not in self.genre_stopwords[main_genre1]]
        if main_genre2 in self.genre_stopwords:
            tokens2 = [t for t in tokens2 if t not in self.genre_stopwords[main_genre2]]
        
        # Get all unique words
        all_words = list(set(tokens1 + tokens2))
        
        # Term Frequency
        tf1 = Counter(tokens1)
        tf2 = Counter(tokens2)
        
        # Inverse Document Frequency
        idf = {}
        for word in all_words:
            doc_count = 0
            if word in tokens1:
                doc_count += 1
            if word in tokens2:
                doc_count += 1
            idf[word] = math.log(2 / (doc_count + 1)) + 1
        
        # Create vectors
        vector1 = [tf1.get(word, 0) * idf[word] for word in all_words]
        vector2 = [tf2.get(word, 0) * idf[word] for word in all_words]
        
        return vector1, vector2, all_words
    
    def cosine_similarity(self, vec1, vec2):
        """Calculate cosine similarity"""
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        norm1 = math.sqrt(sum(a * a for a in vec1))
        norm2 = math.sqrt(sum(b * b for b in vec2))
        
        if norm1 * norm2 == 0:
            return 0
        
        return dot_product / (norm1 * norm2)
    
    def jaccard_similarity(self, text1, text2):
        """Genre-aware Jaccard similarity"""
        # Get genres
        genres1 = self.genre_classifier.predict_genre(text1)
        genres2 = self.genre_classifier.predict_genre(text2)
        
        # Check if genres match
        genre_match = False
        for g1 in genres1[:2]:
            for g2 in genres2[:2]:
                if g1['genre'] == g2['genre'] and g1['probability'] > 0.3 and g2['probability'] > 0.3:
                    genre_match = True
                    break
        
        # Preprocess
        tokens1 = set(self.preprocessor.preprocess(text1))
        tokens2 = set(self.preprocessor.preprocess(text2))
        
        intersection = len(tokens1.intersection(tokens2))
        union = len(tokens1.union(tokens2))
        
        if union == 0:
            return 0
        
        base_similarity = intersection / union
        
        # Boost similarity if genres match
        if genre_match:
            return min(base_similarity * 1.5, 1.0)
        
        return base_similarity
    
    def compare_texts(self, text1, text2):
        """Compare two texts with genre awareness"""
        # Basic similarity metrics
        jaccard = self.jaccard_similarity(text1, text2)
        
        # Genre-aware TF-IDF cosine similarity
        vec1, vec2, _ = self.get_genre_filtered_vectors(text1, text2)
        cosine = self.cosine_similarity(vec1, vec2)
        
        # Genre compatibility bonus
        genres1 = self.genre_classifier.predict_genre(text1)
        genres2 = self.genre_classifier.predict_genre(text2)
        
        genre_compatibility = 0
        for g1 in genres1[:2]:
            for g2 in genres2[:2]:
                if g1['genre'] == g2['genre']:
                    genre_compatibility = max(genre_compatibility, 
                                            (g1['probability'] + g2['probability']) / 2)
        
        # Combined score with genre weighting
        combined = (jaccard * 0.3) + (cosine * 0.4) + (genre_compatibility * 0.3)
        
        return {
            'jaccard': jaccard,
            'cosine': cosine,
            'genre_compatibility': genre_compatibility,
            'combined': combined,
            'interpretation': self.interpret_score(combined)
        }
    
    def interpret_score(self, score):
        if score >= 0.7:
            return "Very High - Strong conceptual similarity"
        elif score >= 0.5:
            return "High - Significant similarities"
        elif score >= 0.3:
            return "Medium - Some shared elements"
        elif score >= 0.15:
            return "Low - Minor similarities"
        else:
            return "Very Low - Essentially different"

# Test
if __name__ == "__main__":
    similarity = GenreAwareSimilarity()
    
    hp_text = "A young wizard goes to magic school and learns spells."
    sherlock_text = "A detective investigates a mysterious murder."
    
    print("HP vs HP:", similarity.compare_texts(hp_text, hp_text)['combined'])
    print("HP vs Sherlock:", similarity.compare_texts(hp_text, sherlock_text)['combined'])