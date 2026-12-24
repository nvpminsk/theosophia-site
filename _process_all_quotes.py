"""
Обработка всех txt-файлов с цитатами.
1. Читает каждый файл (CP1251)
2. Извлекает цитаты (текст + автор)
3. Сравнивает с существующим quotes.json
4. Выводит: какие новые цитаты есть, их длину, дубли
5. Сохраняет результаты для дальнейшей ручной разборки
"""

import json, re, os

base = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты\01. txt формат'
json_path = r'D:\Projects\theosophia-site\static\data\quotes.json'

# === 1. Грузим существующий quotes.json ===
with open(json_path, 'r', encoding='utf-8') as f:
    existing = json.load(f)

def normalize(text):
    t = text.strip().rstrip('.')
    t = t.replace('\u00a0', ' ').replace('\n', ' ').replace('\r', '')
    t = re.sub(r'\s+', ' ', t).strip().lower()
    return t

existing_by_text = {}
for q in existing:
    key = normalize(q['text'])
    existing_by_text[key] = q

print(f'В quotes.json: {len(existing)} цитат')
print()

# === 2. Функция парсинга txt ===
def looks_like_author(line):
    """Строка похожа на имя автора?"""
    s = line.strip()
    if not s:
        return False
    if '«' in s or '—' in s:
        return False
    if s.startswith('...') or s.startswith('…'):
        return False
    if re.match(r'^\d{4}', s):
        return False
    if len(s) < 100:
        return True
    return False

def parse_txt(filepath, encoding='cp1251'):
    """Парсит txt-файл цитат. Возвращает список (text, author)"""
    with open(filepath, 'r', encoding=encoding) as f:
        text = f.read()
    
    lines = text.split('\n')
    # Чистим строки
    lines = [l.strip() for l in lines if l.strip()]
    
    # Убираем заголовки
    lines = [l for l in lines if l not in ('Сборник выписанных цитат',) and not l.startswith('Новые цитаты')]
    
    quotes = []
    i = 0
    while i < len(lines):
        line = lines[i]
        
        # Пропускаем строки-заголовки тем (начинаются с "====" или слова в кавычках как темы)
        if line.startswith('===') or re.match(r'^[А-ЯA-Z][а-яa-z].*:$', line) or re.match(r'^\d+\.\s*$', line):
            i += 1
            continue
        
        # Проверяем, не автор ли это
        next_line = lines[i + 1] if i + 1 < len(lines) else ''
        
        if looks_like_author(line):
            # Это автор — прикрепляем к предыдущей цитате, если у неё нет автора
            if quotes and not quotes[-1][1]:
                quotes[-1] = (quotes[-1][0], line)
            # Иначе — возможно, это заголовок темы; пропускаем
            i += 1
            continue
        
        # Это цитата
        text = line
        author = ''
        
        # Смотрим, не идёт ли после цитаты автор
        if next_line and looks_like_author(next_line):
            author = next_line
            i += 2
        else:
            i += 1
        
        quotes.append((text, author))
    
    return quotes

# === 3. Обрабатываем каждый файл ===
files = [
    'Цитаты. Морально-этические (для сайта).txt',
    'Цитаты. Морально-этические.txt',
    'Цитаты отобранные (для экзамена по философии).txt',
    'Цитаты. Научные.txt',
    'Цитаты. Морально-этические_нэтбук.txt',
]

all_new = []  # (source_file, text, author, length)
all_short = []
all_medium = []
all_long = []

for fname in files:
    path = os.path.join(base, fname)
    quotes = parse_txt(path)
    
    # Сравниваем с existing
    new_q = []
    dup_q = []
    for text, author in quotes:
        key = normalize(text)
        if key in existing_by_text:
            dup_q.append((text, author))
        else:
            new_q.append((text, author))
    
    # Распределяем по длине
    short = [q for q in new_q if len(q[0]) < 300]
    medium = [q for q in new_q if 300 <= len(q[0]) < 800]
    long = [q for q in new_q if len(q[0]) >= 800]
    
    print(f'--- {fname} ---')
    print(f'  Всего цитат: {len(quotes)}')
    print(f'  Уже есть в JSON: {len(dup_q)}')
    print(f'  Новых: {len(new_q)}')
    print(f'    коротких (<300): {len(short)}')
    print(f'    средних (300-800): {len(medium)}')
    print(f'    длинных (>800): {len(long)}')
    
    all_new.extend([(fname, t, a, len(t)) for t, a in new_q])
    all_short.extend([(fname, t, a) for t, a in short])
    all_medium.extend([(fname, t, a) for t, a in medium])
    all_long.extend([(fname, t, a) for t, a in long])
    print()

print(f'ИТОГО новых цитат: {len(all_new)}')
print(f'  Коротких: {len(all_short)}')
print(f'  Средних: {len(all_medium)}')
print(f'  Длинных: {len(all_long)}')

# === 4. Выводим примеры новых цитат ===
print('\n' + '='*70)
print('ПРИМЕРЫ НОВЫХ КОРОТКИХ ЦИТАТ (первые 20):')
print('='*70)
for fname, t, a in all_short[:20]:
    auth = f' — {a}' if a else ''
    print(f'  [{len(t)}] {t[:120]}...{auth}')

if all_medium:
    print('\n' + '='*70)
    print('ПРИМЕРЫ НОВЫХ СРЕДНИХ ЦИТАТ (первые 10):')
    print('='*70)
    for fname, t, a in all_medium[:10]:
        auth = f' — {a}' if a else ''
        print(f'  [{len(t)}] {t[:120]}...{auth}')

if all_long:
    print('\n' + '='*70)
    print('ДЛИННЫЕ ЦИТАТЫ (все):')
    print('='*70)
    for fname, t, a in all_long:
        auth = f' — {a}' if a else ''
        print(f'  [{len(t)}] {t[:100]}...{auth}')

# === 5. Сохраняем результаты в файлы ===
outdir = base
for suffix, data in [('короткие', all_short), ('средние', all_medium), ('длинные', all_long)]:
    outpath = os.path.join(outdir, f'00_НОВЫЕ_{suffix}.txt')
    with open(outpath, 'w', encoding='utf-8') as f:
        for src, t, a in data:
            auth = f' — {a}' if a else ''
            f.write(f'[{len(t)}] [{src}]\n')
            f.write(f'{t}\n{auth}\n\n')
    print(f'\nСохранено: 00_НОВЫЕ_{suffix}.txt — {len(data)} цитат')