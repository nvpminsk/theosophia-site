import json, re

data = json.load(open('D:/Projects/theosophia-site/static/data/quotes.json', encoding='utf-8'))

issues = []
clean = []

for i, q in enumerate(data):
    t = q.get('text', '').strip()
    a = q.get('author', '').strip()
    
    skip = False
    
    # 1. Weird characters (крокозябры)
    if re.search(r'[\x80-\xbf\u2013\u2014\u00a0\u00bb\u00ab\u2122\u00ae\u2018\u2019\u201c\u201d\u2020\u2021\u2026\u2030]', t):
        issues.append((i, a, t[:50], 'chars'))
        skip = True
    
    # 2. Author duplicated in text (author name appears in last 60 chars)
    if not skip and a and a.lower() not in ['автор неизвестен', 'народная мудрость', 'юмор', 'афоризмы', 'неизвестный']:
        lower_a = a.lower()[:20]
        lower_t = t.lower()
        # Check if author name appears at the very end
        last_80 = lower_t[-80:]
        if lower_a in last_80 and len(a) > 3:
            # Make sure it's not a natural occurrence (like 'по словам автора')
            # Check if it looks like duplication: "текст — автор"
            patterns = [
                f' — {a.lower()}',
                f' - {a.lower()}',
                f' {a.lower()}',
                f', {a.lower()}'
            ]
            for pat in patterns:
                if pat in last_80:
                    issues.append((i, a, t[-60:], 'dup_end'))
                    skip = True
                    break
    
    if not skip:
        clean.append(q)
    else:
        pass  # we already recorded issue

print(f'Всего: {len(data)}')
print(f'Проблемных: {len(issues)}')
print(f'Чистых: {len(clean)}')

if issues:
    print('\n=== ПРОБЛЕМНЫЕ ЦИТАТЫ ===')
    for typ in ['chars', 'dup_end']:
        items = [x for x in issues if x[3] == typ]
        print(f'\n-- {typ} ({len(items)}) --')
        for i, a, t, tt in items[:15]:
            print(f'  #{i}: [{a}] {t}')

# Save cleaned version
if issues:
    with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
        json.dump(clean, f, ensure_ascii=False, indent=2)
    print(f'\n✅ Очищенный файл сохранён: {len(clean)} цитат')
else:
    print('\n✅ Проблем не найдено')