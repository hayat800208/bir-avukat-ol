import os, sys
from PIL import Image, ImageDraw
src = Image.open('icon.png').convert('RGB')
bg = src.getpixel((4, 4))
res = 'android/app/src/main/res'
sizes = {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}
for d, s in sizes.items():
    folder = f'{res}/mipmap-{d}'
    os.makedirs(folder, exist_ok=True)
    sq = src.resize((s, s), Image.NEAREST)
    sq.save(f'{folder}/ic_launcher.png')
    m = Image.new('L', (s*4, s*4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, s*4-1, s*4-1), fill=255)
    m = m.resize((s, s), Image.LANCZOS)
    r = sq.convert('RGBA'); r.putalpha(m)
    r.save(f'{folder}/ic_launcher_round.png')
    # adaptive foreground: 108dp canvas, image in safe zone (~68%)
    fs = int(s * 108 / 48)
    fg = Image.new('RGBA', (fs, fs), (0, 0, 0, 0))
    inner = int(fs * 0.68)
    fg.paste(src.resize((inner, inner), Image.NEAREST), ((fs-inner)//2, (fs-inner)//2))
    fg.save(f'{folder}/ic_launcher_foreground.png')
os.makedirs(f'{res}/values', exist_ok=True)
with open(f'{res}/values/ic_launcher_background.xml', 'w') as f:
    f.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
            f'    <color name="ic_launcher_background">#{bg[0]:02X}{bg[1]:02X}{bg[2]:02X}</color>\n</resources>\n')
print('icons ok, bg', bg)
