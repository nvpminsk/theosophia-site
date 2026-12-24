import json, re

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

fixes = 0

for i, q in enumerate(data):
    t = q['text'].strip()
    a = q['author'].strip()
    changed = False

    # === 1. Евангельские ссылки ===
    # "текст. Евангелие от Матфея, XI:12" + author="Библия"
    m = re.search(
        r'\.\s*(Евангелие\s+от\s+[а-яёА-ЯЁ]+\s*,\s*[XVICLxivcl\d\s]+:\s*\d+(?:\s*[–-]\s*\d+)?)',
        t
    )
    if m and a == 'Библия':
        ref = m.group(1).strip()
        t = t[:m.start()].strip().rstrip('.') + '.'
        a = f'Библия. {ref}'
        changed = True
        print(f'  ✅ [{i}] Евангелие → author: "{a}"')

    # === 2. Разрывы строк в именах (НЕ "Афоризмы") ===
    old_a = a
    a_clean = a.replace('\r\n', ' ').replace('\n', ' ').replace('\r', ' ')
    a_clean = re.sub(r'\s+', ' ', a_clean).strip()
    # Меняем только если автор не начинается с "Афоризм" и реально изменился
    if not old_a.startswith('Афоризм') and a_clean != old_a:
        a = a_clean
        changed = True
        print(f'  ✅ [{i}] Разрыв: "{old_a}" → "{a}"')

    # === 3. Дубль автора в конце текста ===
    if a and len(a) > 2:
        a_plain = a.rstrip('.')
        # Ищем ". Имя. Пояснение (3+ слова или ключевые слова)"
        pat = r'\.\s*' + re.escape(a_plain) + r'\.\s+(.+)$'
        m2 = re.search(pat, t)
        if m2:
            explanation = m2.group(1)
            words = explanation.split()
            # Чистим только если пояснение явно избыточно
            if len(words) >= 3 or any(kw in explanation.lower() for kw in 
                ['специалист', 'психолог', 'известный', 'доктор', 'философ', 'писатель', 'поэт', 
                 'учёный', 'учитель', 'профессор', 'мастер', 'основатель', 'создатель', 'автор']):
                t = t[:m2.start()].strip().rstrip('.') + '.'
                changed = True
                print(f'  ✅ [{i}] Дубль автора: убрано "{explanation[:60]}..."')

    if changed:
        fixes += 1

    q['text'] = t
    q['author'] = a

print(f'\n{"="*50}')
print(f'Исправлено: {fixes}')

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f'Сохранено. Всего цитат: {len(data)}')