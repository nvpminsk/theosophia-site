import json, os

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 1. Исправляем Маркса
for q in data:
    if 'Время – это капитал работника умственного труда' in q['text']:
        q['author'] = 'Карл Маркс'
        print('Ispravlen Marks')
        break

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# 2. Сохраняем CSV
out = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты\01. txt формат\ВСЕ_ЦИТАТЫ.csv'
with open(out, 'w', encoding='utf-8-sig') as f:
    f.write('"N","Avtor","Text","Primechanie"\n')
    for i, q in enumerate(data, 1):
        a = q['author'].replace('"', '""') if q['author'] else ''
        t = q['text'].replace('"', '""')
        f.write('"' + str(i) + '","' + a + '","' + t + '",""\n')

print('CSV sohranyon: ' + out + ' (' + str(len(data)) + ' citat)')
print('Kolca: N, Avtor, Text, Primechanie')