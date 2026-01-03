import nltk

print("?? Downloading all required NLTK data...")

# Download all required NLTK packages
packages = [
    'punkt',
    'punkt_tab',
    'stopwords',
    'wordnet',
    'averaged_perceptron_tagger',
    'omw-eng'  # Open Multilingual WordNet
]

for package in packages:
    try:
        print(f"Downloading {package}...")
        nltk.download(package, quiet=False)
        print(f"? Downloaded: {package}")
    except Exception as e:
        print(f"?? Error downloading {package}: {e}")

print("\n? All NLTK data downloaded successfully!")