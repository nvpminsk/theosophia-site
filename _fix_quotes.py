import json, re

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

fixes = 0

for i, q in enumerate(data):
    t = q['text'].strip()
    a = q['author'].strip()
    original_t = t
    original_a = a
    
    # --- Случай 1: Евангелие от X в тексте, Библия в author ---
    # Переносим ссылку из текста в author, оставляя только текст цитаты
    m = re.search(r'\.\s*(Евангелие\s+от\s+[^.]+\.?\s*[^.]*?(?:\d+:\d+)?(?:-\d+)?)', t)
    if m and a == 'Библия':
        ref = m.group(1).strip()
        t = t[:m.start()].strip().rstrip('.') + '.'
        a = f'Библия. {ref}'
        fixes += 1
        print(f'  [{i}] ЕВАНГЕЛИЕ: "{original_t[:80]}..."')
        print(f'         text→"{t[:80]}..."')
        print(f'         author: "{original_a}" → "{a}"')
        print()
    
    # --- Случай 2: Автор внутри текста (текст содержит имя автора) ---
    # Если имя автора упоминается в начале текста ("Автор: текст"), убираем его из текста
    # Проверяем: начинается ли текст с имени автора
    if a and len(a) > 3:
        # Убираем мусорные символы из author для сравнения
        a_clean = a.strip().rstrip('.')
        # Проверяем, начинается ли текст с этого имени
        if t.startswith(a_clean) or t.startswith(a_clean + ' '):
            # Это случай "Пифагор: текст" или "Пифагор сказал..." при author=Пифагор
            # Оставляем как есть - имя в тексте оправдано (это не дубль, а отсылка)
            pass
        # Проверяем другие формы дубля
        # Например: "текст. Автор" в конце текста
        if t.endswith(' ' + a_clean) or t.endswith(' ' + a_clean + '.') or t.endswith(' ' + a_clean + ')'):
            # Убираем имя автора из конца текста
            idx = t.rfind(a_clean)
            t = t[:idx].strip().rstrip('.') + '.'
            fixes += 1
            print(f'  [{i}] ДУБЛЬ В КОНЦЕ: "{original_t[:80]}..."')
            print(f'         text→"{t[:80]}..."')
            print()
    
    # --- Случай 3: Разрывы строк в author ---
    a = a.replace('\n', ' ').replace('\r', ' ')
    a = re.sub(r'\s+', ' ', a).strip()
    
    # --- Случай 4: "Библия" или "Евангелие" в тексте, но автор другой ---
    # Если текст содержит библейскую ссылку (глава:стих), а author не Библия
    if re.search(r'[\dIVX]+:\d+', t) and a not in ('Библия',) and 'Библия' not in a and 'Евангелие' not in a:
        if any(bible_word in t for bible_word in ['Евангелие', 'Псалом', 'Бытие', 'Исход', 'Притчи', 'Книга']):
            print(f'  [{i}] БИБЛ.ССЫЛКА БЕЗ БИБЛИИ: text="{t[:120]}" | author="{a}"')
    
    q['text'] = t
    q['author'] = a

# --- Случай 5: Библейская ссылка в тексте дублируется с author ---
# Например: текст="... Евангелие от Матфея, XVIII:3-4", author="Библия"
# Переносим ссылку в author

print(f'\nВсего исправлений: {fixes}')

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f'Файл сохранён. {len(data)} цитат.')