import json, re

with open('D:/Projects/theosophia-site/static/data/quotes.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

removed = []
fixed = []

# 1. Удаляем мусорные короткие записи (только имя автора, без цитаты)
garbage_titles = [
    'абдул-баха', 'ральф эмерсон', 'экхарт, плотин', 'бхагават гита',
    'зехария ситчин', 'элизабет хейч', 'в. хэнкок', 'ветхий завет',
    'христианство', 'л.н. толстой,', 'бальзак о.', 'вишну пурана',
    'шлегель, ф.', 'текст цитаты', 'г. хэнкок,'
]

new_data = []
for i, q in enumerate(data):
    text = q['text'].strip()
    # Удаляем если текст совпадает с мусорным заголовком
    if text.lower() in garbage_titles:
        removed.append((i, text))
        continue
    # Удаляем если текст — просто короткая строка, похожая на имя
    if len(text) < 20 and not text.startswith(('«', '"', '—', '-')) and not text.endswith(('?', '!', '…', '...')):
        # Проверяем, не цитата ли это (есть ли глагол, предлог и т.д.)
        has_verb = any(word in text.lower() for word in ['—', 'это', 'не', 'как', 'что', 'кто', 'где'])
        if not has_verb and ',' not in text and len(text.split()) <= 3:
            removed.append((i, text))
            continue
    
    new_data.append(q)

data = new_data

# 2. Ищем авторов, приклеенных к тексту
# Паттерн: текст заканчивается на ". Имя Фамилия" или "... Имя"
authors_to_extract = {
    'андрей фурсов', 'будда гаутама', 'хафиз', 'шри чинмой', 'руми',
    'гераклит', 'харуки мураками', 'ошо', 'чинь-юань', 'бабаджи'
}

for i, q in enumerate(data):
    text = q['text']
    author = q.get('author', '').strip()
    
    # Проверяем, не заканчивается ли текст на известное имя
    for known in authors_to_extract:
        # Паттерны: "текст. Имя", "текст... Имя", "текст — Имя"
        endings = ['. ' + known, '... ' + known, '… ' + known, '— ' + known, '—' + known]
        for ending in endings:
            if text.lower().endswith(ending.lower()) and not author:
                # Отделяем автора
                cut_pos = text.rfind(ending[:2])  # позиция разделителя
                if cut_pos > 0:
                    new_text = text[:cut_pos].strip().rstrip('.')
                    if new_text:
                        data[i]['text'] = new_text + '.'
                        data[i]['author'] = known.title()
                        fixed.append((i, known))
                        break
        if data[i]['author']:
            break

print('Удалено мусора: ' + str(len(removed)))
for i, t in removed:
    print('  [' + str(i) + '] "' + t + '"')

print('\nИсправлено авторов: ' + str(len(fixed)))
for i, a in fixed:
    print('  [' + str(i) + '] → автор: "' + a + '"')

# Сохраняем
with open('D:/Projects/theosophia-site/static/data/quotes.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print('\nИтого в quotes.json: ' + str(len(data)) + ' цитат')