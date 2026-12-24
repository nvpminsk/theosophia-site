"""
Парсинг docx с цитатами.
Структура файла:
- строки с цитатами (длинные, с кавычками или без)
- строки с авторами (короткие, одиночные имена)
- авторы прикрепляются к предыдущей цитате
"""

import json, zipfile, xml.etree.ElementTree as ET, re, os

def extract_paragraphs(path):
    z = zipfile.ZipFile(path)
    xml_content = z.read('word/document.xml')
    root = ET.fromstring(xml_content)
    p_list = []
    for p in root.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
        texts = []
        for t in p.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'):
            if t.text:
                texts.append(t.text)
        t = ''.join(texts).strip()
        if t:
            p_list.append(t)
    return p_list

# === Загружаем quotes.json ===
with open(r'D:\Projects\theosophia-site\static\data\quotes.json', 'r', encoding='utf-8') as f:
    existing = json.load(f)

# Нормализация для сравнения
def normalize(text):
    t = text.strip().rstrip('.')
    t = t.replace('\u00a0', ' ').replace('\n', ' ').replace('\r', '')
    t = re.sub(r'\s+', ' ', t).strip().lower()
    return t

existing_by_key = {}
for q in existing:
    key = normalize(q['text'])
    existing_by_key[key] = q

print(f'В quotes.json: {len(existing)} цитат')

# === Парсим docx ===
base = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты'
pars = extract_paragraphs(os.path.join(base, 'Цитаты. Морально-этические (для сайта).docx'))

# Убираем заголовок
pars = [p for p in pars if p != 'Сборник выписанных цитат']

print(f'Параграфов после очистки: {len(pars)}')

# === Анализируем, какие строки могут быть авторами ===
# Автор — это строка, которая:
# 1. Не содержит « (кавычки-ёлочки)
# 2. Не начинается с "..." (продолжение)
# 3. Не содержит ** (форматирование)
# 4. Короткая (< 150 символов) ИЛИ содержит только имя
# 5. Не содержит цифр в начале (дата)
# 6. Не заканчивается на многоточие/тире/вопрос

def looks_like_author(s, next_s=None):
    """Эвристика: похожа ли строка на имя автора, а не на цитату"""
    s = s.strip()
    # Однозначно НЕ автор
    if not s:
        return False
    if '«' in s:
        return False
    if s.startswith('...') or s.startswith('…'):
        return False
    if '**' in s:
        return False
    if re.match(r'^\d{4}', s):  # дата
        return False
    if s.endswith('...') or s.endswith('…'):
        return False
    
    # Если строка короткая — скорее автор
    if len(s) < 100:
        # Но не если это продолжение цитаты
        if next_s and next_s.startswith('...'):
            return False
        return True
    
    # Длинная строка — точно цитата
    return False

# === Проходим по параграфам и собираем пары ===
quotes = []
i = 0
while i < len(pars):
    p = pars[i].strip()
    if not p:
        i += 1
        continue
    
    # Проверяем, не автор ли это
    next_p = pars[i + 1] if i + 1 < len(pars) else ''
    
    if looks_like_author(p, next_p):
        # Это автор, но к чему он относится?
        # Автор может относиться к предыдущей цитате
        # Но если предыдущая уже имеет автора — это синглтон-строка (непонятно)
        if quotes and not quotes[-1]['author']:
            quotes[-1]['author'] = p
        else:
            # Строка без цитаты — это может быть заголовок темы
            # Пропускаем
            pass
        i += 1
        continue
    
    # Это цитата
    text = p
    author = ''
    
    # Смотрим, не идёт ли после неё автор
    if i + 1 < len(pars):
        next_p = pars[i + 1].strip()
        if looks_like_author(next_p, pars[i + 2] if i + 2 < len(pars) else ''):
            author = next_p
            i += 2
            quotes.append({'text': text, 'author': author})
            continue
    
    quotes.append({'text': text, 'author': author})
    i += 1

print(f'\nИзвлечено пар: {len(quotes)}')
print(f'С автором: {sum(1 for q in quotes if q["author"])}')
print(f'Без автора: {sum(1 for q in quotes if not q["author"])}')

# Печатаем первые 30 для проверки
print('\n--- Первые 30 пар ---')
for i, q in enumerate(quotes[:30]):
    auth = f' [{q["author"]}]' if q['author'] else ''
    print(f'  [{i:3d}] {q["text"][:80]}...{auth}')

# === Сравниваем с existing ===
new_quotes = []
matched = 0
for q in quotes:
    key = normalize(q['text'])
    if key in existing_by_key:
        matched += 1
    else:
        new_quotes.append(q)

print(f'\nСовпало с quotes.json: {matched}')
print(f'Новых: {len(new_quotes)}')

if new_quotes:
    print(f'\n--- Первые 10 новых ---')
    for q in new_quotes[:10]:
        auth = f' [{q["author"]}]' if q['author'] else ''
        print(f'  {q["text"][:100]}...{auth}')

# === Распределение ===
short_q = [q for q in quotes if len(q['text']) < 300]
medium_q = [q for q in quotes if 300 <= len(q['text']) < 800]
long_q = [q for q in quotes if len(q['text']) >= 800]

print(f'\n--- РАСПРЕДЕЛЕНИЕ ПО ДЛИНЕ ---')
print(f'  Короткие (<300):  {len(short_q)}')
print(f'  Средние (300-800): {len(medium_q)}')
print(f'  Длинные (>800):    {len(long_q)}')

# Выводим длинные для проверки
if long_q:
    print(f'\n--- ДЛИННЫЕ ЦИТАТЫ ({len(long_q)}) ---')
    for q in long_q:
        auth = f' [{q["author"]}]' if q['author'] else ''
        print(f'  ({len(q["text"])} симв.) {q["text"][:80]}...{auth}')