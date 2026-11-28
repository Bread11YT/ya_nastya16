# Уменьшает фото съёмок для сайта. Запуск в папке сайта (рядом с index.html):
#   pip install pillow
#   python optimize.py
# Оригиналы сохраняются в папку originals_backup (она не попадает в GitHub),
# в папках съёмок остаются уменьшенные копии с теми же именами.
# Затем обновляется photos.json. Скрипт можно запускать повторно.
import json, os, re, shutil
from PIL import Image, ImageOps

FOLDERS = ['underground', 'golden-hour']      # новые съёмки добавляйте сюда
MAX_SIDE = 1800                # длинная сторона, px
QUALITY = 82
EXT = ('.jpg', '.jpeg', '.png', '.webp')
nat = lambda x: [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', x)]

for folder in FOLDERS:
    if not os.path.isdir(folder):
        continue
    backup = os.path.join('originals_backup', folder)
    os.makedirs(backup, exist_ok=True)
    files = sorted((f for f in os.listdir(folder) if f.lower().endswith(EXT)), key=nat)
    for name in files:
        dst = os.path.join(folder, name)
        src = os.path.join(backup, name)
        if not os.path.exists(src):
            shutil.copy2(dst, src)
        im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
        im.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
        if name.lower().endswith('.png'):
            im.save(dst, optimize=True)
        elif name.lower().endswith('.webp'):
            im.save(dst, quality=QUALITY)
        else:
            im.save(dst, quality=QUALITY, optimize=True, progressive=True)
        print(f'{dst}: {os.path.getsize(src)//1024} КБ -> {os.path.getsize(dst)//1024} КБ')
    json.dump(files, open(os.path.join(folder, 'photos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

ignore = '.gitignore'
lines = open(ignore, encoding='utf-8').read().splitlines() if os.path.exists(ignore) else []
if 'originals_backup/' not in lines:
    open(ignore, 'a', encoding='utf-8').write('originals_backup/\n')
print('Готово. Закоммитьте и отправьте изменения (Commit, Push).')
