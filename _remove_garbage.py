import json, re

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Собираем все уникальные тексты (нормализованные)
def norm(t):
    t = t.strip().rstrip('.!?')
    t = re.sub(r'\s+', ' ', t).lower()
    return t

seen = {}
to_remove = set()

# Проходим по всем цитатам. Если находим дубль — помечаем грязный на удаление.
# Грязный = author = 'Из сохранённого' и есть чистая версия с нормальным автором.
for i, q in enumerate(data):
    key = norm(q['text'])
    author = q['author'].strip()
    
    if author and author != 'Из сохранённого':
        # Чистая цитата — запоминаем
        seen[key] = i
    elif author == 'Из сохранённого' and key in seen:
        # Грязная — есть чистая, удаляем
        to_remove.add(i)
    elif author == 'Из сохранённого':
        # Грязная — пока нет чистой, запоминаем
        seen[key] = i

# Дополнительно: проверим, нет ли дублей с пустым author или прочерком
for i, q in enumerate(data):
    key = norm(q['text'])
    author = q['author'].strip()
    
    if not author or author in ('--', '-', '---'):
        for j, other in enumerate(data):
            if i == j: continue
            other_key = norm(other['text'])
            other_author = other['author'].strip()
            if other_key == key and other_author and other_author not in ('', '--', '-', 'Из сохранённого'):
                if i not in to_remove:
                    to_remove.add(i)
                    break

print('Nuzhno udalit: ' + str(len(to_remove)))

# Проверяем, что не удаляем чистые цитаты
# Выводим список для проверки
for idx in sorted(to_remove)[:20]:
    q = data[idx]
    a = q['author']
    print(f'  [{idx}] {q["text"][:60]}... author="{a}"')
if len(to_remove) > 20:
    print(f'  ... i eshe {len(to_remove) - 20}')

# Удаляем
new_data = [q for i, q in enumerate(data) if i not in to_remove]

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(new_data, f, ensure_ascii=False, indent=2)

print(f'Bylo: {len(data)}, stalo: {len(new_data)}, udaleno: {len(data) - len(new_data)}')