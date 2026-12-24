"""
Чистка цитат — версия 3.
Логика: читаем txt-файл, разбиваем на блоки по пустым строкам.
Каждый блок — это одна цитата (может быть 1 строка = только текст, 
или 2 строки = текст + автор).

Запуск: python D:\Projects\theosophia-site\_clean_v3.py
"""

import json, re, os

# === ПУТИ ===
SRC = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты\01. txt формат'
JSON_PATH = r'D:\Projects\theosophia-site\static\data\quotes.json'

# === Загружаем existing ===
with open(JSON_PATH, 'r', encoding='utf-8') as f:
    existing = json.load(f)

def norm(t):
    t = t.strip().rstrip('.')
    t = re.sub(r'\s+', ' ', t).lower()
    return t

existing_texts = {norm(q['text']) for q in existing}

# === Список абсолютно пустых строк (маркер) ===
def is_empty(line):
    return not line.strip()

def is_marker(line):
    """Технический мусор?"""
    s = line.strip()
    if not s:
        return True
    # Просто цифра с точкой: "1.", "2."
    if re.match(r'^\d+\.\s*$', s):
        return True
    # Даты: "2012.06", "2018.03 Март"
    if re.match(r'^\d{4}\.\d{2}', s):
        return True
    # Названия месяцев
    if s.strip() in ('Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь',
                     'Июль', 'Август', 'Сентябрь', 'Окторябрь', 'Ноябрь', 'Декабрь',
                     'Января', 'Февраля', 'Марта', 'Апреля', 'Мая', 'Июня',
                     'Июля', 'Августа', 'Сентября', 'Октября', 'Ноября', 'Декабря'):
        return True
    # заголовки
    if s.startswith('===') or s in ('Сборник выписанных цитат', 'Новые цитаты',
                                    'Несколько пояснений', '.'):
        return True
    # "[число]" 
    if re.match(r'^\[\d+\]', s):
        return True
    return False

def looks_like_author(s):
    """Короткая строка, похожая на имя автора/источника"""
    s = s.strip()
    if not s:
        return False
    if len(s) > 120:  # слишком длинно для автора
        return False
    if '«' in s:  # кавычки — это цитата
        return False
    if s.startswith('...') or s.startswith('…'):
        return False
    if is_marker(s):
        return False
    return True

def read_blocks(filepath):
    """Разбивает txt-файл на блоки (по пустым строкам), возвращает список блоков"""
    with open(filepath, 'r', encoding='cp1251') as f:
        text = f.read()
    
    lines = text.split('\n')
    
    blocks = []
    current_block = []
    
    for line in lines:
        stripped = line.strip()
        if is_marker(stripped):
            continue
        if not stripped:
            if current_block:
                blocks.append(current_block)
                current_block = []
        else:
            current_block.append(stripped)
    
    if current_block:
        blocks.append(current_block)
    
    return blocks

def parse_block(block):
    """Блок строк — одна цитата.
    Возможные варианты:
    - [текст]
    - [текст, автор]
    - [текст, пусто/мусор, автор]
    """
    # Убираем пустые строки из блока
    lines = [l for l in block if l.strip() and not is_marker(l)]
    if not lines:
        return None
    
    if len(lines) == 1:
        # Только текст, без автора
        return (lines[0].strip(), '')
    
    # 2 или больше строк
    # Последняя строка может быть автором (если короткая)
    # Всё остальное — текст
    text_lines = []
    author = ''
    
    for i, l in enumerate(lines):
        if i == len(lines) - 1 and looks_like_author(l):
            author = l.strip()
        else:
            text_lines.append(l.strip())
    
    text = ' '.join(text_lines)
    # Чистим множественные пробелы
    text = re.sub(r'\s+', ' ', text).strip()
    
    return (text, author)

# === Обработка всех файлов ===
files = [
    'Цитаты. Морально-этические (для сайта).txt',
    'Цитаты. Морально-этические.txt',
    'Цитаты отобранные (для экзамена по философии).txt',
    'Цитаты. Научные.txt',
    'Цитаты. Морально-этические_нэтбук.txt',
]

all_quotes = []
seen_texts = set(existing_texts)
total_dups = 0
total_extracted = 0

for fname in files:
    path = os.path.join(SRC, fname)
    blocks = read_blocks(path)
    file_quotes = []
    file_dups = 0
    
    for block in blocks:
        result = parse_block(block)
        if result is None:
            continue
        text, author = result
        total_extracted += 1
        
        key = norm(text)
        if key in seen_texts:
            file_dups += 1
            continue
        
        seen_texts.add(key)
        
        # Убираем дублирование автора в конце текста
        if author and text.endswith(author):
            text = text[:-len(author)].strip().rstrip('.') + '.'
        
        file_quotes.append({
            'text': text,
            'author': author,
            'source': fname,
            'length': len(text)
        })
    
    all_quotes.extend(file_quotes)
    total_dups += file_dups
    print(f'{fname}: блоков={len(blocks)}, извлечено={len(file_quotes)}, дублей={file_dups}')

print(f'\nВсего извлечено: {total_extracted}')
print(f'Дублей (уже есть): {total_dups}')
print(f'Новых: {len(all_quotes)}')

# === Распределение ===
short = [q for q in all_quotes if q['length'] < 300]
medium = [q for q in all_quotes if 300 <= q['length'] < 800]
long = [q for q in all_quotes if q['length'] >= 800]

print(f'\nКоротких (<300): {len(short)}')
print(f'Средних (300-800): {len(medium)}')
print(f'Длинных (>800): {len(long)}')

# === Сохранение ===
for suffix, data in [('короткие', short), ('средние', medium), ('длинные', long)]:
    outpath = os.path.join(SRC, f'ГОТОВО_{suffix}.txt')
    with open(outpath, 'w', encoding='utf-8') as f:
        for i, q in enumerate(data, 1):
            f.write(f'{i}.\n{q["text"]}\n')
            if q['author']:
                f.write(f'— {q["author"]}\n')
            else:
                f.write('\n')
            f.write('\n')
    print(f'\nСохранено: {outpath} ({len(data)} цитат)')

# Покажем примеры
if short:
    print(f'\n=== ПЕРВЫЕ 10 КОРОТКИХ ===')
    for q in short[:10]:
        print(f'  {q["text"][:100]}')
        print(f'  — {q["author"]}' if q['author'] else '  (без автора)')
        print()