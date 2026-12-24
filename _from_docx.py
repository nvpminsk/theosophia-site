"""
Парсинг цитат напрямую из DOCX-файлов.
Каждая строка в docx — это отдельный параграф.
Цитаты идут последовательно, автор — на следующей строке после цитаты.

Запуск: python D:\Projects\theosophia-site\_from_docx.py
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

# 2. Парсим docx
def extract_paragraphs(docx_path):
    """Извлекает все параграфы из docx"""
    doc = Document(docx_path)
    texts = []
    for p in doc.paragraphs:
        t = p.text.strip()
        if t:
            texts.append(t)
    return texts

def is_marker(s):
    """Строка-мусор?"""
    if not s:
        return True
    if re.match(r'^\d{4}\.\d{2}', s):  # даты
        return True
    if s in ('Сборник выписанных цитат', 'Новые цитаты', 'Несколько пояснений', '.', '…'):
        return True
    if re.match(r'^\d+\.\s*$', s):  # номера 1., 2.
        return True
    # одни цифры
    if re.match(r'^\d+$', s) and len(s) <= 4:
        return True
    # названия месяцев как отдельные строки
    if s.strip() in ('Январь','Февраль','Март','Апрель','Май','Июнь',
                     'Июль','Август','Сентябрь','Октябрь','Ноябрь','Декабрь',
                     'Января','Февраля','Марта','Апреля','Мая','Июня',
                     'Июля','Августа','Сентября','Октября','Ноября','Декабря'):
        return True
    return False

def looks_like_author(s):
    """Строка похожа на имя автора/источника?"""
    s = s.strip()
    if not s:
        return False
    if len(s) > 120:
        return False
    if '«' in s:
        return False
    if is_marker(s):
        return False
    return True

def parse_docx(docx_path):
    """Парсит docx, возвращает список (text, author)"""
    pars = extract_paragraphs(docx_path)
    
    # Фильтруем маркеры
    pars = [p for p in pars if not is_marker(p)]
    
    quotes = []
    i = 0
    while i < len(pars):
        p = pars[i].strip()
        if not p:
            i += 1
            continue
        
        # Проверяем — может ли это быть автором?
        # Если строка короткая, не содержит кавычек и предыдущая строка — цитата без автора
        if (looks_like_author(p) and i > 0 and 
            not looks_like_author(pars[i-1]) and 
            not is_marker(pars[i-1]) and
            quotes and not quotes[-1][1] and
            len(p) < 100):
            # Это автор для предыдущей цитаты
            quotes[-1] = (quotes[-1][0], p)
            i += 1
            continue
        
        # Это цитата. Смотрим, не идёт ли за ней автор.
        text = p
        author = ''
        
        if i + 1 < len(pars):
            next_p = pars[i + 1].strip()
            if looks_like_author(next_p) and len(next_p) < 100:
                author = next_p
                i += 2
                quotes.append((text, author))
                continue
        
        quotes.append((text, author))
        i += 1
    
    return quotes

# 3. Обрабатываем все файлы
files = [
    ('Цитаты. Морально-этические (для сайта).docx', 'сайт'),
    ('Цитаты. Морально-этические.docx', 'полный'),
    ('Цитаты отобранные (для экзамена по философии).docx', 'экзамен'),
    ('Цитаты. Научные.docx', 'научные'),
    ('Цитаты. Морально-этические_нэтбук.docx', 'нэтбук'),
]

all_new = []
seen = set(existing_texts)
total_extracted = 0
total_dup = 0

for fname, label in files:
    path = os.path.join(SRC, fname)
    if not os.path.exists(path):
        # Может быть в архиве
        path = os.path.join(SRC, 'z_Архив', fname)
    if not os.path.exists(path):
        print(f'НЕ НАЙДЕН: {fname}')
        continue
    
    raw_quotes = parse_docx(path)
    total_extracted += len(raw_quotes)
    
    file_new = []
    file_dup = 0
    for text, author in raw_quotes:
        key = norm(text)
        if key in seen:
            file_dup += 1
            continue
        
        seen.add(key)
        file_new.append({'text': text, 'author': author, 'len': len(text)})
    
    all_new.extend(file_new)
    total_dup += file_dup
    print(f'{fname}: всего {len(raw_quotes)}, новых {len(file_new)}, дублей {file_dup}')

print(f'\nВсего извлечено: {total_extracted}')
print(f'Дублей: {total_dup}')
print(f'Новых: {len(all_new)}')

# 4. Сортируем по длине
short = [q for q in all_new if q['len'] < 300]
medium = [q for q in all_new if 300 <= q['len'] < 800]
long = [q for q in all_new if q['len'] >= 800]

print(f'\nКоротких (<300): {len(short)}')
print(f'Средних (300-800): {len(medium)}')
print(f'Длинных (>800): {len(long)}')

# 5. Сохраняем
for suffix, data in [('короткие', short), ('средние', medium), ('длинные', long)]:
    outpath = os.path.join(OUT, f'ГОТОВО_{suffix}.txt')
    with open(outpath, 'w', encoding='utf-8') as f:
        for i, q in enumerate(data, 1):
            f.write(f'{q["text"]}\n')
            f.write(f'— {q["author"]}\n' if q['author'] else '\n')
            f.write('\n')
    print(f'Сохранено: {outpath} ({len(data)} цитат)')

# 6. Покажем примеры
if short:
    print(f'\n=== ПЕРВЫЕ 15 КОРОТКИХ ===')
    for q in short[:15]:
        a = f' — {q["author"]}' if q['author'] else ''
        print(f'  {q["text"][:100]}...{a}')
    print()

if long:
    print(f'\n=== ПЕРВЫЕ 5 ДЛИННЫХ ===')
    for q in long[:5]:
        a = f' — {q["author"]}' if q['author'] else ''
        print(f'  [{q["len"]}] {q["text"][:80]}...{a}')