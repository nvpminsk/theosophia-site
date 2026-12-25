import json, re

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

fixes = 0

for i, q in enumerate(data):
    t = q['text']
    a = q['author'].strip()
    changed = False

    # --- [238] Сирах XV:17 в тексте ---
    m = re.search(r'([.…])\s*(Сирах\s+[XVICL\d]+\s*:\s*\d+)', t)
    if m and ('Библи' in a or not a):
        ref = m.group(2)
        t = t[:m.start()] + m.group(1)
        if not a:
            a = 'Библия'
        a = f'Библия. {ref}'.rstrip('.')
        changed = True

    # --- [240] Евангелие от Матфея, XI:12 в тексте (если уже есть в author) ---
    m = re.search(r'([.…])\s*(Евангелие\s+от\s+\S+\s*,\s*\d+:\s*\d+)', t)
    if m and ('Библи' in a or not a):
        ref = m.group(2)
        t = t[:m.start()] + m.group(1)
        if not a:
            a = 'Библия'
        # Проверяем, не дублируется ли в author
        if ref.lower() not in a.lower():
            a = f'{a}. {ref}'.strip('. ')
        changed = True

    # --- [1263] пустой автор + Евангелие ---
    m = re.search(r'\.\s*(Евангелие\s+от\s+\S+\s*,\s*[\d:–-]+)', t)
    if m and not a:
        ref = m.group(1)
        t = t[:m.start() + 1]
        a = f'Библия. {ref}'
        changed = True

    if changed:
        q['text'] = t.strip()
        q['author'] = a
        fixes += 1
        print(f'  [{i}] Исправлено: {a}')

print(f'\nВсего исправлено: {fixes}')

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print('Сохранено.')