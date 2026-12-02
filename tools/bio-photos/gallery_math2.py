#!/usr/bin/env python3
"""Фотогалереи в главах физики (02.12.2026). Вход: /mnt/user-data/uploads/Downloads/atlas_ph_<k>.img (Commons)."""
import os, glob, html
from PIL import Image
from urllib.parse import quote
ROOT = '/home/claude/atlas-of-knowledge/math/'
SRC = '/mnt/user-data/uploads/Downloads/atlas_mt_%d.img'
# k, глава, slug, ru, en, подпись ru, подпись en, автор, лицензия, файл на Commons
D = [
(300,9,'alamedin-railway','Рельсы на станции Аламедин (Бишкек)','Rails at Alamedin station (Bishkek)','Рельсы — параллельные прямые: они никогда не пересекаются','Rails are parallel lines: they never meet','Nikolai Bulykin','CC BY-SA 4.0','Бишкек, станция Аламедин.jpg'),
(301,9,'tunduk','Тюндюк — «глаз юрты»','The tündük, the “eye of the yurt”','Спицы-лучи расходятся из одной точки под равными углами','Spokes radiate from one point at equal angles','Ataian','CC BY-SA 4.0','The Tündük.jpg'),
(302,32,'shyrdak','Шырдак на полу кыргызского дома','A shyrdak on the floor of a Kyrgyz home','В узоре — ромбы, треугольники и параллелограммы (Кызыл-Джар, Джалал-Абадская область)','The pattern is made of rhombi, triangles and parallelograms (Kyzyl-Jar, Jalal-Abad region)','Firespeaker','CC BY-SA 3.0','Shyrdak on floor.jpg'),
(303,38,'land-survey-kyrgyzstan','Геодезист в кыргызском селе','A land surveyor in a Kyrgyz village','Прибор измеряет углы и расстояния: по ним теоремы синусов и косинусов находят недоступные длины','The instrument measures angles and distances; the laws of sines and cosines give lengths that cannot be measured directly','Staff Sgt. Clay Lancaster, U.S. Air Force','Public domain','A U.S. Airman uses a Trimble DR200 instrument to perform a land survey during a theater security cooperation (TSC) engagement near the village of Jeny Jehr, Kyrgyzstan, Aug. 5, 2012 120805-F-JO436-563.jpg'),
(304,73,'dice','Игральные кости','Dice','Шесть равновозможных исходов: случайная величина «число очков»','Six equally likely outcomes: the random variable “number of pips”','Diacritica','CC BY-SA 3.0','6sided dice.jpg'),
]
CSS = ('<style>.sp-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}'
       '.sp-card{margin:0;background:#fff;border:1px solid #deded9;min-width:0}.sp-card img{display:block;width:100%;height:170px;object-fit:cover}'
       '.sp-card figcaption{padding:9px 11px 11px;font-size:12.5px;line-height:1.5;color:#57575a}.sp-card small{display:block;margin-top:4px;color:#66666b;font-size:11.5px}'
       '.sp-card a{color:#2f6f5d}</style>')
E_ = lambda s: html.escape(s, quote=False)
cards = {}; reg = []
os.makedirs(ROOT + 'images/photos', exist_ok=True)
for k, ch, slug, ru, en, nr, ne, au, lic, fn in D:
    p = ('/mnt/user-data/uploads/Downloads/atlas_mt4_%d.img'%(k-300)) if k>=300 else (SRC % k) if k<100 else ('/mnt/user-data/uploads/Downloads/atlas_mt2_%d.img' % (k-100) if k<200 else '/mnt/user-data/uploads/Downloads/atlas_mt3_%d.img' % (k-200))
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
    reg.append(f'| {ch} | `math/images/photos/{slug}.jpg` | {en} | {au} | {lic} | {url} |')
for ch, L in sorted(cards.items()):
    p = glob.glob(ROOT + f'chapters/{ch:02d}-*.html')[0]
    t = open(p, encoding='utf-8').read()
    if 'sp-gallery' in t: print('уже есть', ch); continue
    k = t.index('<section class="section" id="sources"')
    sec = (f'{CSS}<section class="section" id="photos"><h2><span data-l="ru">Фото</span><span data-l="en">Photos</span></h2>'
           f'<p><span data-l="ru">Настоящие фотографии из Wikimedia Commons: подпись называет автора и лицензию.</span><span data-l="en">Real photographs from Wikimedia Commons; each caption names the author and the licence.</span></p>'
           f'<div class="sp-gallery">{"".join(L)}</div></section>\n')
    open(p, 'w', encoding='utf-8').write(t[:k] + sec + t[k:]); print('галерея', ch, len(L))
    open(ROOT + f'../tools/math-gen/photos/{ch:02d}.html', 'w', encoding='utf-8').write(sec)  # чтобы блок не пропадал при пересборке главы (gen.py его подставляет)
if reg:
    open(ROOT + 'IMAGE_SOURCES.md', 'a', encoding='utf-8').write(
        '\n\n## Фото глав математики (02.12.2026)\nWikimedia Commons, свободные лицензии; сжаты до ≤1400 px. Кыргызстанские кадры: гл. 9, 32, 38.\n\n| Глава | Файл | Что | Автор | Лицензия | Источник |\n|---|---|---|---|---|---|\n' + '\n'.join(reg) + '\n')
