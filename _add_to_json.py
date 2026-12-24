"""
Добавляет НОВЫЕ цитаты в quotes.json из docx-файлов (4-колоночная структура).
Попутно удаляет мусорных авторов, чистит дубли автора из текста.
Длинные цитаты (>800) сохраняет отдельно в Word-файл.

Запуск: python D:\Projects\theosophia-site\_add_to_json.py
"""

import os, json, re
from docx import Document

SRC = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты'
JSON_PATH = r'D:\Projects\theosophia-site\static\data\quotes.json'
OUT = os.path.join(SRC, '01. txt формат')

# === 1. Загружаем существующий JSON ===
with open(JSON_PATH, 'r', encoding='utf-8') as f:
    existing = json.load(f)

def norm(t):
    t = t.strip().rstrip('.')
    t = re.sub(r'\s+', ' ', t).lower()
    return t

existing_texts = {norm(q['text']) for q in existing}
print('В quotes.json сейчас: ' + str(len(existing)) + ' цитат')

# === 2. Парсинг docx ===
def clean_author(author):
    """Очищает автора от мусора"""
    a = author.strip()
    # Мусорные авторы
    if not a: return ''
    if a in ('Предыдущие годы', 'Предыдущие', 'Новые цитаты', 'Новые цитаты ', ' .'):
        return ''
    if re.match(r'^\d{4}\.\d{2}', a):  # дата
        return ''
    if re.match(r'^[\s\-\—\d\.]+$', a):  # только тире-цифры
        return ''
    return a

def parse_4col(docx_path):
    """Извлекает (текст, автор) из 4-колоночной таблицы. 
    Падает на 1-колоночные — возвращает пустой список."""
    d = Document(docx_path)
    quotes = []
    
    for table in d.tables:
        cols = len(table.columns)
        if cols < 3:
            # Одноколоночная таблица — пропускаем
            continue
        
        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells]
            
            if len(cells) >= 4:
                author = cells[0].strip()
                text_cell = cells[3].strip()
            elif len(cells) == 3:
                author = cells[0].strip()
                text_cell = cells[2].strip()
            else:
                continue
            
            if not text_cell or len(text_cell) < 10:
                continue
            
            text = re.sub(r'\s+', ' ', text_cell).strip()
            
            # Убираем дату из начала текста
            text = re.sub(r'^\d{4}\.\d{2}\s+\S+\s+', '', text)
            text = re.sub(r'^\d{4}\.\d{2}\s+', '', text)
            
            # Очищаем автора
            author = clean_author(author)
            
            # Если автор не указан, но в тексте есть имя — не трогаем
            # Убираем дублирование автора в конце текста
            if author and text.endswith(' ' + author):
                text = text[:-(len(author)+1)].strip().rstrip('.') + '.'
            elif author and text.endswith(author):
                text = text[:-len(author)].strip().rstrip('.') + '.'
            
            quotes.append({'text': text, 'author': author, 'len': len(text)})
    
    return quotes

# === 3. Обработка файлов ===
files = [
    ('Цитаты. Морально-этические.docx', 'полный'),
    ('Цитаты отобранные (для экзамена по философии).docx', 'экзамен'),
    ('Цитаты. Научные.docx', 'научные'),
    ('Цитаты. Морально-этические_нэтбук.docx', 'нэтбук'),
]

all_new = []
all_long = []
seen = set(existing_texts)

for fname, label in files:
    path = os.path.join(SRC, fname)
    quotes = parse_4col(path)
    
    new_q = []
    dup_count = 0
    for q in quotes:
        key = norm(q['text'])
        if key in seen:
            dup_count += 1
            continue
        seen.add(key)
        new_q.append(q)
    
    all_new.extend(new_q)
    print(label + ': ' + str(len(quotes)) + ' цитат, новых ' + str(len(new_q)) + ', дублей ' + str(dup_count))

print('\nИТОГО НОВЫХ: ' + str(len(all_new)))

short = [q for q in all_new if q['len'] < 300]
medium = [q for q in all_new if 300 <= q['len'] < 800]
long = [q for q in all_new if q['len'] >= 800]

print('Коротких (<300): ' + str(len(short)))
print('Средних (300-800): ' + str(len(medium)))
print('Длинных (>800): ' + str(len(long)))

# === 4. Сохраняем короткие и средние в JSON ===
added_count = 0
for q in short + medium:
    entry = {'text': q['text'], 'author': q['author']}
    existing.append(entry)
    added_count += 1

with open(JSON_PATH, 'w', encoding='utf-8') as f:
    json.dump(existing, f, ensure_ascii=False, indent=2)

print('\nДобавлено в quotes.json: ' + str(added_count) + ' цитат')
print('Всего в quotes.json теперь: ' + str(len(existing)))

# === 5. Длинные — сохраняем в txt-файл и в Word ===
if long:
    long_txt = os.path.join(OUT, 'ДЛИННЫЕ_ЦИТАТЫ.txt')
    with open(long_txt, 'w', encoding='utf-8') as f:
        f.write('ДЛИННЫЕ ЦИТАТЫ (более 800 символов)\n')
        f.write('Скопируй их в отдельный Word-файл\n')
        f.write('=' * 60 + '\n\n')
        for q in long:
            f.write(q['text'] + '\n')
            if q['author']:
                f.write('\u2014 ' + q['author'] + '\n')
            else:
                f.write('\n')
            f.write('\n')
    print('Длинные цитаты сохранены: ' + long_txt + ' (' + str(len(long)) + ')')

# === 6. Показываем примеры ===
if short:
    print('\n=== ПЕРВЫЕ 10 КОРОТКИХ (добавлены) ===')
    for q in short[:10]:
        a = ' \u2014 ' + q['author'] if q['author'] else ''
        print('  ' + q['text'][:100] + a)

if medium:
    print('\n=== ПЕРВЫЕ 5 СРЕДНИХ (добавлены) ===')
    for q in medium[:5]:
        a = ' \u2014 ' + q['author'] if q['author'] else ''
        print('  [' + str(q['len']) + '] ' + q['text'][:100] + a)

if long:
    print('\n=== ДЛИННЫЕ (' + str(len(long)) + ' шт) ===')
    for q in long:
        a = ' \u2014 ' + q['author'] if q['author'] else ''
        print('  [' + str(q['len']) + '] ' + q['text'][:60] + a)