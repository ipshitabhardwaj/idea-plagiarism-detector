# -*- coding: utf-8 -*-
import re

# Read the original file
with open('story_database.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Read the new function
with open('updated_find_function.txt', 'r', encoding='utf-8') as f:
    new_function = f.read()

# Find the exact function we want to replace
old_function_start = "    def find_similar_stories(self, query_text, top_n=10, threshold=0.2):"
old_function_end = "        return results[:top_n]"

# Find the position of the old function
start_pos = content.find(old_function_start)
if start_pos == -1:
    print("? Could not find the function to replace!")
    exit(1)

# Find where this function ends (look for next function or end of class)
# Search for next "def " or end of class
remaining_content = content[start_pos:]
next_def_pos = remaining_content.find("\n    def ", len(old_function_start))
next_class_pos = remaining_content.find("\nclass ")

if next_def_pos != -1:
    end_pos = start_pos + next_def_pos
elif next_class_pos != -1:
    end_pos = start_pos + next_class_pos
else:
    # If no next function or class, go to end of file
    end_pos = len(content)

# Extract and replace
old_function = content[start_pos:end_pos]
new_content = content[:start_pos] + new_function + content[end_pos:]

# Save backup
with open('story_database_backup.py', 'w', encoding='utf-8') as f:
    f.write(content)
print("? Backup saved as: story_database_backup.py")

# Write new content
with open('story_database.py', 'w', encoding='utf-8') as f:
    f.write(new_content)
print("? Function replaced successfully!")
print("\n?? Changes made:")
print("1. Lowered threshold from 0.2 to 0.15")
print("2. Added genre awareness")
print("3. Added genre penalty for mismatched genres")
print("4. Added genre-based score adjustment")