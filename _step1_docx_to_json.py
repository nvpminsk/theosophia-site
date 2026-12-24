"""
Шаг 1: Парсим "Цитаты. Морально-этические (для сайта).docx"
Сравниваем с существующим quotes.json
Выявляем: какие цитаты уже есть, какие нет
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

# === 1. Грузим quotes.json ===
with open(r'D:\Projects\theosophia-site\static\data\quotes.json', 'r', encoding='utf-8') as f:
    existing = json.load(f)

# Нормализуем для сравнения: по тексту (обрезанный, без лишних пробелов)
existing_set = set()
existing_by_text = {}
for q in existing:
    key = q['text'].strip().rstrip('.').lower().replace('\u00a0', ' ').replace('\n', ' ').replace('\r', '')
    key = re.sub(r'\s+', ' ', key).strip()
    existing_set.add(key)
    existing_by_text[key] = q

print(f'В quotes.json: {len(existing)} цитат')
print(f'Уникальных текстов: {len(existing_set)}')

# === 2. Парсим docx ===
base = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты'
pars = extract_paragraphs(os.path.join(base, 'Цитаты. Морально-этические (для сайта).docx'))

# Пропускаем заголовок
start = 1 if pars and pars[0] == 'Сборник выписанных цитат' else 0
pars = pars[start:]

print(f'\nВ docx (без заголовка): {len(pars)} параграфов')

# === 3. Выделяем пары (текст, автор) ===
quotes = []
i = 0
while i < len(pars):
    p = pars[i].strip()
    if not p:
        i += 1
        continue
    
    # Смотрим, является ли этот параграф цитатой (длинный текст)
    # а следующий — автором (короткая строка)
    text = p
    
    # Проверяем, не содержит ли строка автора прямо в конце через пробел
    # Например: "текст. Автор" или "текст Автор"
    # Ищем паттерн: в конце строки есть слово, которое может быть именем
    
    # Простейшая эвристика: если строка заканчивается на слово из 3+ букв
    # и следующая строка короткая (< 60) — это автор
    
    author = ''
    
    # Если следующая строка существует и это не длинный текст
    if i + 1 < len(pars):
        next_p = pars[i + 1].strip()
        # Автор — это обычно строка < 100 символов, без кавычек, 
        # не начинается с "...", не содержит дат
        if (len(next_p) < 100 and '«' not in next_p and '—' not in next_p
            and not next_p.startswith('...') and not re.match(r'^\d{4}', next_p)
            and next_p != text and next_p != 'Сборник выписанных цитат'):
            author = next_p
            i += 2  # пропускаем строку автора
            quotes.append({'text': text, 'author': author})
            continue
    
    # Нет автора — цитата без автора
    quotes.append({'text': text, 'author': ''})
    i += 1

print(f'\nИзвлечено пар (текст+автор): {len(quotes)}')
print(f'Из них с автором: {sum(1 for q in quotes if q["author"])}')
print(f'Без автора: {sum(1 for q in quotes if not q["author"])}')

# === 4. Сравниваем с существующим ===
new_quotes = []
matched = 0
for q in quotes:
    key = q['text'].strip().rstrip('.').lower().replace('\u00a0', ' ').replace('\n', ' ').replace('\r', '')
    key = re.sub(r'\s+', ' ', key).strip()
    
    if key in existing_set:
        matched += 1
    else:
        new_quotes.append(q)

print(f'\nСовпало с quotes.json: {matched}')
print(f'Новых (нет в quotes.json): {len(new_quotes)}')

if new_quotes:
    print(f'\n--- ПЕРВЫЕ 10 НОВЫХ ---')
    for q in new_quotes[:10]:
        print(f'  ТЕКСТ: {q["text"][:100]}')
        print(f'  АВТОР: {q["author"]}')
        print()

# === 5. Распределяем по длине ===
short_q = []    # < 300 символов
medium_q = []   # 300-800
long_q = []     # > 800

for q in quotes:
    l = len(q['text'])
    if l < 300:
        short_q.append(q)
    elif l < 800:
        medium_q.append(q)
    else:
        long_q.append(q)

print(f'\n--- РАСПРЕДЕЛЕНИЕ ПО ДЛИНЕ ---')
print(f'Короткие (<300): {len(short_q)}')
print(f'Средние (300-800): {len(medium_q)}')
print(f'Длинные (>800): {len(long_q)}')
print(f'Всего: {len(short_q)+len(medium_q)+len(long_q)}')