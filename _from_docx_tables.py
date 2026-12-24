"""
Парсинг цитат из DOCX — чтение из таблиц.
Каждая строка в таблице = одна цитата.
Извлекаем, чистим, сравниваем с quotes.json, распределяем по длине.

Запуск из любой папки:
    python D:\Projects\theosophia-site\_from_docx_tables.py
"""

import json, re, os
from docx import Document

SRC = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты'
JSON_PATH = r'D:\Projects\theosophia-site\static\data\quotes.json'
OUT = os.path.join(SRC, '01. txt формат')

# 1. Загружаем existing
with open(JSON_PATH, 'r', encoding='utf-8') as f:
    existing = json.load(f)

def norm(t):
    t = t.strip().rstrip('.')
    t = re.sub(r'\s+', ' ', t).lower()
    return t

existing_texts = {norm(q['text']) for q in existing}
print(f'В quotes.json: {len(existing)} цитат')

# 2. Извлекаем все ячейки из всех таблиц docx
def extract_cells(docx_path):
    d = Document(docx_path)
    cells = []
    for table in d.tables:
        for row in table.rows:
            for cell in row.cells:
                t = cell.text.strip()
                if t:
                    # Убираем многострочные ячейки — разбиваем по \n
                    lines = [l.strip() for l in t.split('\n') if l.strip()]
                    if lines:
                        cells.append('\n'.join(lines))
    return cells

def is_marker(s):
    if not s:
        return True
    if re.match(r'^\d{4}\.\d{2}', s):  # дата
        return True
    if re.match(r'^\d+\.\s*$', s):  # номер
        return True
    if re.match(r'^\d+$', s) and len(s) <= 4:  # просто цифры
        return True
    if s in ('Сборник выписанных цитат', 'Новые цитаты', 'Несколько пояснений', '.', '…',
             'Январь','Февраль','Март','Апрель','Май','Июнь',
             'Июль','Август','Сентябрь','Октябрь','Ноябрь','Декабрь',
             'Января','Февраля','Марта','Апреля','Мая','Июня',
             'Июля','Августа','Сентября','Октября','Ноября','Декабря',
             'Новые цитаты', 'Новые цитаты ', ' Новые цитаты'):
        return True
    if s.startswith('==='):
        return True
    return False

# 3. Парсим ячейки
# В docx каждая ячейка содержит одну цитату.
# Если в ячейке несколько строк — первая строка текст, последняя может быть автором.
def parse_cell(text):
    lines = text.split('\n')
    lines = [l.strip() for l in lines if l.strip()]
    lines = [l for l in lines if not is_marker(l)]
    
    if not lines:
        return None
    
    if len(lines) == 1:
        # Одна строка — может быть "текст — автор" или просто текст
        line = lines[0]
        # Ищем тире с пробелами
        parts = line.split(' — ', 1)
        if len(parts) == 2:
            # Если вторая часть — короткая и похожа на имя
            candidate = parts[1].strip()
            if len(candidate) < 100 and '«' not in candidate and '—' not in candidate:
                return parts[0].strip(), candidate
        return line, ''
    else:
        # Несколько строк: первая — текст, последняя — может быть автором
        candidate = lines[-1]
        text_lines = lines[:-1]
        
        # Проверяем, похожа ли последняя строка на автора
        if (len(candidate) < 120 and '«' not in candidate and 
            not is_marker(candidate) and not candidate.startswith('...')):
            text = ' '.join(text_lines)
            return text, candidate
        else:
            # Всё вместе — текст
            return ' '.join(lines), ''

# 4. Обработка
files = [
    ('Цитаты. Морально-этические (для сайта).docx', 'сайт'),
    ('Цитаты. Морально-этические.docx', 'полный'),
    ('Цитаты отобранные (для экзамена по философии).docx', 'экзамен'),
    ('Цитаты. Научные.docx', 'научные'),
    ('Цитаты. Морально-этические_нэтбук.docx', 'нэтбук'),
]

all_new = []
seen = set(existing_texts)
total_cells = 0
total_parsed = 0
total_dup = 0

for fname, label in files:
    path = os.path.join(SRC, fname)
    cells = extract_cells(path)
    total_cells += len(cells)
    
    file_new = []
    file_dup = 0
    
    for cell_text in cells:
        # Каждая ячейка может содержать несколько цитат (разделённых \n)
        # Разбиваем на блоки по пустым строкам
        blocks = re.split(r'\n\s*\n', cell_text)
        
        for block in blocks:
            block = block.strip()
            if not block:
                continue
            
            result = parse_cell(block)
            if result is None:
                continue
            
            text, author = result
            text = re.sub(r'\s+', ' ', text).strip()
            author = author.strip()
            
            # Убираем мусор-даты в начале текста
            text = re.sub(r'^\d{4}\.\d{2}\s+', '', text)
            text = re.sub(r'^\d{4}\.\d{2}\s+\S+\s+', '', text)
            
            if not text:
                continue
            
            key = norm(text)
            if key in seen:
                file_dup += 1
                continue
            
            seen.add(key)
            l = len(text)
            file_new.append({'text': text, 'author': author, 'len': l, 'src': label})
    
    all_new.extend(file_new)
    total_dup += file_dup
    total_parsed += len(file_new) + file_dup
    print(f'{fname}: ячеек {len(cells)}, извлечено {len(file_new)+file_dup}, новых {len(file_new)}, дублей {file_dup}')

print(f'\nВсего ячеек: {total_cells}')
print(f'Всего извлечено пар: {total_parsed}')
print(f'Дублей (есть в JSON): {total_dup}')
print(f'НОВЫХ: {len(all_new)}')

# 5. Распределение
short = [q for q in all_new if q['len'] < 300]
medium = [q for q in all_new if 300 <= q['len'] < 800]
long = [q for q in all_new if q['len'] >= 800]

print(f'\nКоротких (<300): {len(short)}')
print(f'Средних (300-800): {len(medium)}')
print(f'Длинных (>800): {len(long)}')

# 6. Сохраняем
for suffix, data in [('короткие', short), ('средние', medium), ('длинные', long)]:
    outpath = os.path.join(OUT, f'ГОТОВО_{suffix}.txt')
    with open(outpath, 'w', encoding='utf-8') as f:
        for i, q in enumerate(data, 1):
            f.write(f'{q["text"]}\n')
            f.write(f'— {q["author"]}\n' if q['author'] else '\n')
            f.write('\n')
    print(f'Сохранено: {outpath} ({len(data)} цитат)')

# 7. Примеры
if short:
    print(f'\n=== ПЕРВЫЕ 15 КОРОТКИХ ===')
    for q in short[:15]:
        a = f' — {q["author"]}' if q['author'] else ''
        print(f'  {q["text"][:120]}...{a}')
    print()

if medium:
    print(f'\n=== ПЕРВЫЕ 5 СРЕДНИХ ===')
    for q in medium[:5]:
        a = f' — {q["author"]}' if q['author'] else ''
        print(f'  [{q["len"]}] {q["text"][:100]}...{a}')

if long:
    print(f'\n=== ПЕРВЫЕ 5 ДЛИННЫХ ===')
    for q in long[:5]:
        a = f' — {q["author"]}' if q['author'] else ''
        print(f'  [{q["len"]}] {q["text"][:80]}...{a}')