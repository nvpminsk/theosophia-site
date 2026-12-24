import json

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Проверка 1: остались ли разрывы строк в author?
newline_count = 0
for i, q in enumerate(data):
    if '\n' in q['author'] or '\r' in q['author']:
        newline_count += 1
        if i < 5:  # покажем только первые
            print(f'  [!] [{i}] {repr(q["author"][:60])}')

print(f'\nОсталось разрывов строк в author: {newline_count}')

# Проверка 2: остались ли "Евангелие" в тексте + "Библия" в author?
for i, q in enumerate(data):
    if 'Евангелие' in q['text'] and q['author'] == 'Библия':
        print(f'  [!] [{i}] Евангелие в тексте, Библия в author: {q["text"][:80]}')

# Проверка 3: посмотрим цитату 236 (Евангелие) и 240
for idx in [236, 240, 253, 1202]:
    q = data[idx]
    print(f'\n[{idx}] text: {q["text"][:120]}')
    print(f'     author: {q["author"]}')

print(f'\nВсего: {len(data)} цитат')