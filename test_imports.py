print("?? Testing all imports...")
print("="*50)

# Test 1: plot_analyzer
try:
    from plot_analyzer import PlotAnalyzer
    print("? plot_analyzer.PlotAnalyzer - SUCCESS")
except Exception as e:
    print(f"? plot_analyzer.PlotAnalyzer - FAILED: {e}")

# Test 2: genre_classifier
try:
    from genre_classifier import GenreClassifier
    print("? genre_classifier.GenreClassifier - SUCCESS")
except Exception as e:
    print(f"? genre_classifier.GenreClassifier - FAILED: {e}")

# Test 3: advanced_nlp
try:
    from advanced_nlp import AdvancedSimilarity
    print("? advanced_nlp.AdvancedSimilarity - SUCCESS")
except Exception as e:
    print(f"? advanced_nlp.AdvancedSimilarity - FAILED: {e}")

# Test 4: basic_similarity
try:
    from basic_similarity import BasicSimilarity
    print("? basic_similarity.BasicSimilarity - SUCCESS")
except Exception as e:
    print(f"? basic_similarity.BasicSimilarity - FAILED: {e}")

# Test 5: preprocess
try:
    from preprocess import TextPreprocessor
    print("? preprocess.TextPreprocessor - SUCCESS")
except Exception as e:
    print(f"? preprocess.TextPreprocessor - FAILED: {e}")

print("="*50)
print("Testing complete!")