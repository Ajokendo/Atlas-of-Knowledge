#!/usr/bin/env python3
"""Астрономия: блок «Фото» (02.12.2026). Вход: /mnt/user-data/uploads/Downloads/atlas_as_<i>.img (Wikimedia Commons, миниатюра 1600 px).
Пишет tools/geometry-gen/photos/NN.html, сжатые jpg в geometry/images/photos/, реестр astronomy/IMAGE_SOURCES.md."""
import os, html, glob
from PIL import Image
from urllib.parse import quote
ROOT='/home/claude/atlas-of-knowledge/geometry/'
PH='/home/claude/atlas-of-knowledge/tools/geometry-gen/photos/'
SRC='/mnt/user-data/uploads/Downloads/atlas_gm_%d.img'
E_=lambda s: html.escape(s, quote=False)
PD=('общественное достояние','public domain')
# i, глава, slug, ru, en, подпись ru, подпись en, автор, лицензия (str | PD), файл на Commons
D=[
(0,3,'theodolite','Теодолит','A theodolite','Прибор измеряет углы: из двух углов и базы геодезисты находят третий угол и расстояния','The instrument measures angles: from two angles and a baseline surveyors find the third angle and distances','User:geni','CC BY-SA 4.0','3foottheodoliteramsden.jpg'),
(1,9,'drawing-instruments','Циркули и карандаши в футляре','Compasses and pencils in a case','Циркуль и линейка — единственные инструменты классических построений','The compass and straightedge are the only tools of classical constructions','Wellcome Collection','CC BY 4.0','Drawing instruments (compasses, pencils) inside a case; Wellcome L0022248.jpg'),
(2,10,'mt-hood-reflection','Гора и её отражение','A mountain and its reflection','Осевая симметрия: отражение в воде — зеркальный образ горы относительно линии берега','Reflection in an axis: the water shows the mirror image of the mountain in the shore line','Ethan Conley','CC0','Mt Hood Symmetry (180395227).jpeg'),
(3,11,'honeycomb','Пчелиные соты','A honeycomb','Правильные шестиугольники заполняют плоскость без щелей и экономят воск','Regular hexagons fill the plane with no gaps and save wax','Richard Bartz, Munich Makro Freak & Beemaster Hubert Seibring','CC BY-SA 2.5','Apis mellifera carnica worker honeycomb 3.jpg'),
(4,26,'satellite-dish','Параболическая антенна','A parabolic dish antenna','Парабола собирает параллельные лучи в одном фокусе','A parabola gathers parallel rays at one focus','Richard Bartz, Munich aka Makro Freak','CC BY-SA 2.5','Erdfunkstelle Raisting 2.jpg'),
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
