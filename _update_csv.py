import json
p = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты\01. txt формат\ВСЕ_ЦИТАТЫ.csv'
with open('static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
with open(p, 'w', encoding='utf-8-sig') as f:
    f.write('"N","Avtor","Text","Primechanie"\n')
    for i, q in enumerate(data, 1):
        a = q['author'].replace('"', '""') if q['author'] else ''
        t = q['text'].replace('"', '""')
        f.write(f'"{i}","{a}","{t}",""\n')
print(f'CSV obnovlen: {len(data)} strok')