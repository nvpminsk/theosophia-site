import json, re

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print('Всего цитат:', len(data))

def norm(t):
    t = t.strip().rstrip('.!?...').lower()
    t = re.sub(r'\s+', ' ', t)
    return t

issues = []

# 1. Дубли по тексту
texts = {}
dups = []
for i, q in enumerate(data):
    key = norm(q['text'])
    if key in texts:
        dups.append((texts[key], i))
    else:
        texts[key] = i

if dups:
    print('\nДУБЛИ (' + str(len(dups)) + '):')
    for first, second in dups[:20]:
        print('  [' + str(first) + '] = [' + str(second) + ']: ' + data[first]['text'][:60])
    if len(dups) > 20:
        print('  ... и ещё ' + str(len(dups)-20))
else:
    print('Дублей нет')

# 2. Пустые тексты
for i, q in enumerate(data):
    if not q['text'].strip():
        issues.append((i, 'пустой текст'))

# 3. Слишком короткие
for i, q in enumerate(data):
    t = q['text'].strip()
    if len(t) < 15 and t not in ('...', '…'):
        issues.append((i, 'короткий текст: "' + t + '"'))

# 4. Автор с мусором
for i, q in enumerate(data):
    a = q.get('author', '')
    if a and (a.startswith('[') or a.startswith('-') or a.startswith('—')):
        issues.append((i, 'мусор в авторе: "' + a + '"'))

# 5. Автор = часть текста (дубль в конце)
for i, q in enumerate(data):
    t = q['text']
    a = q.get('author', '')
    if a and t.endswith(' ' + a):
        issues.append((i, 'автор в конце текста: "' + a + '" | "' + t[-60:] + '"'))

# 6. Автор = пусто, но мог быть
for i, q in enumerate(data):
    a = q.get('author', '')
    t = q['text']
    if not a and '—' in t:
        parts = t.split('—')
        last = parts[-1].strip()
        if len(last) < 50 and not last.startswith(' ') and len(last) > 2:
            issues.append((i, 'возможен автор, но пусто: ... "' + last + '"'))

if issues:
    print('\nНАЙДЕНО ПРОБЛЕМ: ' + str(len(issues)))
    for i, desc in issues[:30]:
        print('  [' + str(i) + '] ' + desc)
    if len(issues) > 30:
        print('  ... и ещё ' + str(len(issues)-30))
else:
    print('Проблем не найдено')

# Статистика
has_author = sum(1 for q in data if q.get('author'))
no_author = len(data) - has_author
print('\nС автором: ' + str(has_author))
print('Без автора: ' + str(no_author))
print('Средняя длина текста: ' + str(round(sum(len(q['text']) for q in data)/len(data))) + ' символов')