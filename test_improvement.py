from story_database import StoryDatabase

print("?? Testing improved similarity function...")
print("="*50)

db = StoryDatabase()
if not db.load_all_stories():
    print("? Failed to load database")
    exit()

# Test 1: Harry Potter parody
hp_test = "A young wizard goes to magic school."
print("\n?? Test 1: Harry Potter parody")
print(f"Query: '{hp_test}'")
print("-"*30)

results = db.find_similar_stories(hp_test, top_n=5, threshold=0.1)

if not results:
    print("No matches found!")
else:
    print(f"Found {len(results)} matches:")
    for i, r in enumerate(results, 1):
        print(f"{i}. {r['name']}: {r['similarity_score']:.1%}")

# Test 2: Detective story
detective_test = "A detective investigates a murder."
print("\n?? Test 2: Detective story")
print(f"Query: '{detective_test}'")
print("-"*30)

results2 = db.find_similar_stories(detective_test, top_n=3, threshold=0.1)

if not results2:
    print("No matches found!")
else:
    print(f"Found {len(results2)} matches:")
    for i, r in enumerate(results2, 1):
        print(f"{i}. {r['name']}: {r['similarity_score']:.1%}")

print("\n" + "="*50)
print("? Test complete!")