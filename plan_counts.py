with open('docs/06_EXECUTION_PLAN.md', encoding='utf-8') as f:
    counts = {
        '[x]': 0,
        '[-]': 0,
        '[ ]': 0,
        '[!]': 0,
        '[~]': 0
    }
    for line in f:
        stripped = line.strip()
        if stripped.startswith('- ['):
            marker = stripped[2:5]
            if marker in counts:
                counts[marker] += 1
            else:
                print(f'WARNING: unknown marker {marker} in line: {stripped}')

for marker, count in counts.items():
    print(f'{marker}: {count}')
