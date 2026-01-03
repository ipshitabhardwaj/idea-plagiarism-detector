with open('story_database.py', 'r') as f:
    content = f.read()

# Find the problematic section
old_section = '''                # Compare texts
                if use_genre_aware:
                    comparison = similarity.compare_texts(query_text, story_data['text'])
                    base_score = comparison.get('combined', 0)
                else:
                    comparison = similarity.compare_texts(query_text, story_data['text'])
                    base_score = comparison.get('combined', 0)
                
                # Apply genre penalty
                adjusted_score = base_score * genre_penalty'''

new_section = '''                # Compare texts
                if use_genre_aware:
                    comparison = similarity.compare_texts(query_text, story_data['text'])
                    base_score = comparison.get('combined', 0)
                else:
                    comparison = similarity.compare_texts(query_text, story_data['text'])
                    base_score = comparison.get('combined', 0)
                
                # Additional feature-based similarity (IMPORTANT!)
                query_fp = self.extractor.extract_story_fingerprint(query_text)
                theme_similarity = self.compare_fingerprints(query_fp, story_data['fingerprint'])
                
                # Combined score (70% text similarity, 30% feature similarity)
                combined = (base_score * 0.7) + (theme_similarity * 0.3)
                
                # Apply genre penalty
                adjusted_score = combined * genre_penalty'''

if old_section in content:
    # Backup
    with open('story_database_backup_final.py', 'w') as f:
        f.write(content)
    
    # Replace
    new_content = content.replace(old_section, new_section)
    
    with open('story_database.py', 'w') as f:
        f.write(new_content)
    
    print("? FIXED: Added back theme similarity calculation!")
    print("? Now using: 70% text similarity + 30% theme similarity")
    print("? Backup saved as story_database_backup_final.py")
else:
    print("?? Could not find exact text. The file might already be fixed.")
    print("Let's check if theme similarity is already being used...")
    
    if "theme_similarity = self.compare_fingerprints" in content:
        print("? Theme similarity calculation is already present!")
    else:
        print("? Theme similarity is NOT in the file. Need manual fix.")