# Create some test cases with known similarities
test_cases = [
    {
        'name': 'Star-crossed Lovers',
        'text1': """Two young people from feuding families meet at a party and fall instantly in love. 
        They secretly marry, but their love is doomed by the family feud. 
        One fakes death to escape, but the other doesn't know and kills themselves in grief.
        When the first discovers this, they also take their own life.""",
        'text2': """A boy and girl from rival street gangs meet at a dance and fall in love.
        Their love is forbidden by the gang warfare. They plan to run away together.
        The boy accidentally kills the girl's brother in a fight. In the final confrontation,
        the boy is killed, and the girl is left grieving."""
    },
    {
        'name': 'Revenge Quest',
        'text1': """A man's family is murdered. He spends years training to get revenge.
        He tracks down each killer one by one. In the end, he faces the main villain
        and gets his revenge, but finds no satisfaction in it.""",
        'text2': """After his father is killed, a young prince seeks vengeance.
        He pretends to be mad while plotting revenge. He stages a play to expose the killer.
        In a final confrontation, many characters die, including the prince himself."""
    }
]

# Save test cases
for i, case in enumerate(test_cases, 1):
    with open(f'data/test_case_{i}_a.txt', 'w') as f:
        f.write(case['text1'])
    with open(f'data/test_case_{i}_b.txt', 'w') as f:
        f.write(case['text2'])

print("? Created test cases in data/ folder")