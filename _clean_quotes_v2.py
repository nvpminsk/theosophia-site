"""
Финальная чистка цитат из txt-файлов.
Запуск из любого места:
    python D:\Projects\theosophia-site\_clean_quotes_v2.py

Результат: очищенные цитаты в папке с исходниками
"""

import json, re, os, sys

# === ПУТИ ===
src_dir = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты\01. txt формат'
json_path = r'D:\Projects\theosophia-site\static\data\quotes.json'

# === 1. Загружаем существующий quotes.json ===
with open(json_path, 'r', encoding='utf-8') as f:
    existing = json.load(f)

def normalize(text):
    t = text.strip().rstrip('.')
    t = t.replace('\u00a0', ' ').replace('\n', ' ').replace('\r', '')
    t = re.sub(r'\s+', ' ', t).strip().lower()
    return t

existing_texts = set()
for q in existing:
    existing_texts.add(normalize(q['text']))

print(f'Загружено из quotes.json: {len(existing)} цитат')

# === 2. Читаем все txt-файлы ===
files = [
    'Цитаты. Морально-этические (для сайта).txt',
    'Цитаты. Морально-этические.txt',
    'Цитаты отобранные (для экзамена по философии).txt',
    'Цитаты. Научные.txt',
    'Цитаты. Морально-этические_нэтбук.txt',
]

def is_marker_line(line):
    """Техническая строка-маркер?"""
    # [число] [файл.расширение] или [число]
    if re.match(r'^\[\d+\]', line):
        return True
    # Цифры в начале строки с точкой: "1.", "2.", "45."
    if re.match(r'^\d+\.\s*$', line):
        return True
    # Строки вроде "2012.06", "2018.03 Март"
    if re.match(r'^\d{4}\.\d{2}', line):
        return True
    # "Май", "Июнь" и т.п.
    if line.strip() in ('Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь',
                        'Июль', 'Август', 'Сентябрь', 'Окторябрь', 'Ноябрь', 'Декабрь',
                        'Января', 'Февраля', 'Марта', 'Апреля', 'Мая', 'Июня',
                        'Июля', 'Августа', 'Сентября', 'Октября', 'Ноября', 'Декабря'):
        return True
    # Заголовки тем: "====", "Новые цитаты", "Несколько пояснений"
    if line.startswith('===') or line in ('Сборник выписанных цитат', 'Новые цитаты', 
                                          'Несколько пояснений', '.', '…'):
        return True
    # Номера пунктов: "1. ", "2. " (только номер без текста)
    if re.match(r'^\d+\.\s*[A-ZА-Я]', line) and len(line) < 10:
        return True
    return False

def looks_like_author(line):
    """Строка похожа на имя автора/источника?"""
    s = line.strip()
    if not s:
        return False
    if len(s) > 130:  # длинная строка — это текст
        return False
    if '«' in s:  # кавычки — это цитата
        return False
    if s.startswith('...') or s.startswith('…'):
        return False
    if s in ('.', '…'):  # технические символы
        return False
    # Разрешённые паттерны автора
    # Имя: "Аристотель", "Альбер Камю", "Mr. Freeman"
    # Традиция: "Индийская мудрость", "Суфийская традиция"
    # Источник: "Библия", "Агни Йога", "к/ф «Запретное царство»"
    # Ссылка: "Лозунг демонстрантов", "Напутствие Неба"
    return True

def clean_author_text(text, author):
    """Убирает дублирование автора из конца текста"""
    if not author:
        return text
    # Ищем автора в конце текста
    for sep in ['', '. ', '.', ' ** ', ' **', '** ', ',']:
        suffix = sep + author
        if text.endswith(suffix):
            text = text[:-len(suffix)]
            break
    # Чистим хвосты вида " Хадис, с.86"
    if author.lower() in ('суфийская традиция', 'индийская мудрость', 'китайская мудрость',
                          'восточная мудрость', 'браминская мудрость', 'узбекское изречение',
                          'японское изречение', 'латинское изречение', 'норвежская мудрость',
                          'русская поговорка', 'русские пословицы', 'магические имена',
                          'из высказываний толтеков', 'пословица навахо', 'суфийские афоризмы',
                          'античные афоризмы', 'коан', 'афоримзы коан'):
        # Убираем из текста ссылки и пояснения
        # Например: "текст. Хадис, с.86" → "текст"
        if author.lower() in ('суфийская традиция',):
            # Проверяем, нет ли в тексте "Хадис, с."
            m = re.search(r'\.\s*Хадис[^.]*\.?\s*$', text)
            if m:
                text = text[:m.start()+1]
        # Убираем общие случаи: последнее предложение содержит ключевые слова-триггеры
        # "текст. Афоризмы" → "текст"
        # "текст. Индийская мудрость" → это может быть частью текста, не трогаем
    
    return text.strip()

