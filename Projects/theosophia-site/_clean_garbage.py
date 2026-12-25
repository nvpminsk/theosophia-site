import json, re

# Читаем исходный файл
path = r'D:\_Нейросети\Obsidian\10_md. Техническая работа над проектом ГЕЛИОС\01. Работа над проектом ГЕЛИОС\01_Текущая_работа\remove_duplicates (1).py'

# ... а, это питоновский скрипт, а не файл с данными.

# Читаем quotes.json
with open(r'D:\Projects\theosophia-site\static\data\quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Найдём цитаты, где автор приклеен в тексте.
# Признак: текст содержит имя автора в конце (последнее предложение — короткое имя),
# а author при этом пустой или «Из сохранённого».

# Список известных авторов, которые часто приклеиваются
known_authors = [
    'Альбер Камю', 'Альберт Эйнштейн', 'Анатолий Мариенгоф',
    'Аристотель', 'Бертольд Брехт', 'Борис Пастернак',
    'Брайан Трейси', 'Вашингтон Ирвинг', 'Генри Питер Брум',
    'Генри Форд', 'Григорий Ландау', 'Дени Дидро', 'Джордж Сорос',
    'Дон-Аминадо', 'Зигмунд Фрейд', 'Илья Шевелев',
    'Иоганн Гёте', 'Конфуций', 'Марина Цветаева', 'Марион Вудман',
    'Марк Аврелий', 'Махатма Ганди', 'Миларепа', 'Муджи',
    'Николай Карамзин', 'Оскар Уайльд', 'Плутарх', 'Рамана Махарши',
    'Ромен Роллан', 'Сенека', 'Сергей Н. Лазарев',
    'Сэмюэл Джонсон', 'Уинстон Черчилль', 'Франсуа де Ларошфуко',
    'Фрэнк Уитни', 'Хорхе Луис Борхес', 'Хун Цзычен', 'Цицерон',
    'Чак Норрис', 'Чак Паланик', 'Шакти Гавэйн',
    'Элизабет Хейч', 'Эмерсон'
]

def norm(t):
    t = t.strip().rstrip('.!?')
    t = re.sub(r'\s+', ' ', t).lower()
    return t

removed = []
new_data = []

for q in data:
    text = q['text']
    author = q['author'].strip()
    key = norm(text)
    
    to_remove = False
    
    # Проверяем: есть ли в тексте известное имя и author пустой
    if not author or author == 'Из сохранённого':
        for known in known_authors:
            if text.rstrip().endswith(known) or text.rstrip().endswith(known + '.'):
                # Проверяем, есть ли чистая версия
                clean_key = norm(text[:-(len(known)+1)].strip())
                for other in data:
                    if other['author'].strip() and other['author'].strip() != 'Из сохранённого':
                        if clean_key == norm(other['text']):
                            to_remove = True
                            removed.append((q['text'][:60], known))
                            break
                break
    
    if not to_remove:
        new_data.append(q)

print(f'Udaleno: {len(removed)}')
for t, a in removed[:20]:
    print(f'  {t} → {a}')
if len(removed) > 20:
    print(f'  ... i eshe {len(removed) - 20}')

with open(r'D:\Projects\theosophia-site\static\data\quotes.json', 'w', encoding='utf-8') as f:
    json.dump(new_data, f, ensure_ascii=False, indent=2)

print(f'Bylo: {len(data)}, stalo: {len(new_data)}')