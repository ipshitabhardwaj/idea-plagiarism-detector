import os
from basic_similarity import BasicSimilarity

class IdeaPlagiarismDetector:
    def __init__(self):
        self.similarity = BasicSimilarity()
        self.story_db = {}  # Simple in-memory database
    
    def load_story(self, filepath, name=None):
        """Load a story from file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                text = f.read()
            
            if name is None:
                name = os.path.basename(filepath)
            
            self.story_db[name] = text
            print(f"Loaded: {name} ({len(text):,} characters)")
            return text
        except Exception as e:
            print(f"Error loading {filepath}: {e}")
            return None
    
    def load_sample_library(self):
        """Load all sample stories"""
        print("\nLoading sample story library...")
        sample_dir = "data/raw"
        
        if not os.path.exists(sample_dir):
            print("No sample stories found. Downloading...")
            import download_samples
        
        for filename in os.listdir(sample_dir):
            if filename.endswith('.txt'):
                filepath = os.path.join(sample_dir, filename)
                name = filename.replace('.txt', '').replace('_', ' ').title()
                self.load_story(filepath, name)
        
        print(f"\nLoaded {len(self.story_db)} stories into library")
    
    def compare_two_files(self, file1, file2):
        """Compare two specific files"""
        print(f"\nComparing: {file1} vs {file2}")
        
        text1 = self.load_story(file1, "Document A")
        text2 = self.load_story(file2, "Document B")
        
        if text1 and text2:
            results = self.similarity.compare_texts(text1, text2)
            self.display_results(results)
    
    def compare_to_library(self, filepath):
        """Compare a document to all stories in library"""
        print(f"\nSearching for similar stories to: {os.path.basename(filepath)}")
        
        query_text = self.load_story(filepath, "Query Document")
        if not query_text:
            return
        
        similarities = []
        
        for name, story_text in self.story_db.items():
            if story_text != query_text:
                results = self.similarity.compare_texts(query_text, story_text)
                similarities.append({
                    'name': name,
                    'score': results['combined'],
                    'details': results
                })
        
        similarities.sort(key=lambda x: x['score'], reverse=True)
        
        print(f"\nTop matches found:")
        for i, match in enumerate(similarities[:5], 1):
            print(f"{i}. {match['name']}: {match['score']:.2%}")
            if match['score'] > 0.5:
                print(f"   Possible inspiration detected!")
    
    def display_results(self, results):
        """Display similarity results nicely"""
        print("\n" + "="*50)
        print("SIMILARITY ANALYSIS RESULTS")
        print("="*50)
        
        print(f"\nJaccard Similarity (word overlap):")
        print(f"  Score: {results['jaccard']:.2%}")
        self.display_bar(results['jaccard'])
        
        print(f"\nCosine Similarity (TF-IDF weighted):")
        print(f"  Score: {results['cosine']:.2%}")
        self.display_bar(results['cosine'])
        
        print(f"\nCOMBINED SCORE: {results['combined']:.2%}")
        self.display_bar(results['combined'], length=40)
        
        print(f"\nINTERPRETATION:")
        print(f"  {results['interpretation']}")
        
        print("\n" + "="*50)
    
    def display_bar(self, value, length=30):
        """Display a visual bar for the score"""
        filled = int(value * length)
        bar = "#" * filled + "." * (length - filled)
        print(f"  [{bar}]")

# Main execution
if __name__ == "__main__":
    print("IDEA PLAGIARISM DETECTOR - PROTOTYPE")
    print("="*50)
    
    detector = IdeaPlagiarismDetector()
    
    detector.load_sample_library()
    
    while True:
        print("\n" + "="*50)
        print("MAIN MENU")
        print("1. Compare two specific files")
        print("2. Compare a file to the library")
        print("3. Test with built-in examples")
        print("4. Exit")
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == "1":
            file1 = input("Enter path to first file: ").strip()
            file2 = input("Enter path to second file: ").strip()
            
            if os.path.exists(file1) and os.path.exists(file2):
                detector.compare_two_files(file1, file2)
            else:
                print("One or both files not found!")
        
        elif choice == "2":
            filepath = input("Enter path to file: ").strip()
            if os.path.exists(filepath):
                detector.compare_to_library(filepath)
            else:
                print("File not found!")
        
        elif choice == "3":
            print("\nRunning test cases...")
            test_files = ['data/test_case_1_a.txt', 'data/test_case_1_b.txt']
            if all(os.path.exists(f) for f in test_files):
                detector.compare_two_files(*test_files)
            else:
                print("Test files not found. Creating them...")
                import test_cases
                print("Test files created. Run option 3 again.")
        
        elif choice == "4":
            print("\nGoodbye!")
            break
        
        else:
            print("Invalid choice. Please enter 1-4.")