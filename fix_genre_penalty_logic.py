with open('story_database.py', 'r') as f:
    content = f.read()

# Find the genre penalty section (look for "Genre penalty for mismatches - STRONGER VERSION")
import re

# Pattern to find the entire genre penalty section
pattern = r'# Genre penalty for mismatches - STRONGER VERSION.*?(?=\n                # Compare texts)'

new_section = '''                # Genre penalty for mismatches - FIXED VERSION
                genre_penalty = 1.0
                
                # Define genre keywords
                fantasy_keywords = ['wizard', 'magic', 'spell', 'witch', 'dragon', 'castle', 'hogwarts', 'enchant']
                horror_keywords = ['vampire', 'blood', 'undead', 'ghost', 'monster', 'fear', 'dark', 'terror', 'horror', 'death', 'night', 'grave']
                mystery_keywords = ['detective', 'murder', 'crime', 'clue', 'investigate', 'evidence', 'case', 'solve', 'mystery']
                romance_keywords = ['love', 'romance', 'heart', 'kiss', 'marry', 'passion', 'relationship', 'affection']
                
                query_lower = query_text.lower()
                story_lower = story_data.get('text', '').lower()
                
                # Check what genres are present
                is_query_fantasy = any(word in query_lower for word in fantasy_keywords)
                is_query_horror = any(word in query_lower for word in horror_keywords)
                is_query_mystery = any(word in query_lower for word in mystery_keywords)
                is_query_romance = any(word in query_lower for word in romance_keywords)
                
                is_story_fantasy = any(word in story_lower for word in fantasy_keywords)
                is_story_horror = any(word in story_lower for word in horror_keywords)
                is_story_mystery = any(word in story_lower for word in mystery_keywords)
                is_story_romance = any(word in story_lower for word in romance_keywords)
                
                # NO PENALTY for same genre matches!
                if (is_query_fantasy and is_story_fantasy) or \\
                   (is_query_horror and is_story_horror) or \\
                   (is_query_mystery and is_story_mystery) or \\
                   (is_query_romance and is_story_romance):
                    genre_penalty = 1.0  # NO penalty for same genre!
                
                # MAJOR PENALTIES only for OPPOSITE genres
                # Fantasy vs Horror (like Harry Potter vs Dracula)
                elif is_query_fantasy and is_story_horror:
                    genre_penalty = 0.2  # 80% penalty
                
                # Fantasy vs Mystery
                elif is_query_fantasy and is_story_mystery:
                    genre_penalty = 0.3  # 70% penalty
                
                # Horror vs Fantasy
                elif is_query_horror and is_story_fantasy:
                    genre_penalty = 0.3
                
                # Romance vs Horror
                elif is_query_romance and is_story_horror:
                    genre_penalty = 0.3
                
                # Different genres but not completely opposite
                elif (is_query_fantasy or is_query_horror or is_query_mystery or is_query_romance) and \\
                     (is_story_fantasy or is_story_horror or is_story_mystery or is_story_romance):
                    # Some genre detected but mismatch (not opposite)
                    genre_penalty = 0.7  # 30% penalty (reduced from 0.6)'''

# Try to replace
new_content = re.sub(pattern, new_section, content, flags=re.DOTALL)

if new_content != content:
    # Backup
    with open('story_database_backup_fixed_genre.py', 'w') as f:
        f.write(content)
    
    with open('story_database.py', 'w') as f:
        f.write(new_content)
    
    print("? Fixed genre penalty logic!")
    print("? Same-genre matches now get NO penalty")
    print("? Horror-Horror (vampire-Dracula) should match better")
else:
    print("?? Could not replace using pattern. Let's try different approach...")
    
    # Simple string replacement as fallback
    if "genre_penalty = 0.6  # 40% penalty" in content:
        new_content = content.replace("genre_penalty = 0.6  # 40% penalty", "genre_penalty = 0.7  # 30% penalty")
        with open('story_database.py', 'w') as f:
            f.write(new_content)
        print("? At least reduced penalty from 40% to 30%")
    else:
        print("? Manual editing required")