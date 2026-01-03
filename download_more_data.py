# -*- coding: utf-8 -*-
import requests
import os
import json

def download_wikipedia_plots():
    """Download Wikipedia plot summaries"""
    print("?? Downloading Wikipedia plot summaries...")
    
    # This would download actual Wikipedia data
    # For now, create sample dataset
    samples = [
        {
            "title": "Romeo and Juliet",
            "plot": "Two young star-crossed lovers whose deaths ultimately reconcile their feuding families.",
            "genre": "Tragedy",
            "characters": ["Romeo", "Juliet", "Mercutio", "Tybalt"],
            "year": 1597
        },
        {
            "title": "Harry Potter and the Philosopher's Stone",
            "plot": "A young wizard discovers his magical heritage and attends Hogwarts School of Witchcraft and Wizardry.",
            "genre": "Fantasy",
            "characters": ["Harry Potter", "Hermione Granger", "Ron Weasley", "Dumbledore"],
            "year": 1997
        },
        # Add 100+ more...
    ]
    
    with open('data/training_data.json', 'w') as f:
        json.dump(samples, f, indent=2)
    
    print(f"? Created training dataset with {len(samples)} examples")
    return samples

def create_similarity_pairs():
    """Create labeled similar/dissimilar pairs for training"""
    print("?? Creating training pairs...")
    
    pairs = []
    labels = []
    
    # Similar pairs (adaptations)
    similar_examples = [
        ("Romeo and Juliet plot", "West Side Story plot", 1),
        ("Cinderella story", "Pretty Woman plot", 1),
        ("Hamlet summary", "The Lion King plot", 1),
    ]
    
    # Dissimilar pairs
    dissimilar_examples = [
        ("Harry Potter plot", "War and Peace plot", 0),
        ("Detective story", "Romance novel", 0),
        ("Science fiction", "Historical drama", 0),
    ]
    
    for text1, text2, label in similar_examples + dissimilar_examples:
        pairs.append((text1, text2))
        labels.append(label)
    
    print(f"? Created {len(pairs)} training pairs")
    return pairs, labels

if __name__ == "__main__":
    os.makedirs('data', exist_ok=True)
    download_wikipedia_plots()
    create_similarity_pairs()