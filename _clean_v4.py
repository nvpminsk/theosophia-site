"""
Чистка цитат — версия 4.
Файлы в CP1251, строки разделены \r (не \n!).
Разбиваем на блоки по двойным \r\r (пустые строки).

Запуск: python D:\Projects\theosophia-site\_clean_v4.py
"""

import json, re, os

SRC = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты\01. txt формат'
JSON_PATH = r'D:\Projects\theosophia-site\static\data\quotes.json'

# Загружаем existing
with open(JSON_PATH, 'r', encoding='utf-8') as f:
    existing = json.load(f)

def norm(t):
    t = t.strip().rstrip('.')
    t = re.sub(r'\s+', ' ', t).lower()
    return t

existing_texts = {norm(q['text']) for q in existing}
print(f'В quotes.json: {len(existing)} цитат')

# Читаем файл с разделителем \r
def read_blocks_r(path):
    with open(path, 'rb') as f:
        raw = f.read()
    # Декодируем cp1251
    text = raw.decode('cp1251')
    # Разбиваем по \r (строка за строкой)
    lines = text.split('\r')
    lines = [l.strip() for l in lines]
    
    # Собираем блоки: пустая строка = разделитель блоков
    blocks = []
    cur = []
    for l in lines:
        if not l:
            if cur:
                blocks.append(cur)
                cur = []
        else:
            cur.append(l)
    if cur:
        blocks.append(cur)
    return blocks

# Проверяем, похожа ли строка на автора
def is_author(s, prev_len=0):
    s = s.strip()
    if not s:
        return False
    if len(s) > 130:
        return False
    if '«' in s:
        return False
    if re.match(r'^\d{4}\.\d{2}', s):
        return False
    if s in ('Сборник выписанных цитат', 'Новые цитаты', 'Несколько пояснений'):
        return False
    return True

# === Обработка ===
files = [
    'Цитаты. Морально-этические (для сайта).txt',
    'Цитаты. Морально-этические.txt',
    'Цитаты отобранные (для экзамена по философии).txt',
    'Цитаты. Научные.txt',
    'Цитаты. Морально-этические_нэтбук.txt',
]

all_new = []
seen_texts = set(existing_texts)
full_stats = {}

for fname in files:
    path = os.path.join(SRC, fname)
    blocks = read_blocks_r(path)
    
    quotes = []
    dup = 0
    
    for block in blocks:
        if not block:
            continue
        # Убираем строки-маркеры
        filtered = []
        for l in block:
            if re.match(r'^\[\d+\]', l):
                continue
            if re.match(r'^\d+\.\s*$', l):
                continue
            if l in ('Сборник выписанных цитат', 'Новые цитаты', 'Несколько пояснений'):
                continue
            filtered.append(l)
        
        if not filtered:
            continue
        
        if len(filtered) == 1:
            text = filtered[0]
            author = ''
        elif len(filtered) >= 2:
            # Последняя строка — автор?
            candidate = filtered[-1]
            if is_author(candidate, len(' '.join(filtered[:-1]))):
                author = candidate
                text = ' '.join(filtered[:-1])
            else:
                text = ' '.join(filtered)
                author = ''
        
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Убираем дублирование автора в тексте
        if author and author in text:
            # Если текст заканчивается на автора
            if text.endswith(' ' + author) or text.endswith(' ' + author + '.'):
                text = text[:-(len(author)+1)].strip().rstrip('.') + '.'
            elif text.endswith(author):
                text = text[:-len(author)].strip().rstrip('.') + '.'
        
        key = norm(text)
        if key in seen_texts:
            dup += 1
            continue
        
        seen_texts.add(key)
        quotes.append({
            'text': text,
            'author': author.strip(),
            'length': len(text),
            'source': fname
        })
    
    all_new.extend(quotes)
    full_stats[fname] = {'blocks': len(blocks), 'quotes': len(quotes), 'dup': dup}
    print(f'{fname}: блоков {len(blocks)}, цитат {len(quotes)}, дублей {dup}')

print(f'\nВсего новых: {len(all_new)}')

# Распределение
short = [q for q in all_new if q['length'] < 300]
medium = [q for q in all_new if 300 <= q['length'] < 800]
long = [q for q in all_new if q['length'] >= 800]

print(f'Коротких (<300): {len(short)}')
print(f'Средних (300-800): {len(medium)}')
print(f'Длинных (>800): {len(long)}')

# Сохраняем
for suffix, data in [('короткие', short), ('средние', medium), ('длинные', long)]:
    outpath = os.path.join(SRC, f'ГОТОВО_{suffix}.txt')
    with open(outpath, 'w', encoding='utf-8') as f:
        for i, q in enumerate(data, 1):
            f.write(f'{i}.\n{q["text"]}\n')
            f.write(f'— {q["author"]}\n' if q['author'] else '\n')
            f.write('\n')
    print(f'Сохранено: {outpath} ({len(data)})')

# Покажем примеры
if short:
    print(f'\n=== ПЕРВЫЕ 15 КОРОТКИХ ===')
    for q in short[:15]:
        a = f' — {q["author"]}' if q['author'] else ''
        print(f'  {q["text"][:100]}...{a}')
    print()

if long:
    print(f'\n=== ВСЕ ДЛИННЫЕ ===')
    for q in long:
        a = f' — {q["author"]}' if q['author'] else ''
        print(f'  [{q["length"]}] {q["text"][:80]}...{a}')