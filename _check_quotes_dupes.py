import json

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f'Всего цитат: {len(data)}')
print('='*80)

# Случай 1: автор внутри текста цитаты + дублируется в поле author
print('\n--- ДУБЛЬ АВТОРА (текст содержит имя автора, и оно же в поле author) ---')
for i, q in enumerate(data):
    t = q['text']
    a = q['author']
    if a and a in t:
        print(f'  [{i}] author="{a}" | текст: {t[:150]}')

# Случай 2: "Евангелие от ..." в тексте и "Библия" в author
print('\n--- ЕВАНГЕЛИЕ В ТЕКСТЕ, БИБЛИЯ В АВТОРЕ (дубль источника) ---')
for i, q in enumerate(data):
    t = q['text']
    a = q['author']
    if 'Евангелие' in t and 'Библия' in a:
        print(f'  [{i}] text={t[:120]}')
        print(f'        author={a}')
    elif 'Библия' in t and 'Евангелие' in a:
        print(f'  [{i}] text={t[:120]}')
        print(f'        author={a}')

# Случай 3: длинные author поля, похожие на часть текста
print('\n--- ДЛИННЫЕ AUTHOR (вероятно, часть текста попала в author) ---')
for i, q in enumerate(data):
    a = q['author']
    if len(a) > 50:
        print(f'  [{i}] author({len(a)} chars): {a[:100]}')
        print(f'        text: {q["text"][:100]}')

# Случай 4: автор содержит "—" или "(" — признак того, что часть текста или ссылка
print('\n--- AUTHOR СО СТРАННЫМИ СИМВОЛАМИ ---')
for i, q in enumerate(data):
    a = q['author']
    if '—' in a or '(' in a or '[' in a:
        print(f'  [{i}] author="{a}"')
        print(f'        text={q["text"][:120]}')

# Случай 5: библейские ссылки в тексте (глава:стих)
print('\n--- БИБЛЕЙСКИЕ ССЫЛКИ В ТЕКСТЕ (цифры): ---')
import re
for i, q in enumerate(data):
    t = q['text']
    a = q['author']
    # Ищем "глава:стих" — числа с двоеточием
    if re.search(r'\d+:\d+', t) and ('Библия' in a or 'Евангелие' in a or 'Писание' in a or 'Ветхий' in a or 'Новый' in a):
        print(f'  [{i}] text={t[:150]}')
        print(f'        author={a}')