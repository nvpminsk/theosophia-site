import json, re

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

fixes = 0
skipped = 0

for i, q in enumerate(data):
    t = q['text'].strip()
    a = q['author'].strip()
    original_t = t
    original_a = a
    changed = False

    # --- 1. Разрывы строк в author ---
    a_clean = a.replace('\n', ' ').replace('\r', ' ')
    a_clean = re.sub(r'\s+', ' ', a_clean).strip()
    if a != a_clean:
        a = a_clean
        changed = True

    # --- 2. Евангельские ссылки: "текст. Евангелие от Матфея, XI:12" + author="Библия" ---
    # Ищем паттерн: точка, пробел, "Евангелие от ...", номер главы:стиха
    m = re.search(
        r'\.\s*(Евангелие\s+от\s+[а-яёА-ЯЁ]+\s*,\s*[XVICLxivcl\d]+:\s*\d+(?:[–-]\s*\d+)?)',
        t
    )
    if m and a == 'Библия':
        ref = m.group(1).strip()
        # Текст цитаты: всё до ссылки
        t = t[:m.start()].strip().rstrip('.') + '.'
        a = f'Библия. {ref}'
        changed = True
        print(f'  ✅ [{i}] Евангелие: "{original_t[:70]}..."')
        print(f'       → текст: "{t[:70]}..." | автор: "{a}"')

    # --- 3. Дубль автора в конце текста ---
    # Пример: "текст. Брайан Трейси. Известный специалист по психологии успеха" + author="Брайан Трейси"
    if a and len(a) > 3:
        a_plain = a.strip().rstrip('.')
        # Ищем: имя автора в конце текста, за которым идёт точка и/или пояснение
        # Паттерн: текст заканчивается на ". Имя. Пояснение" или ". Имя"
        # Проверяем: текст содержит "a_plain. " в самом конце
        patterns = [
            # ". Автор. Пояснение" в конце текста
            r'\.\s*' + re.escape(a_plain) + r'\.\s*[А-ЯA-Z].*$',
            # ". Автор" в самом конце текста (без точки после)
            r'\.\s*' + re.escape(a_plain) + r'\s*$',
            # "Автор:" в начале — НЕ трогаем
        ]
        for pat in patterns:
            m2 = re.search(pat, t)
            if m2:
                # Убираем из текста всё, начиная с конца последнего предложения, где упомянут автор
                # Находим позицию ". Автор"
                dot_pos = t.rfind('. ')
                if dot_pos > 0:
                    after_dot = t[dot_pos+2:]
                    if after_dot.startswith(a_plain):
                        t = t[:dot_pos+1]
                        changed = True
                        print(f'  ✅ [{i}] Дубль автора: "{original_t[:80]}..."')
                        print(f'       → текст: "{t[:80]}..."')
                break

    # --- 4. Ссылка в скобках в конце текста совпадает с author ---
    # Пример: "текст. (Брихадараньяка Упанишада IV.4.5)" + author="Брихадараньяка Упанишада"
    if a and len(a) > 5:
        # Ищем ссылку в скобках в конце: "(Название книга:стих)" или "(Название)"
        m3 = re.search(r'\s*\((' + re.escape(a) + r'[^)]*)\)\s*$', t)
        if m3:
            # Убираем скобки из текста
            t = t[:m3.start()].strip().rstrip('.') + '.'
            changed = True
            print(f'  ✅ [{i}] Ссылка в скобках: "{original_t[:80]}..."')
            print(f'       → текст: "{t[:80]}..." | автор: "{a}"')

    q['text'] = t
    q['author'] = a
    if changed:
        fixes += 1

print(f'\n{"="*60}')
print(f'Исправлено: {fixes}')
print(f'Пропущено (спорные): {skipped}')

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f'Файл сохранён. Всего цитат: {len(data)}')