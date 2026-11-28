# Запустите в папке сайта: python make_list.py
# Создаёт photos.json в каждой папке съёмок (список фото по алфавиту).
import json, os
EXT = ('.jpg', '.jpeg', '.png', '.webp')
for folder in ['underground']:
    if not os.path.isdir(folder):
        continue
    files = sorted(f for f in os.listdir(folder) if f.lower().endswith(EXT))
    json.dump(files, open(os.path.join(folder, 'photos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(folder, len(files), 'фото')
