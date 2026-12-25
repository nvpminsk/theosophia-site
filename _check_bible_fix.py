import json
with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
for idx in [234, 238, 240, 241, 242, 243, 1263]:
    if idx < len(data):
        q = data[idx]
        print('[' + str(idx) + ']')
        print('  text: ' + q['text'][:120])
        print('  author: ' + q['author'])
        print()