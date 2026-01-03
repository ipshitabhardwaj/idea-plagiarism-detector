from story_database import StoryDatabase

print("?? Testing vampire story matching...")
db = StoryDatabase()
db.load_all_stories()

vampire_story = "A vampire awakens after centuries of sleep. He is thirsty for blood."
print(f"Query: '{vampire_story}'")
print("-"*50)

# Test with different thresholds
for threshold in [0.10, 0.08, 0.05]:
    print(f"\nThreshold: {threshold}")
    results = db.find_similar_stories(vampire_story, top_n=5, threshold=threshold)
    
    if results:
        for r in results:
            print(f"- {r['name']}: {r['similarity_score']:.1%} (genre penalty: {r.get('genre_penalty', 1.0)})")
    else:
        print("No matches found")