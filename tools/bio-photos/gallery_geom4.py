#!/usr/bin/env python3
"""Астрономия: блок «Фото» (02.12.2026). Вход: /mnt/user-data/uploads/Downloads/atlas_as_<i>.img (Wikimedia Commons, миниатюра 1600 px).
Пишет tools/geometry-gen/photos/NN.html, сжатые jpg в geometry/images/photos/, реестр astronomy/IMAGE_SOURCES.md."""
import os, html, glob
from PIL import Image
from urllib.parse import quote
ROOT='/home/claude/atlas-of-knowledge/geometry/'
PH='/home/claude/atlas-of-knowledge/tools/geometry-gen/photos/'
SRC='/mnt/user-data/uploads/Downloads/atlas_gn_%d.img'
E_=lambda s: html.escape(s, quote=False)
PD=('общественное достояние','public domain')
# i, глава, slug, ru, en, подпись ru, подпись en, автор, лицензия (str | PD), файл на Commons
D=[
(2,17,'gps-receiver','Спутниковый навигатор','A satellite navigation receiver','Навигатор показывает положение точки парой координат — так работает метод координат на реальной Земле','A receiver gives a point’s position as a pair of coordinates — the coordinate method on the real Earth','Lomrjyo','CC BY-SA 4.0','Garmin GPSMAP 65s.jpg'),
(3,17,'chessboard-garden','Большая шахматная доска','A large garden chessboard','Клетка доски задаётся буквой и цифрой — это координаты на плоскости','A square on the board is named by a letter and a number — coordinates on a plane','Peter Broster','CC0','Chessboard Portmeirion.jpg'),
(1,27,'old-globe','Старинный глобус (около 1860 г.)','An old globe (about 1860)','Сфера: меридианы и параллели — это окружности, а кратчайший путь идёт по дуге большого круга','A sphere: meridians and parallels are circles, and the shortest route follows an arc of a great circle','C. Abel-Klinger (Нюрнберг / Nuremberg)','CC BY 4.0','Globe, terrestrial (AM 1991.234-1).jpg'),
]
CSS=('<style>.sp-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}.sp-card{margin:0;background:#fff;border:1px solid #deded9;min-width:0}.sp-card img{display:block;width:100%;height:170px;object-fit:cover}.sp-card figcaption{padding:9px 11px 11px;font-size:12.5px;line-height:1.5;color:#57575a}.sp-card small{display:block;margin-top:4px;color:#66666b;font-size:11.5px}.sp-card a{color:#2f6f5d}</style>')
os.makedirs(ROOT+'images/photos',exist_ok=True); os.makedirs(PH,exist_ok=True)
cards={}; reg=[]
for i,ch,slug,ru,en,nr,ne,au,lic,fn in D:
    p=SRC%i
    if not os.path.exists(p): print('нет файла',i,slug); continue
    im=Image.open(p).convert('RGB'); im.thumbnail((1400,1400))
    out=ROOT+f'images/photos/{slug}.jpg'
    for q in (82,76,70,64,58,50):
        im.save(out,quality=q,optimize=True,progressive=True)
        if os.path.getsize(out)<=320000: break
    w,h=im.size
    lr,le=(lic if isinstance(lic,tuple) else (lic,lic))
    url='https://commons.wikimedia.org/wiki/'+quote('File:'+fn.replace(' ','_'),safe=":_(),.-!'")
    c=(f'<figure class="sp-card"><img src="../images/photos/{slug}.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E_(ru)} / {E_(en)}"><figcaption>'
       f'<b><span data-l="ru">{E_(ru)}</span><span data-l="en">{E_(en)}</span></b><small>'
       f'<span data-l="ru">{E_(nr)} · Фото: {E_(au)}, {lr}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span>'
       f'<span data-l="en">{E_(ne)} · Photo: {E_(au)}, {le}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span></small></figcaption></figure>')
    cards.setdefault(ch,[]).append(c)
    reg.append(f'| {ch} | `geometry/images/photos/{slug}.jpg` | {en} | {au} | {le} | {url} |')
for ch,Lc in sorted(cards.items()):
    open(PH+f'{ch:02d}.html','w',encoding='utf-8').write(CSS+'<section class="section" id="photos"><h2><span data-l="ru">Фото</span><span data-l="en">Photos</span></h2><p><span data-l="ru">Настоящие фотографии из Wikimedia Commons: подпись называет автора и лицензию.</span><span data-l="en">Real photographs from Wikimedia Commons; each caption names the author and the licence.</span></p><div class="sp-gallery">'+''.join(Lc)+'</div></section>')
hdr='# Источники изображений: астрономия\n\nСхемы и модели — свои (SVG), CC BY 4.0. Фотографии — Wikimedia Commons, только CC0 / общественное достояние / CC BY / CC BY-SA; указаны автор и лицензия. Миниатюры 1600 px сжаты до ≤ 320 КБ.\n\n| Глава | Файл | Что | Автор | Лицензия | Страница |\n|---|---|---|---|---|---|\n'
open(ROOT+'IMAGE_SOURCES.md','a',encoding='utf-8').write('\n\n## Ещё фото (02.12.2026)\n\n| Глава | Файл | Что | Автор | Лицензия | Страница |\n|---|---|---|---|---|---|\n'+'\n'.join(reg)+'\n')
print(len(reg),'фото;',len(cards),'глав')
