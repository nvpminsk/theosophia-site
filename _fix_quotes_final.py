import json, re

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

fixes = 0

for i, q in enumerate(data):
    t = q['text'].strip()
    a = q['author'].strip()
    changed = False

    # --- 1. Евангельские ссылки: "текст. Евангелие от Матфея, XI:12" + author="Библия" ---
    # Переносим ссылку из текста в author
    m = re.search(
        r'\.\s*(Евангелие\s+от\s+[а-яёА-ЯЁ]+\s*,\s*[XVICLxivcl\d]+\s*:\s*\d+(?:\s*[–-]\s*\d+)?)',
        t
    )
    if m and a == 'Библия':
        ref = m.group(1).strip()
        t = t[:m.start()].strip().rstrip('.') + '.'
        a = f'Библия. {ref}'
        changed = True
        print(f'  [{i}] Евангелие: текст без ссылки, author={a}')

    # --- 2. Разрывы строк в author ---
    # Тип А: часть имени "Антуан де \nСент-Экзюпери" → "Антуан де Сент-Экзюпери"
    old_a = a
    a = a.replace('\r\n', ' ').replace('\n', ' ').replace('\r', ' ')
    # Если это не просто сжатие пробелов, а реальное изменение
    a = re.sub(r'\s+', ' ', a).strip()
    if a != old_a:
        changed = True
        if old_a.startswith('Афоризмы') or old_a.startswith('Афоримзы'):
            pass  # склеиваем, будет "Афоризмы Восточная мудрость" — и это ок
        print(f'  [{i}] Разрыв строк: "{old_a}" → "{a}"')

    # --- 3. Дубль автора в конце текста (только пояснение после имени) ---
    # Паттерн: текст заканчивается на ". Имя. Пояснение из 2+ слов"
    # Например: "всё, что надо. Брайан Трейси. Известный специалист по психологии успеха"
    if a and len(a) > 2:
        a_plain = a.rstrip('.')
        # Ищем: в конце текста стоит ". Имя автора. Пояснение" (пояснение длиннее 3 слов)
        pat = r'\.\s*' + re.escape(a_plain) + r'\.\s+(.+)$'
        m2 = re.search(pat, t)
        if m2:
            explanation = m2.group(1)
            # Убираем из текста только если пояснение явно лишнее (≥3 слов ИЛИ содержит "специалист|психолог|известный|автор|доктор|философ|писатель|поэт|учёный|учитель")
            words = explanation.split()
            if len(words) >= 3 or any(kw in explanation.lower() for kw in ['специалист', 'психолог', 'известный', 'автор ', 'доктор', 'философ', 'писатель', 'поэт', 'учёный', 'учитель', 'профессор', 'мастер']):
                t = t[:m2.start()].strip().rstrip('.') + '.'
                changed = True
                print(f'  [{i}] Дубль автора: убрано пояснение "{explanation}"')

    q['text'] = t
    q['author'] = a
    if changed:
        fixes += 1

print(f'\nИсправлено: {fixes}')

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f'Сохранено. Всего цитат: {len(data)}')