import os, re, json

base = r'D:\Projects\theosophia-site\content\posts\drevnie-tsivilizatsii'
json_path = 'D:/Projects/theosophia-site/static/data/quotes.json'

# Загружаем quotes для справки
with open(json_path, 'r', encoding='utf-8') as f:
    quotes = json.load(f)

articles = []
for root, dirs, files in os.walk(base):
    for f in files:
        if not f.endswith('.md') or f == '_index.md':
            continue
        path = os.path.join(root, f)
        with open(path, 'r', encoding='utf-8') as fh:
            content = fh.read()
        
        # Извлекаем frontmatter
        m = re.search(r'title:\s*"(.+?)"', content)
        title = m.group(1) if m else f.replace('.md', '')
        
        m2 = re.search(r'date:\s*[\'"]?([\d\-]+)', content)
        date_str = m2.group(1) if m2 else 'нет даты'
        
        # Извлекаем tags
        tags_m = re.search(r'tags:\s*\[(.*?)\]', content)
        tags = [t.strip().strip('"') for t in tags_m.group(1).split(',')] if tags_m else []
        
        # Длина текста
        body = re.sub(r'^---.*?---\s*', '', content, flags=re.DOTALL)
        word_count = len(body.strip()) if body.strip() else 0
        char_count = len(body.strip())
        
        # Подраздел
        subdir = os.path.basename(os.path.dirname(root))
        parent_dir = os.path.basename(root)
        
        articles.append({
            'title': title,
            'date': date_str,
            'words': word_count,
            'chars': char_count,
            'tags': tags,
            'subdir': subdir or parent_dir,
            'path': path.replace(base, '')
        })

# Сортируем по длине (от самых больших)
articles.sort(key=lambda x: -x['chars'])

print('Всего статей: ' + str(len(articles)))
print()
print('=== ТОП-15 ПО ОБЪЁМУ (самые фундаментальные) ===')
for i, a in enumerate(articles[:15], 1):
    tags_str = ', '.join(a['tags'][:3]) if a['tags'] else ''
    print(f'{i:2d}. [{a["chars"]:5d} симв.] {a["title"]}')
    print(f'     Раздел: {a["subdir"]} | Теги: {tags_str} | Дата: {a["date"]}')
    print()

print('---')
print('Для справки: всего цитат в quotes.json — ' + str(len(quotes)))