import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import string

class TextPreprocessor:
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()
        self.punctuation = set(string.punctuation)
        
    def clean_text(self, text):
        """Basic text cleaning"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters but keep basic punctuation for now
        text = re.sub(r'[^\w\s.,!?;:]', ' ', text)
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def tokenize(self, text):
        """Tokenize text into words"""
        return word_tokenize(text)
    
    def remove_stopwords(self, tokens):
        """Remove common stopwords"""
        return [word for word in tokens if word not in self.stop_words]
    
    def lemmatize(self, tokens):
        """Reduce words to their base form"""
        return [self.lemmatizer.lemmatize(word) for word in tokens]
    
    def preprocess(self, text):
        """Complete preprocessing pipeline"""
        # Step 1: Clean text
        cleaned = self.clean_text(text)
        
        # Step 2: Tokenize
        tokens = self.tokenize(cleaned)
        
        # Step 3: Remove stopwords
        filtered = self.remove_stopwords(tokens)
        
        # Step 4: Lemmatize
        lemmatized = self.lemmatize(filtered)
        
        return lemmatized
    
    def extract_keywords(self, text, top_n=20):
        """Extract most important words"""
        from collections import Counter
        
        tokens = self.preprocess(text)
        word_freq = Counter(tokens)
        
        # Get most common words (excluding very common ones)
        common_words = {'said', 'one', 'like', 'would', 'could'}
        keywords = [(word, freq) for word, freq in word_freq.most_common(top_n*2) 
                   if word not in common_words]
        
        return keywords[:top_n]

# Test the preprocessor
if __name__ == "__main__":
    preprocessor = TextPreprocessor()
    
    # Test with a small sample
    test_text = "This is a test sentence! It contains multiple words, and some punctuation."
    
    print("Original text:", test_text)
    print("\nPreprocessed:", preprocessor.preprocess(test_text))
    print("\nKeywords:", preprocessor.extract_keywords(test_text))