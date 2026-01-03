# -*- coding: utf-8 -*-
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report
import joblib
import json

class PlagiarismMLModel:
    """Real ML model for plagiarism detection"""
    
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.vectorizer = None
        self.is_trained = False
    
    def create_training_features(self, text1, text2):
        """Extract features for ML training"""
        from basic_similarity import BasicSimilarity
        from genre_classifier import GenreClassifier
        from plot_analyzer import PlotAnalyzer
        
        similarity = BasicSimilarity()
        genre_clf = GenreClassifier()
        analyzer = PlotAnalyzer()
        
        features = []
        
        # 1. Text similarity features
        sim_result = similarity.compare_texts(text1, text2)
        features.extend([
            sim_result['jaccard'],
            sim_result['cosine'],
            sim_result['combined']
        ])
        
        # 2. Genre compatibility
        genres1 = genre_clf.predict_genre(text1)
        genres2 = genre_clf.predict_genre(text2)
        
        genre_match = 0
        for g1 in genres1[:2]:
            for g2 in genres2[:2]:
                if g1['genre'] == g2['genre']:
                    genre_match = max(genre_match, (g1['probability'] + g2['probability']) / 2)
        features.append(genre_match)
        
        # 3. Character overlap
        chars1 = analyzer.extract_characters(text1)
        chars2 = analyzer.extract_characters(text2)
        
        if chars1 and chars2:
            char_overlap = len(set(chars1).intersection(set(chars2))) / len(set(chars1).union(set(chars2)))
        else:
            char_overlap = 0
        features.append(char_overlap)
        
        # 4. Plot point similarity
        plot1 = analyzer.extract_plot_points(text1)
        plot2 = analyzer.extract_plot_points(text2)
        
        if plot1 and plot2:
            plot_sim = len(set(plot1.keys()).intersection(set(plot2.keys()))) / len(set(plot1.keys()).union(set(plot2.keys())))
        else:
            plot_sim = 0
        features.append(plot_sim)
        
        return np.array(features)
    
    def create_synthetic_dataset(self, num_samples=1000):
        """Create synthetic training data"""
        print(f"?? Creating synthetic dataset with {num_samples} samples...")
        
        X = []
        y = []
        
        # Story templates for different genres
        templates = {
            'fantasy': ["wizard", "magic", "dragon", "castle", "spell", "quest"],
            'mystery': ["detective", "murder", "clue", "secret", "solve", "crime"],
            'romance': ["love", "heart", "kiss", "romance", "marry", "passion"],
            'horror': ["fear", "ghost", "monster", "dark", "scary", "terror"]
        }
        
        import random
        
        for _ in range(num_samples):
            # Randomly decide if similar or not
            is_similar = random.random() > 0.5
            
            if is_similar:
                # Similar stories: same genre, similar words
                genre = random.choice(list(templates.keys()))
                words = templates[genre]
                
                # Create two similar stories
                story1 = " ".join(random.sample(words, 4)) + "."
                story2 = " ".join(random.sample(words, 4)) + "."
                
                label = 1  # Similar
            else:
                # Different stories: different genres
                genre1, genre2 = random.sample(list(templates.keys()), 2)
                words1 = templates[genre1]
                words2 = templates[genre2]
                
                story1 = " ".join(random.sample(words1, 4)) + "."
                story2 = " ".join(random.sample(words2, 4)) + "."
                
                label = 0  # Different
            
            # Extract features
            features = self.create_training_features(story1, story2)
            X.append(features)
            y.append(label)
        
        return np.array(X), np.array(y)
    
    def train(self, X=None, y=None):
        """Train the ML model"""
        print("?? Training ML model...")
        
        if X is None or y is None:
            X, y = self.create_synthetic_dataset(500)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train
        self.model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        print(f"? Model trained with {accuracy:.1%} accuracy")
        print("Classification Report:")
        print(classification_report(y_test, y_pred))
        
        self.is_trained = True
        
        # Save model
        joblib.dump(self.model, 'models/plagiarism_model.pkl')
        print("?? Model saved to models/plagiarism_model.pkl")
        
        return accuracy
    
    def predict(self, text1, text2, threshold=0.5):
        """Predict if two stories are similar"""
        if not self.is_trained:
            self.train()
        
        features = self.create_training_features(text1, text2).reshape(1, -1)
        probability = self.model.predict_proba(features)[0][1]
        
        return {
            'probability': float(probability),
            'is_similar': probability > threshold,
            'confidence': 'high' if probability > 0.7 else 'medium' if probability > 0.3 else 'low'
        }
    
    def explain_prediction(self, text1, text2):
        """Explain why the model made its prediction"""
        prediction = self.predict(text1, text2)
        
        from basic_similarity import BasicSimilarity
        similarity = BasicSimilarity()
        sim_result = similarity.compare_texts(text1, text2)
        
        explanation = {
            'ml_probability': prediction['probability'],
            'text_similarity': sim_result['combined'],
            'verdict': 'SIMILAR' if prediction['is_similar'] else 'DIFFERENT',
            'confidence': prediction['confidence']
        }
        
        return explanation

# Train and test
if __name__ == "__main__":
    ml_model = PlagiarismMLModel()
    
    # Train
    accuracy = ml_model.train()
    
    # Test
    test_cases = [
        ("A wizard casts a magic spell", "A witch performs an enchantment", True),
        ("A detective solves a murder", "A dragon guards a castle", False),
        ("Two people fall in love", "A romance blossoms between them", True)
    ]
    
    print("\n?? Testing ML model:")
    for text1, text2, expected in test_cases:
        result = ml_model.predict(text1, text2)
        correct = result['is_similar'] == expected
        print(f"'{text1}' vs '{text2}'")
        print(f"  Prediction: {result['is_similar']} (prob: {result['probability']:.1%})")
        print(f"  Expected: {expected} | {'? CORRECT' if correct else '? WRONG'}")
        print()