from story_database import StoryDatabase
from genre_classifier import GenreClassifier

print("?? Debugging genre classification...")
print("="*60)

# Initialize
db = StoryDatabase()
db.load_all_stories()
classifier = GenreClassifier()

# Test vampire query
vampire_query = "A vampire awakens after centuries of sleep. He is thirsty for blood."
print(f"\n1. Vampire query: '{vampire_query}'")
vampire_genres = classifier.predict_genre(vampire_query)
print("   Genres:", [(g['genre'], f"{g['probability']:.0%}") for g in vampire_genres])

# Check Dracula's classification
print("\n2. Checking Dracula's content...")
dracula_text = db.stories['dracula']['text'][:1000]  # First 1000 chars
print("   Dracula sample:", dracula_text[:200], "...")
dracula_genres = classifier.predict_genre(dracula_text[:2000])
print("   Dracula genres:", [(g['genre'], f"{g['probability']:.0%}") for g in dracula_genres])

# Check what horror keywords are in Dracula
print("\n3. Horror keywords in Dracula:")
horror_keywords = ['vampire', 'blood', 'undead', 'ghost', 'monster', 'fear', 'dark', 'terror', 'horror', 'death']
dracula_lower = dracula_text.lower()
for keyword in horror_keywords:
    if keyword in dracula_lower:
        count = dracula_lower.count(keyword)
        print(f"   - '{keyword}': {count} times")

# Check penalty calculation
print("\n4. Testing penalty logic manually:")
query_lower = vampire_query.lower()
dracula_lower = db.stories['dracula']['text'].lower()

is_query_horror = any(kw in query_lower for kw in horror_keywords)
is_dracula_horror = any(kw in dracula_lower[:5000] for kw in horror_keywords)  # Check first 5000 chars

print(f"   Query is horror: {is_query_horror}")
print(f"   Dracula is horror: {is_dracula_horror}")

if is_query_horror and is_dracula_horror:
    print("   ? Both are horror - should have NO penalty!")
else:
    print("   ? Problem: Dracula not detected as horror")