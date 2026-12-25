import json

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for q in data:
    if 'Когда ты знаешь себя, твое ощущение' in q['text']:
        q['text'] = 'Когда ты знаешь себя, твое ощущение "Я" исчезает, и ты постигаешь, что ты и Бог это одно и то же.'
        q['author'] = 'Ибн Араби, Суфийская традиция'
        print('Ispravleno')
        break

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print('Sohraneno')