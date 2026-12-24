import json, zipfile, xml.etree.ElementTree as ET, re, os

def extract_paragraphs(path):
    z = zipfile.ZipFile(path)
    xml_content = z.read('word/document.xml')
    root = ET.fromstring(xml_content)
    p_list = []
    for p in root.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
        texts = []
        for t in p.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'):
            if t.text:
                texts.append(t.text)
        t = ''.join(texts).strip()
        if t:
            p_list.append(t)
    return p_list

base = r'D:\03. Информация\Николай Панчишин\02. Материалы по темам\Шаблоны, рабочие файлы\Цитаты'

# Файл-источник для сайта
pars = extract_paragraphs(os.path.join(base, 'Цитаты. Морально-этические (для сайта).docx'))
print(f'Параграфов: {len(pars)}')

# Проанализируем структуру: найдём все случаи с '—' и посмотрим на соседние параграфы
print('\n--- Структура файла (первые и последние 50) ---')
for i, p in enumerate(pars[:50]):
    print(f'  [{i:3d}] {"..." if len(p)>100 else ""}{p[:100]}')

print(f'\n  ... (пропуск) ...\n')

for i, p in enumerate(pars[-50:], len(pars)-50):
    print(f'  [{i:3d}] {"..." if len(p)>100 else ""}{p[:100]}')