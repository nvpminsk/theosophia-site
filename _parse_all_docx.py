"""
ФИНАЛЬНЫЙ скрипт: парсинг ВСЕХ docx-файлов напрямую.
Структура: таблица с 1 колонкой, каждая ячейка = цитата.
Разделитель между цитатами в файле: строка с одной точкой ".".
Последняя строка перед разделителем — автор (если не дата/мусор).

Сравнивает с quotes.json, сохраняет готовые файлы в папку txt.

Запуск: python D:\Projects\theosophia-site\_parse_all_docx.py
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

def is_author_candidate(s):
    """Строка похожа на имя автора/источника"""
    s = s.strip()
    if not s:
        return False
    if len(s) > 130:
        return False
    if '«' in s:
        return False
    if re.match(r'^\d{4}\.\d{2}', s):  # дата
        return False
    if re.match(r'^[\s\d\-\—\.]+$', s):  # только пробелы, цифры, тире, точки
        return False
    if s in ('.', '...', chr(8230), 'Сборник выписанных цитат', 'Новые цитаты', 'Несколько пояснений'):
        return False
    return True

def extract_and_parse(docx_path):
    """Извлекает все строки из таблиц docx, парсит в пары (текст, автор)"""
    d = Document(docx_path)
    # Собираем все строки из всех таблиц
    all_lines = []
    for table in d.tables:
        for row in table.rows:
            for cell in row.cells:
                t = cell.text.strip()
                if not t:
                    continue
                # Разбиваем многострочные ячейки
                for l in t.split('\n'):
                    l = l.strip()
                    if l:
                        all_lines.append(l)
    
    # Склеиваем всё в один текст
    full_text = '\n'.join(all_lines)
    
    # Разбиваем по разделителю (строка с точкой)
    blocks = re.split(r'\n\.\s*\n', full_text)
    
    parsed = []
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        
        lines = [l.strip() for l in block.split('\n') if l.strip()]
        if not lines:
            continue
        
        # Последняя строка — может быть автором
        author = ''
        if len(lines) >= 2:
            candidate = lines[-1]
            if is_author_candidate(candidate):
                author = candidate
                text_lines = lines[:-1]
            else:
                text_lines = lines
        else:
            text_lines = lines
        
        full_text = ' '.join(text_lines)
        full_text = re.sub(r'\s+', ' ', full_text).strip()
        
        if full_text and len(full_text) > 10:  # минимум 10 символов — не мусор
            # Убираем дублирование автора в конце текста
            if author and full_text.endswith(' ' + author):
                full_text = full_text[:-(len(author)+1)].strip().rstrip('.') + '.'
            elif author and full_text.endswith(author):
                full_text = full_text[:-len(author)].strip().rstrip('.') + '.'
            
            parsed.append((full_text, author))
    
    return parsed

# Файлы для обработки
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
        print('НЕ НАЙДЕН: ' + fname)
        continue
    
    quotes = extract_and_parse(path)
    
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
                # Используем обычное тире
                f.write('\u2014 ' + q['author'] + '\n')
            else:
                f.write('\n')
            f.write('\n')
    print('Сохранено: ' + path + ' (' + str(len(data)) + ')')

# Покажем примеры
if short:
    print('\n=== ПЕРВЫЕ 20 КОРОТКИХ ===')
    for q in short[:20]:
        a = ' \u2014 ' + q['author'] if q['author'] else ''
        print('  ' + q['text'][:100] + a)

if long:
    print('\n=== ПЕРВЫЕ 5 ДЛИННЫХ ===')
    for q in long[:5]:
        a = ' \u2014 ' + q['author'] if q['author'] else ''
        print('  [' + str(q['len']) + '] ' + q['text'][:80] + a)