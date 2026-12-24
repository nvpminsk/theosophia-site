"""
ФИНАЛ: парсинг цитат из DOCX.
Читает таблицы в docx, строки цитат идут последовательно.
Автор — короткая строка после цитаты.
Сохраняет результат, сравнивает с quotes.json, распределяет по длине.

Запуск: python D:\Projects\theosophia-site\_final_docx.py
"""

import json, re, os
from docx import Document

SRC = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты'
JSON_PATH = r'D:\Projects\theosophia-site\static\data\quotes.json'
OUT = os.path.join(SRC, '01. txt формат')

with open(JSON_PATH, 'r', encoding='utf-8') as f:
    existing = json.load(f)

def norm(t):
    t = t.strip().rstrip('.')
    t = re.sub(r'\s+', ' ', t).lower()
    return t

existing_texts = {norm(q['text']) for q in existing}
print(f'В quotes.json: {len(existing)} цитат')

def is_marker(s):
    if not s: return True
    if re.match(r'^\d{4}\.\d{2}', s): return True
    if re.match(r'^\d+\.\s*$', s): return True
    if re.match(r'^\d+$', s) and len(s) <= 4: return True
    if s in ('Сборник выписанных цитат', 'Новые цитаты', 'Несколько пояснений', '.', '…', 'Новые цитаты'): return True
    months = 'Январь Февраль Март Апрель Май Июнь Июль Август Сентябрь Октябрь Ноябрь Декабрь Января Февраля Марта Апреля Мая Июня Июля Августа Сентября Октября Ноября Декабря'
    if s in months.split(): return True
    return False

def extract_lines(docx_path):
    d = Document(docx_path)
    lines = []
    for table in d.tables:
        for row in table.rows:
            for cell in row.cells:
                t = cell.text.strip()
                if not t: continue
                for l in t.split('\n'):
                    l = l.strip()
                    if l: lines.append(l)
    return lines

def is_author_line(s):
    if not s: return False
    if len(s) > 120: return False
    if '«' in s: return False
    if s.startswith('...'): return False
    if re.match(r'^[0-9\s\-—]+$', s): return False
    if is_marker(s): return False
    return True

files = [
    ('Цитаты. Морально-этические (для сайта).docx', 'сайт'),
    ('Цитаты. Морально-этические.docx', 'полный'),
    ('Цитаты отобранные (для экзамена по философии).docx', 'экзамен'),
    ('Цитаты. Научные.docx', 'научные'),
    ('Цитаты. Морально-этические_нэтбук.docx', 'нэтбук'),
]

all_new = []
seen = set(existing_texts)
total_pairs = 0

for fname, label in files:
    path = os.path.join(SRC, fname)
    lines = extract_lines(path)
    lines = [l for l in lines if not is_marker(l)]
    
    quotes = []
    i = 0
    while i < len(lines):
        line = lines[i]
        
        # skip if looks like author but prev has no text
        if is_author_line(line) and i > 0:
            prev = lines[i-1]
            if not is_author_line(prev):
                if quotes and not quotes[-1][1]:
                    quotes[-1] = (quotes[-1][0], line)
                    i += 1
                    continue
        
        if not is_author_line(line):
            text = line
            author = ''
            if i + 1 < len(lines):
                nxt = lines[i+1]
                if is_author_line(nxt):
                    author = nxt
                    i += 2
                else:
                    i += 1
            else:
                i += 1
            quotes.append((text, author))
        else:
            i += 1
    
    total_pairs += len(quotes)
    file_new = []
    file_dup = 0
    for text, author in quotes:
        key = norm(text)
        if key in seen:
            file_dup += 1
            continue
        seen.add(key)
        file_new.append({'text': text, 'author': author, 'len': len(text)})
    
    all_new.extend(file_new)
    print(f'{fname}: строк {len(lines)}, пар {len(quotes)}, новых {len(file_new)}, дублей {file_dup}')

print(f'\nВсего пар: {total_pairs}')
print(f'Новых всего: {len(all_new)}')

short = [q for q in all_new if q['len'] < 300]
medium = [q for q in all_new if 300 <= q['len'] < 800]
long = [q for q in all_new if q['len'] >= 800]

print(f'\nКоротких (<300): {len(short)}')
print(f'Средних (300-800): {len(medium)}')
print(f'Длинных (>800): {len(long)}')

for suffix, data in [('короткие', short), ('средние', medium), ('длинные', long)]:
    outpath = os.path.join(OUT, f'ГОТОВО_{suffix}.txt')
    with open(outpath, 'w', encoding='utf-8') as f:
        for i, q in enumerate(data, 1):
            f.write(q['text'] + '\n')
            if q['author']:
                f.write('— ' + q['author'] + '\n')
            else:
                f.write('\n')
            f.write('\n')
    print(f'Сохранено: {outpath} ({len(data)})')

if short:
    print('\n=== ПЕРВЫЕ 15 КОРОТКИХ ===')
    for q in short[:15]:
        a = ' — ' + q['author'] if q['author'] else ''
        print(f'  {q["text"][:120]}...{a}')

if medium:
    print('\n=== ПЕРВЫЕ 5 СРЕДНИХ ===')
    for q in medium[:5]:
        a = ' — ' + q['author'] if q['author'] else ''
        print(f'  [{q["len"]}] {q["text"][:100]}...{a}')

if long:
    print('\n=== ПЕРВЫЕ 5 ДЛИННЫХ ===')
    for q in long[:5]:
        a = ' — ' + q['author'] if q['author'] else ''
        print(f'  [{q["len"]}] {q["text"][:80]}...{a}')