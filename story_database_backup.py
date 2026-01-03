# -*- coding: utf-8 -*-
import os
import json
import pickle
from feature_extractor import FeatureExtractor
from preprocess import TextPreprocessor

class StoryDatabase:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.raw_dir = os.path.join(data_dir, "raw")
        self.processed_dir = os.path.join(data_dir, "processed")
        self.database_file = os.path.join(data_dir, "story_database.pkl")
        
        self.extractor = FeatureExtractor()
        self.preprocessor = TextPreprocessor()
        
        # In-memory database
        self.stories = {}  # {story_id: {name, text, fingerprint, metadata}}
        
        # Create directories if they don't exist
        os.makedirs(self.raw_dir, exist_ok=True)
        os.makedirs(self.processed_dir, exist_ok=True)
    
    def load_all_stories(self):
        """Load all stories from data/raw directory"""
        print("?? Loading story database...")
        
        if not os.path.exists(self.raw_dir):
            print("? No raw data directory found!")
            return False
        
        # Check if we have cached database
        if os.path.exists(self.database_file):
            try:
                with open(self.database_file, 'rb') as f:
                    self.stories = pickle.load(f)
                print(f"? Loaded {len(self.stories)} stories from cache")
                return True
            except:
                print("?? Could not load cache, rebuilding...")
        
        # Process all text files
        txt_files = [f for f in os.listdir(self.raw_dir) if f.endswith('.txt')]
        
        if not txt_files:
            print("?? No text files found in data/raw/")
            print("   Run: python download_samples.py")
            return False
        
        for filename in txt_files:
            story_id = filename.replace('.txt', '')
            filepath = os.path.join(self.raw_dir, filename)
            
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    text = f.read()
                
                # Clean the text (remove Project Gutenberg headers/footers)
                text = self.clean_gutenberg_text(text)
                
                # Create fingerprint
                fingerprint = self.extractor.extract_story_fingerprint(text)
                
                # Extract metadata
                name = story_id.replace('_', ' ').title()
                
                self.stories[story_id] = {
                    'id': story_id,
                    'name': name,
                    'text': text[:10000],  # First 10k chars for speed
                    'full_text': text,
                    'fingerprint': fingerprint,
                    'filepath': filepath,
                    'word_count': len(text.split()),
                    'keywords': self.preprocessor.extract_keywords(text, top_n=30)
                }
                
                print(f"? Processed: {name}")
                
            except Exception as e:
                print(f"? Error processing {filename}: {e}")
        
        # Save to cache
        self.save_database()
        
        print(f"\n?? Database ready! {len(self.stories)} stories loaded.")
        return True
    
    def clean_gutenberg_text(self, text):
        """Remove Project Gutenberg headers and footers"""
        # Find start of actual book (after *** START OF...)
        start_markers = ['*** START OF', '***START OF', '*END*THE SMALL PRINT']
        end_markers = ['*** END OF', '***END OF', 'End of the Project Gutenberg']
        
        start_idx = 0
        for marker in start_markers:
            idx = text.find(marker)
            if idx != -1:
                # Find next newline after marker
                start_idx = text.find('\n', idx)
                if start_idx != -1:
                    start_idx += 1
                break
        
        # Find end of book
        end_idx = len(text)
        for marker in end_markers:
            idx = text.find(marker)
            if idx != -1 and idx > start_idx:
                end_idx = idx
                break
        
        if start_idx > 0:
            cleaned = text[start_idx:end_idx].strip()
        else:
            cleaned = text.strip()
        
        # Remove excessive whitespace
        cleaned = ' '.join(cleaned.split())
        return cleaned
    
    def save_database(self):
        """Save database to disk"""
        try:
            with open(self.database_file, 'wb') as f:
                pickle.dump(self.stories, f)
            print(f"?? Database saved: {self.database_file}")
        except Exception as e:
            print(f"? Could not save database: {e}")
    
    def find_similar_stories(self, query_text, top_n=10, threshold=0.2):
        """Find stories similar to query text"""
        from basic_similarity import BasicSimilarity
        similarity = BasicSimilarity()
        
        results = []
        
        for story_id, story_data in self.stories.items():
            # Compare with database story
            comparison = similarity.compare_texts(query_text, story_data['text'])
            
            # Additional feature-based similarity
            query_fp = self.extractor.extract_story_fingerprint(query_text)
            theme_similarity = self.compare_fingerprints(query_fp, story_data['fingerprint'])
            
            # Combined score (70% text similarity, 30% feature similarity)
            combined = (comparison['combined'] * 0.7) + (theme_similarity * 0.3)
            
            if combined >= threshold:
                results.append({
                    'id': story_id,
                    'name': story_data['name'],
                    'similarity_score': combined,
                    'text_similarity': comparison['combined'],
                    'feature_similarity': theme_similarity,
                    'details': comparison,
                    'keywords': story_data['keywords'][:10]
                })
        
        # Sort by combined similarity
        results.sort(key=lambda x: x['similarity_score'], reverse=True)
        return results[:top_n]
    
    def compare_fingerprints(self, fp1, fp2):
        """Compare two story fingerprints"""
        if not fp1 or not fp2:
            return 0.0
        
        # Compare themes
        themes1 = set(fp1.get('themes', {}).keys())
        themes2 = set(fp2.get('themes', {}).keys())
        theme_sim = len(themes1.intersection(themes2)) / len(themes1.union(themes2)) if themes1.union(themes2) else 0
        
        # Compare archetypes
        arch1 = set(fp1.get('archetypes', {}).keys())
        arch2 = set(fp2.get('archetypes', {}).keys())
        arch_sim = len(arch1.intersection(arch2)) / len(arch1.union(arch2)) if arch1.union(arch2) else 0
        
        # Compare keywords (top 20 words)
        words1 = set(list(fp1.get('word_vector', {}).keys())[:20])
        words2 = set(list(fp2.get('word_vector', {}).keys())[:20])
        word_sim = len(words1.intersection(words2)) / len(words1.union(words2)) if words1.union(words2) else 0
        
        # Weighted average
        return (theme_sim * 0.4) + (arch_sim * 0.3) + (word_sim * 0.3)
    
    def add_story(self, text, name="Custom Story"):
        """Add a custom story to database (temporary)"""
        story_id = f"custom_{len(self.stories)}"
        
        fingerprint = self.extractor.extract_story_fingerprint(text)
        
        self.stories[story_id] = {
            'id': story_id,
            'name': name,
            'text': text,
            'fingerprint': fingerprint,
            'keywords': self.preprocessor.extract_keywords(text, top_n=30)
        }
        
        return story_id
    
    def get_story_info(self, story_id):
        """Get information about a specific story"""
        return self.stories.get(story_id)

# Test the database
if __name__ == "__main__":
    db = StoryDatabase()
    if db.load_all_stories():
        print(f"\n?? Database stats:")
        print(f"Total stories: {len(db.stories)}")
        
        # Test with a query
        test_query = "A detective solves crimes using logic and observation."
        print(f"\n?? Testing query: '{test_query}'")
        
        similar = db.find_similar_stories(test_query, top_n=3)
        
        if similar:
            print("\n?? Most similar stories:")
            for story in similar:
                print(f"- {story['name']}: {story['similarity_score']:.1%}")
        else:
            print("No similar stories found.")