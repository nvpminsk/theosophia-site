import json

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print('Цитаты с разрывами строк в author:')
print()
for i, q in enumerate(data):
    a = q['author']
    if '\n' in a or '\r' in a:
        print(f'[{i}] author={repr(a)}')
        print(f'     text={q["text"][:120]}')
        print()

print('---')
print('Евангельские ссылки + Библия:')
for i, q in enumerate(data):
    if 'Евангелие' in q['text'] and q['author'] == 'Библия':
        print(f'[{i}] {q["text"][:120]}')
        print()

print('---')
print('Автор дублируется в конце текста:')
for i, q in enumerate(data):
    t = q['text']
    a = q['author'].strip()
    if a and len(a) > 3:
        # Ищем "Автор." или "Автор: текст" в конце
        import re
        a_clean = a.rstrip('.')
        # Только если текст заканчивается на "Имя. Пояснение" ИЛИ "Имя"
        if t.rstrip().endswith(' ' + a_clean) or t.rstrip().endswith(' ' + a_clean + '.'):
            print(f'[{i}] text={t[-100:]}')
            print(f'     author="{a}"')
            print()