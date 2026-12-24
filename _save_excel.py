import json, os

# Загружаем quotes.json
with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Создаём CSV (открывается Excel)
csv_lines = []
csv_lines.append('"N","Avtor","Text"')
for i, q in enumerate(data, 1):
    author = q['author'].replace('"', '""') if q['author'] else ''
    text = q['text'].replace('"', '""')
    csv_lines.append(f'"{i}","{author}","{text}"')

csv_text = '\n'.join(csv_lines)

out = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты\01. txt формат\ВСЕ_ЦИТАТЫ.csv'
with open(out, 'w', encoding='utf-8-sig') as f:  # utf-8-sig для Excel
    f.write(csv_text)

print('Сохранено: ' + out + ' (' + str(len(data)) + ' цитат)')
print('Открой в Excel: Файл > Открыть > выбери CSV')
print()
print('Или открой блокнотом, скопируй в Word.')

# Покажем статистику
authors = {}
for q in data:
    a = q['author'] if q['author'] else '(без автора)'
    authors[a] = authors.get(a, 0) + 1

print('\nСтатистика по авторам:')
top = sorted(authors.items(), key=lambda x: -x[1])[:20]
for a, c in top:
    print(f'  {a}: {c}')
print(f'\nВсего уникальных авторов: {len(authors)}')