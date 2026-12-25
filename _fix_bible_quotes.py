import json, re

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

fixes = 0

for i, q in enumerate(data):
    t = q['text']
    a = q['author'].strip()
    changed = False
    
    # --- [241] Екклесиаст III, 22 в тексте + Библия, Ветхий Завет в author ---
    m = re.search(r'\.\s*Екклесиаст\s+([IVXLCDM\d\s,–-]+)', t)
    if m and 'Библи' in a:
        ref = m.group(0).strip('.')
        t = t[:m.start()].strip().rstrip('.') + '.'
        a = f'Екклесиаст {m.group(1).strip()}. Ветхий Завет'
        changed = True
        print(f'  [{i}] Екклесиаст: исправлено')
    
    # --- [234] 2-е Коринфянам, 3:6 в тексте + Библия в author ---
    m = re.search(r'\.\s*(\d+-[ея]\s+\S+[^.]*?\d+:\d+)', t)
    if m and 'Библия' in a:
        ref = m.group(1).strip()
        t = t[:m.start()].strip().rstrip('.') + '.'
        if a in ('Библия',):
            a = f'Библия. {ref}'
        else:
            a = f'{a}. {ref}'
        changed = True
        print(f'  [{i}] Коринфянам: исправлено')
    
    # --- Сирах, Притчи в тексте + Библия в author ---
    for book in ['Сирах', 'Притчи']:
        m = re.search(r'\.\s*' + book + r'[^.]*?(?:\d+:\d+)?', t)
        if m and 'Библи' in a:
            ref = m.group(0).strip('. ')
            t = t[:m.start()].strip().rstrip('.') + '.'
            book_part = ref.split('. ', 1)[1] if '. ' in ref else ref
            a = f'Библия. {book_part}'
            changed = True
            print(f'  [{i}] {book}: исправлено')
    
    # --- Псалом в тексте + Библия ---
    m = re.search(r'\.\s*Псалом\s+(\d+:\d+)', t)
    if m and 'Библи' in a:
        ref = m.group(0).strip('. ')
        t = t[:m.start()].strip().rstrip('.') + '.'
        a = f'Библия. Псалом {m.group(1)}'
        changed = True
        print(f'  [{i}] Псалом: исправлено')
    
    # --- [242, 243] Ветхий Завет — убрать ссылку из текста ---
    # Если в тексте есть "Притчи XVII, 22", а author "Библия, Ветхий Завет"
    m = re.search(r'\.\s*([А-Я][а-я]+\s+[IVXLCDM\d\s,–-]+)', t)
    if m and 'Ветхий' in a and 'Библи' in a:
        ref = m.group(1).strip()
        t = t[:m.start()].strip().rstrip('.') + '.'
        a = f'Библия. {ref}. Ветхий Завет'
        changed = True
        print(f'  [{i}] Ветхий Завет: исправлено')
    
    # --- [1263] пустой автор, но в тексте "Евангелие от Матфея" ---
    m = re.search(r'\.\s*(Евангелие\s+от\s+\S+\s*,\s*\d+:\d+(?:[–-]\d+)?)', t)
    if m and not a:
        ref = m.group(1).strip()
        t = t[:m.start()].strip().rstrip('.') + '.'
        a = f'Библия. {ref}'
        changed = True
        print(f'  [{i}] Евангелие (пустой автор): исправлено')
    
    if changed:
        q['text'] = t
        q['author'] = a
        fixes += 1

print(f'\nВсего исправлено: {fixes}')

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print('Сохранено. Всего цитат: ' + str(len(data)))