with open('docs/06_EXECUTION_PLAN.md', encoding='utf-8') as f:
    counts = {
        '[x]': 0,
        '[-]': 0,
        '[ ]': 0,
        '[!]': 0,
        '[~]': 0
    }
    for line in f:
        newline = line.rstrip()
        if newline.startswith('- ['):
            marker = newline[2:5]
            counts[marker] += 1

for marker, count in counts.items():
    print(f'{marker}: {count}')
