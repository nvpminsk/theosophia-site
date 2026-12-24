import re, olefile

doc_path = 'D:/_Нейросети/z_Доп. форматы/11_доп. Техническая работа над проектом ГЕЛИОС/00. Входящие идеи/Цитаты. Морально-этические.doc'
txt_path = 'D:/_Нейросети/z_Доп. форматы/11_доп. Техническая работа над проектом ГЕЛИОС/00. Входящие идеи/Цитаты. Морально-этические.txt'

# Read as OLE compound document
ole = olefile.OleFileIO(doc_path)
stream = ole.openstream('WordDocument')
data = stream.read()

# Decode as UTF-16LE, replace junk
text = data.decode('utf-16le', errors='ignore')
text = re.sub(r'[\x00-\x08\x0e-\x1f]', ' ', text)

# Split into lines
lines = text.split('\n')
# Filter meaningful lines
quotes = []
for line in lines:
    s = line.strip()
    if len(s) > 40 and len(s) < 800:
        quotes.append(s)

print(f'Всего строк: {len(lines)}')
print(f'Значимых строк: {len(quotes)}')

# Save as text
with open(txt_path, 'w', encoding='utf-8') as f:
    f.write('\n\n---\n\n'.join(quotes[:300]))

print(f'Сохранено 300 цитат в {txt_path}')
print('Первые 5:')
for q in quotes[:5]:
    print(f'  - {q[:80]}...')