def parse_source_line(line):
    """Парсит исходную строку на (текст, автор).
    Возвращает (text, author) или (text, None)"""
    text = line
    
    # Если в строке есть '—', разделяем
    parts = line.split(' — ', 1)
    if len(parts) == 2:
        return parts[0].strip(), parts[1].strip()
    
    return text, None

# === 3. Обработка ===
all_new_quotes = []
seen_texts = set()

for fname in files:
    path = os.path.join(src_dir, fname)
    try:
        with open(path, 'r', encoding='cp1251') as f:
            raw = f.read()
    except:
        with open(path, 'r', encoding='utf-8') as f:
            raw = f.read()
    
    lines = [l.strip() for l in raw.split('\n')]
    
    # Собираем цитаты построчно
    quotes = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line or is_marker_line(line):
            i += 1
            continue
        
        # Проверяем, не автор ли эта строка
        # Автор — короткая строка, следующая за другим текстом
        if i > 0 and not is_marker_line(lines[i-1]) and not is_marker_line(line):
            prev = lines[i-1]
            if looks_like_author(line) and not looks_like_author(prev):
                # Прикрепляем автора к предыдущей цитате
                if quotes:
                    q = quotes[-1]
                    if not q[1]:  # если у предыдущей ещё нет автора
                        quotes[-1] = (q[0], line)
                i += 1
                continue
        
        # Сама строка может содержать и текст и автора
        text, author = parse_source_line(line)
        
        # Если строка похожа на цитату (не автор)
        if not looks_like_author(text) or len(text) > 130:
            # Очищаем автора из текста
            if author:
                text = clean_author_text(text, author)
            quotes.append((text, author or ''))
        else:
            # Это строка-автор без предшествующей цитаты
            # Пропускаем
            pass
        
        i += 1
    
    # Фильтруем: убираем дубли внутри файла + с existing
    unique = []
    dups = 0
    for text, author in quotes:
        key = normalize(text)
        if key in existing_texts or key in seen_texts:
            dups += 1
            continue
        # Очищаем текст от хвостов
        text = clean_author_text(text, author)
        seen_texts.add(key)
        unique.append((text, author))
    
    all_new_quotes.extend([(fname, t, a) for t, a in unique])
    
    print(f'{fname}:')
    print(f'  Всего: {len(quotes)}, дублей: {dups}, новых: {len(unique)}')

print(f'\nВСЕГО НОВЫХ ЦИТАТ (нет в quotes.json): {len(all_new_quotes)}')

# === 4. Сортируем и делим по длине ===
short_q = []
medium_q = []
long_q = []

for fname, text, author in all_new_quotes:
    l = len(text)
    entry = {'text': text, 'author': author, 'source': fname, 'length': l}
    if l < 300:
        short_q.append(entry)
    elif l < 800:
        medium_q.append(entry)
    else:
        long_q.append(entry)

print(f'\nКоротких (<300): {len(short_q)}')
print(f'Средних (300-800): {len(medium_q)}')
print(f'Длинных (>800): {len(long_q)}')

# === 5. Сохраняем ===
for suffix, data in [('короткие', short_q), ('средние', medium_q), ('длинные', long_q)]:
    outpath = os.path.join(src_dir, f'ГОТОВО_{suffix}.txt')
    with open(outpath, 'w', encoding='utf-8') as f:
        for i, q in enumerate(data, 1):
            f.write(f'{q["text"]}\n')
            if q['author']:
                f.write(f'— {q["author"]}\n')
            else:
                f.write('\n')
            f.write('\n')
    print(f'Сохранено: {outpath} ({len(data)} цитат)')

print('\nГотово! Файлы можно забирать из папки с txt.')