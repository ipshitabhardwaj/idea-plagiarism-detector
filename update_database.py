# -*- coding: utf-8 -*-
import os
import pickle
from genre_aware_similarity import GenreAwareSimilarity
from genre_classifier import GenreClassifier

def update_story_database():
    """Update the story database with genre information"""
    database_file = "data/story_database.pkl"
    
    if not os.path.exists(database_file):
        print("? Database file not found!")
        return False
    
    try:
        # Load existing database
        with open(database_file, 'rb') as f:
            stories = pickle.load(f)
        
        print(f"?? Updating {len(stories)} stories...")
        
        # Initialize classifiers
        genre_classifier = GenreClassifier()
        similarity = GenreAwareSimilarity()
        
        updated_count = 0
        for story_id, story_data in stories.items():
            text = story_data.get('text', '')
            
            if text:
                # Add genre information
                genres = genre_classifier.predict_genre(text[:2000])  # First 2000 chars
                story_data['genres'] = genres
                
                # Add genre-aware fingerprint
                from plot_analyzer import PlotAnalyzer
                analyzer = PlotAnalyzer()
                story_data['genre_aware_fp'] = {
                    'characters': analyzer.extract_characters(text[:2000]),
                    'plot_points': analyzer.extract_plot_points(text[:2000]),
                    'main_genre': genres[0]['genre'] if genres else 'Unknown'
                }
                
                updated_count += 1
        
        # Save updated database
        with open(database_file, 'wb') as f:
            pickle.dump(stories, f)
        
        print(f"? Updated {updated_count} stories with genre information!")
        return True
        
    except Exception as e:
        print(f"? Error updating database: {e}")
        return False

if __name__ == "__main__":
    update_story_database()