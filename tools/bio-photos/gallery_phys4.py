#!/usr/bin/env python3
"""Фотогалереи в главах физики (02.12.2026). Вход: /mnt/user-data/uploads/Downloads/atlas_ph_<k>.img (Commons)."""
import os, glob, html
from PIL import Image
from urllib.parse import quote
ROOT = '/home/claude/atlas-of-knowledge/physics/'
# k, глава, slug, ru, en, подпись ru, подпись en, автор, лицензия, файл на Commons
SRC = '/mnt/user-data/uploads/Downloads/atlas_ph4_%d.img'
D = [
(2,50,'steam-cylinder','Цилиндр паровоза','The cylinder of a steam locomotive','Пар расширяется и толкает поршень: часть тепла превращается в работу, остальная уходит в окружающую среду','Steam expands and pushes the piston: part of the heat becomes work, the rest is released to the surroundings','韋駄天狗','CC BY-SA 3.0','Cylinder of Steam locomotive.JPG'),
(0,51,'soap-bubble-film','Мыльный пузырь','A soap bubble','Свет, отражённый от двух сторон тонкой плёнки, интерферирует: толщина плёнки определяет цвет','Light reflected from both sides of a thin film interferes: the film thickness sets the colour','Pksois23','CC BY-SA 4.0','Thin Film Interference Soap Bubble.jpg'),
(1,51,'cd-diffraction','Компакт-диск как дифракционная решётка','A compact disc as a diffraction grating','Бороздки диска разлагают белый свет в спектр','The grooves of the disc split white light into a spectrum','OlPr','CC BY-SA 3.0','CD AsDiffractionGrating.jpg'),
(3,52,'electron-microscope','Электронный микроскоп','A scanning electron microscope','Электроны ведут себя как волны, поэтому их длина волны позволяет видеть детали, недоступные обычному свету','Electrons behave as waves, and their short wavelength reveals details light cannot','Gannu03','CC BY-SA 4.0','Scanning Electron Microscope 01.jpg'),
]
CSS = ('<style>.sp-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}'
       '.sp-card{margin:0;background:#fff;border:1px solid #deded9;min-width:0}.sp-card img{display:block;width:100%;height:170px;object-fit:cover}'
       '.sp-card figcaption{padding:9px 11px 11px;font-size:12.5px;line-height:1.5;color:#57575a}.sp-card small{display:block;margin-top:4px;color:#66666b;font-size:11.5px}'
       '.sp-card a{color:#2f6f5d}</style>')
E_ = lambda s: html.escape(s, quote=False)
cards = {}; reg = []
os.makedirs(ROOT + 'images/photos', exist_ok=True)
for k, ch, slug, ru, en, nr, ne, au, lic, fn in D:
    p = SRC % k
    if not os.path.exists(p):
        print('нет файла', k, slug); continue
    im = Image.open(p).convert('RGB'); im.thumbnail((1400, 1400))
    out = ROOT + f'images/photos/{slug}.jpg'
    for q in (82, 76, 70, 64, 58):
        im.save(out, quality=q, optimize=True, progressive=True)
        if os.path.getsize(out) <= 320000: break
    w, h = im.size
    url = 'https://commons.wikimedia.org/wiki/' + quote('File:' + fn.replace(' ', '_'), safe=":_(),.-!'")
    c = (f'<figure class="sp-card"><img src="../images/photos/{slug}.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E_(ru)} / {E_(en)}"><figcaption>'
         f'<b><span data-l="ru">{E_(ru)}</span><span data-l="en">{E_(en)}</span></b><small>'
         f'<span data-l="ru">{E_(nr)} · Фото: {E_(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span>'
         f'<span data-l="en">{E_(ne)} · Photo: {E_(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span></small></figcaption></figure>')
    cards.setdefault(ch, []).append(c)
    reg.append(f'| {ch} | `physics/images/photos/{slug}.jpg` | {en} | {au} | {lic} | {url} |')
for ch, L in sorted(cards.items()):
    p = glob.glob(ROOT + f'chapters/{ch:02d}-*.html')[0]
    t = open(p, encoding='utf-8').read()
    if 'sp-gallery' in t: print('уже есть', ch); continue
    k = t.index('<section class="section" id="sources"')
    sec = (f'{CSS}<section class="section" id="photos"><h2><span data-l="ru">Фото</span><span data-l="en">Photos</span></h2>'
           f'<p><span data-l="ru">Настоящие фотографии из Wikimedia Commons: подпись называет автора и лицензию.</span><span data-l="en">Real photographs from Wikimedia Commons; each caption names the author and the licence.</span></p>'
           f'<div class="sp-gallery">{"".join(L)}</div></section>\n')
    open(p, 'w', encoding='utf-8').write(t[:k] + sec + t[k:]); print('галерея', ch, len(L))
if reg:
    open(ROOT + 'IMAGE_SOURCES.md', 'a', encoding='utf-8').write(
        '\n\n## Фото глав 50–52 физики (03.12.2026)\nWikimedia Commons, свободные лицензии; сжаты до ≤1400 px. Главы 50–52: иллюстрации явлений, кыргызстанских кадров с нужными свойствами не найдено.\n\n| Глава | Файл | Что | Автор | Лицензия | Источник |\n|---|---|---|---|---|---|\n' + '\n'.join(reg) + '\n')
