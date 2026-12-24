import json, re

# Читаем старый файл (из гита) для сравнения
import subprocess
result = subprocess.run(['git', 'show', 'HEAD:static/data/quotes.json'], capture_output=True, text=True)
old_data = json.loads(result.stdout)

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    new_data = json.load(f)

changes = 0
for i, (old_q, new_q) in enumerate(zip(old_data, new_data)):
    old_t = old_q['text'].strip()
    new_t = new_q['text'].strip()
    old_a = old_q['author'].strip()
    new_a = new_q['author'].strip()
    
    if old_t != new_t or old_a != new_a:
        changes += 1
        print(f'[{i}]')
        if old_t != new_t:
            print(f'  ТЕКСТ БЫЛ:  {old_t[:120]}')
            print(f'  ТЕКСТ СТАЛ: {new_t[:120]}')
        if old_a != new_a:
            print(f'  АВТОР БЫЛ:  {old_a}')
            print(f'  АВТОР СТАЛ: {new_a}')
        print()

print(f'Всего изменений: {changes}')