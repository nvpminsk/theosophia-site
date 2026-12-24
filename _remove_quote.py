import json

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

to_remove = 'Мужчина обслуживает душу женщины, женщина обслуживает тело мужчины'

new_data = []
removed = False
for q in data:
    if to_remove in q['text']:
        print('Удалено: ' + q['text'][:80])
        removed = True
    else:
        new_data.append(q)

if removed:
    with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
        json.dump(new_data, f, ensure_ascii=False, indent=2)
    print('Удалено. Теперь в JSON: ' + str(len(new_data)) + ' цитат')
else:
    print('Цитата не найдена')