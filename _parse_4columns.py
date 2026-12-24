"""
ФИНАЛ: парсинг всех DOCX с 4-колоночной таблицей.
Структура: [Автор] [Дата] [Источник] [Текст цитаты]

Запуск: python D:\Projects\theosophia-site\_parse_4columns.py
"""

import os, json, re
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
print('В quotes.json: ' + str(len(existing)) + ' цитат')

def extract_4column_quotes(docx_path):
    """Извлекает цитаты из 4-колоночной таблицы: [автор] [дата] [источник] [текст]"""
    d = Document(docx_path)
    quotes = []
    
    for table in d.tables:
        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells]
            
            if len(cells) >= 4:
                author = cells[0].strip()
                date = cells[1].strip()
                source = cells[2].strip()
                text = cells[3].strip()
            elif len(cells) == 3:
                author = cells[0].strip()
                date = ''
                source = cells[1].strip()
                text = cells[2].strip()
            else:
                continue
            
            if not text or len(text) < 10:
                continue
            
            # Чистим текст: убираем лишние пробелы
            text = re.sub(r'\s+', ' ', text).strip()
            # Убираем дату из начала текста, если она там
            text = re.sub(r'^\d{4}\.\d{2}\s+\S+\s+', '', text)
            text = re.sub(r'^\d{4}\.\d{2}\s+', '', text)
            
            # Если автор пустой, пробуем взять из source
            if not author and source:
                if not re.match(r'^\d{4}', source) and len(source) < 80:
                    author = source
            
            quotes.append((text, author))
    
    return quotes

# Файлы
files = [
    ('Цитаты. Морально-этические (для сайта).docx', 'сайт'),
    ('Цитаты. Морально-этические.docx', 'полный'),
    ('Цитаты отобранные (для экзамена по философии).docx', 'экзамен'),
    ('Цитаты. Научные.docx', 'научные'),
    ('Цитаты. Морально-этические_нэтбук.docx', 'нэтбук'),
]

all_new = []
seen = set(existing_texts)

for fname, label in files:
    path = os.path.join(SRC, fname)
    if not os.path.exists(path):
        print('НЕТ ФАЙЛА: ' + fname)
        continue
    
    quotes = extract_4column_quotes(path)
    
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
    print(fname + ': ' + str(len(quotes)) + ' цитат, новых ' + str(len(file_new)) + ', дублей ' + str(file_dup))

print('\nВСЕГО НОВЫХ: ' + str(len(all_new)))

short = [q for q in all_new if q['len'] < 300]
medium = [q for q in all_new if 300 <= q['len'] < 800]
long = [q for q in all_new if q['len'] >= 800]

print('Коротких (<300): ' + str(len(short)))
print('Средних (300-800): ' + str(len(medium)))
print('Длинных (>800): ' + str(len(long)))

# Сохраняем
for suffix, data in [('короткие', short), ('средние', medium), ('длинные', long)]:
    path = os.path.join(OUT, 'ФИНАЛ_' + suffix + '.txt')
    with open(path, 'w', encoding='utf-8') as f:
        for i, q in enumerate(data, 1):
            f.write(q['text'] + '\n')
            if q['author']:
                f.write('\u2014 ' + q['author'] + '\n')
            else:
                f.write('\n')
            f.write('\n')
    print('Сохранено: ' + path + ' (' + str(len(data)) + ')')

if short:
    print('\n=== ПЕРВЫЕ 15 КОРОТКИХ ===')
    for q in short[:15]:
        a = ' \u2014 ' + q['author'] if q['author'] else ''
        print('  ' + q['text'][:100] + a)

if medium:
    print('\n=== ПЕРВЫЕ 5 СРЕДНИХ ===')
    for q in medium[:5]:
        a = ' \u2014 ' + q['author'] if q['author'] else ''
        print('  [' + str(q['len']) + '] ' + q['text'][:100] + a)