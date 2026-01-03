import os
from collections import Counter
import math
from preprocess import TextPreprocessor

class BasicSimilarity:
    def __init__(self):
        self.preprocessor = TextPreprocessor()
    
    def get_tf_idf_vectors(self, text1, text2):
        """Create simple TF-IDF vectors for two texts"""
        # Preprocess both texts
        tokens1 = self.preprocessor.preprocess(text1)
        tokens2 = self.preprocessor.preprocess(text2)
        
        # Get all unique words
        all_words = list(set(tokens1 + tokens2))
        
        # Term Frequency for each document
        tf1 = Counter(tokens1)
        tf2 = Counter(tokens2)
        
        # Inverse Document Frequency (simplified for 2 docs)
        idf = {}
        for word in all_words:
            # Count in how many documents the word appears
            doc_count = 0
            if word in tokens1:
                doc_count += 1
            if word in tokens2:
                doc_count += 1
            idf[word] = math.log(2 / (doc_count + 1)) + 1  # +1 to avoid division by zero
        
        # Create TF-IDF vectors
        vector1 = [tf1.get(word, 0) * idf[word] for word in all_words]
        vector2 = [tf2.get(word, 0) * idf[word] for word in all_words]
        
        return vector1, vector2, all_words
    
    def cosine_similarity(self, vec1, vec2):
        """Calculate cosine similarity between two vectors"""
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        norm1 = math.sqrt(sum(a * a for a in vec1))
        norm2 = math.sqrt(sum(b * b for b in vec2))
        
        if norm1 * norm2 == 0:
            return 0
        
        return dot_product / (norm1 * norm2)
    
    def jaccard_similarity(self, text1, text2):
        """Calculate Jaccard similarity between sets of words"""
        tokens1 = set(self.preprocessor.preprocess(text1))
        tokens2 = set(self.preprocessor.preprocess(text2))
        
        intersection = len(tokens1.intersection(tokens2))
        union = len(tokens1.union(tokens2))
        
        if union == 0:
            return 0
        
        return intersection / union
    
    def compare_texts(self, text1, text2):
        """Compare two texts and return multiple similarity scores"""
        # Basic similarity metrics
        jaccard = self.jaccard_similarity(text1, text2)
        
        # TF-IDF cosine similarity
        vec1, vec2, _ = self.get_tf_idf_vectors(text1, text2)
        cosine = self.cosine_similarity(vec1, vec2)
        
        # Combined score (weighted average)
        combined = (jaccard * 0.3) + (cosine * 0.7)
        
        return {
            'jaccard': jaccard,
            'cosine': cosine,
            'combined': combined,
            'interpretation': self.interpret_score(combined)
        }
    
    def interpret_score(self, score):
        """Interpret what the similarity score means"""
        if score >= 0.8:
            return "Very High - Possible direct copying or very close adaptation"
        elif score >= 0.6:
            return "High - Strong similarities, likely inspired by"
        elif score >= 0.4:
            return "Moderate - Some shared elements"
        elif score >= 0.2:
            return "Low - Minor similarities"
        else:
            return "Very Low - Essentially different stories"

# Test with sample files
if __name__ == "__main__":
    similarity = BasicSimilarity()
    
    # Load test case
    try:
        with open('data/test_case_1_a.txt', 'r') as f:
            text1 = f.read()
        with open('data/test_case_1_b.txt', 'r') as f:
            text2 = f.read()
        
        print("?? Comparing two 'star-crossed lovers' stories...")
        results = similarity.compare_texts(text1, text2)
        
        print(f"\n?? Similarity Results:")
        print(f"Jaccard Similarity: {results['jaccard']:.2%}")
        print(f"Cosine Similarity: {results['cosine']:.2%}")
        print(f"Combined Score: {results['combined']:.2%}")
        print(f"\n?? Interpretation: {results['interpretation']}")
        
    except FileNotFoundError:
        print("?? Test files not found. Running download_samples.py first...")
        # Create a simple test
        text1 = "Two lovers from enemy families meet and fall in love."
        text2 = "A boy and girl from rival gangs fall in love at a dance."
        
        results = similarity.compare_texts(text1, text2)
        print(f"Test similarity: {results['combined']:.2%}")