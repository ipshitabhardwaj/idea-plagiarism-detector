import requests
import os

# Public domain stories from Project Gutenberg
samples = {
    'romeo_juliet': 'https://www.gutenberg.org/cache/epub/1513/pg1513.txt',
    'frankenstein': 'https://www.gutenberg.org/cache/epub/84/pg84.txt',
    'dracula': 'https://www.gutenberg.org/cache/epub/345/pg345.txt',
    'pride_prejudice': 'https://www.gutenberg.org/cache/epub/1342/pg1342.txt',
    'sherlock_holmes': 'https://www.gutenberg.org/cache/epub/1661/pg1661.txt',
    'alice_wonderland': 'https://www.gutenberg.org/cache/epub/11/pg11.txt',
    'great_gatsby': 'https://www.gutenberg.org/cache/epub/64317/pg64317.txt',
    'moby_dick': 'https://www.gutenberg.org/cache/epub/2701/pg2701.txt'
}

print("?? Downloading sample stories...")

for name, url in samples.items():
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            # Save the raw text
            filepath = f"data/raw/{name}.txt"
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(response.text)
            print(f"? Downloaded: {name}")
        else:
            print(f"? Failed to download {name}: {response.status_code}")
    except Exception as e:
        print(f"?? Error downloading {name}: {str(e)}")
        # Create placeholder file if download fails
        with open(f"data/raw/{name}.txt", 'w') as f:
            f.write(f"This is a placeholder for {name.replace('_', ' ').title()}.\n")
            f.write("In a real implementation, this would be the full text.\n")

print("\n?? Sample data ready in data/raw/ folder!")