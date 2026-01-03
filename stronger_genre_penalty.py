with open('story_database.py', 'r') as f:
    content = f.read()

# Find the genre penalty section
old_section = '''                # Genre penalty for mismatches
                genre_penalty = 1.0
                if (query_main_genre != 'Unknown' and story_genre != 'Unknown' and 
                    query_main_genre != story_genre):
                    
                    # Big penalty for completely different genres
                    fantasy_keywords = ['wizard', 'magic', 'spell', 'dragon', 'castle']
                    mystery_keywords = ['detective', 'murder', 'crime', 'clue', 'investigate']
                    
                    query_lower = query_text.lower()
                    story_lower = story_data.get('text', '').lower()
                    
                    # Check if query is fantasy but story is mystery/horror
                    is_query_fantasy = any(word in query_lower for word in fantasy_keywords)
                    is_story_mystery = any(word in story_lower for word in mystery_keywords)
                    
                    if is_query_fantasy and is_story_mystery:
                        genre_penalty = 0.4  # 60% penalty
                    else:
                        genre_penalty = 0.7  # 30% penalty'''

new_section = '''                # Genre penalty for mismatches - STRONGER VERSION
                genre_penalty = 1.0
                
                # Define genre keywords
                fantasy_keywords = ['wizard', 'magic', 'spell', 'witch', 'dragon', 'castle', 'hogwarts', 'enchant']
                horror_keywords = ['vampire', 'blood', 'undead', 'ghost', 'monster', 'fear', 'dark', 'terror', 'horror', 'death']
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
                
                # MAJOR PENALTIES for genre mismatches
                # Fantasy query vs Horror story (like Harry Potter vs Dracula)
                if is_query_fantasy and is_story_horror:
                    genre_penalty = 0.2  # 80% penalty - should kill this match!
                
                # Fantasy query vs Mystery story
                elif is_query_fantasy and is_story_mystery:
                    genre_penalty = 0.3  # 70% penalty
                
                # Horror query vs Fantasy story
                elif is_query_horror and is_story_fantasy:
                    genre_penalty = 0.3
                
                # Romance query vs Horror story
                elif is_query_romance and is_story_horror:
                    genre_penalty = 0.3
                
                # Different genres but not completely opposite
                elif (is_query_fantasy or is_query_horror or is_query_mystery or is_query_romance) and \
                     (is_story_fantasy or is_story_horror or is_story_mystery or is_story_romance):
                    # Some genre detected but mismatch
                    genre_penalty = 0.6  # 40% penalty'''

if old_section in content:
    # Backup
    with open('story_database_backup_strong_genre.py', 'w') as f:
        f.write(content)
    
    # Replace
    new_content = content.replace(old_section, new_section)
    
    with open('story_database.py', 'w') as f:
        f.write(new_content)
    
    print("? Added STRONGER genre penalty!")
    print("? 80% penalty for Fantasy vs Horror (Harry Potter vs Dracula)")
    print("? Backup saved")
    
    # Also update threshold to be more strict
    if "threshold=0.15" in new_content:
        newest_content = new_content.replace("threshold=0.15", "threshold=0.12")
        with open('story_database.py', 'w') as f:
            f.write(newest_content)
        print("? Lowered threshold to 0.12 for stricter matching")
        
else:
    print("?? Could not find exact text. Checking current version...")
    if "fantasy_keywords = ['wizard'" in content:
        print("? Strong genre penalty might already be there")
    else:
        print("? Need manual update")
