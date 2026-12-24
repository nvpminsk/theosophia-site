import json

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print('=== 1. Евангелие в тексте + Библия в author ===')
print()
for i, q in enumerate(data):
    t = q['text']
    a = q['author']
    if 'Евангелие' in t and 'Библия' in a:
        print(f'[{i}]')
        print(f'  ТЕКСТ: {t}')
        print(f'  АВТОР: {a}')
        print()

print('=== 2. Автор в тексте + автор в author (первые 15) ===')
print()
count = 0
for i, q in enumerate(data):
    t = q['text']
    a = q['author']
    if a and a in t and count < 15:
        print(f'[{i}]')
        print(f'  ТЕКСТ: {t[:200]}')
        print(f'  АВТОР: {a}')
        print()
        count += 1

print('=== 3. Author с разрывами строк ===')
print()
for i, q in enumerate(data):
    a = q['author']
    if '\n' in a or '\r' in a:
        print(f'[{i}] author={repr(a)}')
        print(f'     text={q["text"][:100]}')
        print()