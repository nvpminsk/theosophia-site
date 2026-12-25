import json

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Удаляем пустой дубль: текст содержит 'Евангелие от Матфея, XVIII:3-4' и автор пустой
new_data = [q for q in data if not (
    'Евангелие от Матфея, XVIII:3-4' in q['text'] and not q['author']
)]

print('Удалено: ' + str(len(data) - len(new_data)))
print('Осталось: ' + str(len(new_data)))

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(new_data, f, ensure_ascii=False, indent=2)