import json, re, csv, io

# Номера строк из CSV для удаления (из списка нейросети)
# CSV строка 1 = первая цитата после заголовка
csv_rows_to_remove = {
    3, 352, 1229, 1230, 1231, 1233, 1234, 1235, 1238, 1239,
    1244, 1246, 1247, 1248, 1249, 1250, 1251, 1252, 1253, 1254,
    1255, 1256, 1257, 1258, 1259, 1260, 1262, 1265, 1266, 1267,
    1269, 1270, 1271, 1272, 1273, 1274, 1277, 1278, 1279, 1280,
    1282, 1283, 1286, 1287, 1288, 1292, 1294, 1296, 1298, 1299,
    1300, 1301, 1302, 1303, 1305, 1306, 1307, 1308, 1309, 1310,
    1311, 1313, 1314, 1315, 1316, 1317, 1318, 1319, 1320, 1321,
    1322, 1324, 1325, 1326, 1327, 1328, 1329, 1330, 1331, 1332,
    1333, 1334
}

# Читаем CSV  
with open('attachments/4cdf21c77f04/ВСЕ_ЦИТАТЫ.csv', 'r', encoding='utf-8-sig') as f:
    reader = csv.reader(f)
    rows = list(reader)

# Заголовок: [N, Avtor, Text, Primechanie]
# rows[0] — заголовок, rows[1] — строка 1 CSV
print(f'Vsego strok v CSV: {len(rows)}')

# Собираем тексты для удаления (нормализованные)
def norm(t):
    t = t.strip().rstrip('.!?...').lower()
    t = re.sub(r'\s+', ' ', t)
    return t

texts_to_remove = set()
for i, row in enumerate(rows):
    if i == 0: continue  # заголовок
    csv_num = int(row[0])
    if csv_num in csv_rows_to_remove:
        text = row[2] if len(row) > 2 else ''
        if text:
            texts_to_remove.add(norm(text))

print(f'Textov dlya udaleniya: {len(texts_to_remove)}')

# Загружаем JSON
with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Удаляем
new_data = []
removed = 0
for q in data:
    key = norm(q['text'])
    if key in texts_to_remove:
        removed += 1
        continue
    new_data.append(q)

print(f'Udalyono: {removed}')
print(f'Bylo: {len(data)}, stalo: {len(new_data)}')

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(new_data, f, ensure_ascii=False, indent=2)

print('Sohraneno.')