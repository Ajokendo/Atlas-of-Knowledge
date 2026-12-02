#!/usr/bin/env python3
"""Фотогалереи в главах химии (02.12.2026). Вход: /mnt/user-data/uploads/Downloads/atlas_ch_<i>.img (Commons)."""
import os,html
from PIL import Image
from urllib.parse import quote
ROOT='/home/claude/atlas-of-knowledge/chemistry/'
SRC='/mnt/user-data/uploads/Downloads/atlas_gx_%d.img'
D=[
(7,'chemical-formulae','periodic-table-classroom','Таблица Менделеева в кабинете химии','A periodic table in a chemistry classroom','Символы элементов в таблице — основа химических формул','Element symbols in the periodic table are the basis of chemical formulae','Solomon203','CC BY-SA 4.0','SSSH Chemistry Classroom wooden door and periodic table 20251108.jpg'),
]
CSS='<style>.sp-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}.sp-card{margin:0;background:#fff;border:1px solid #d9ddd4;min-width:0}.sp-card img{display:block;width:100%;height:170px;object-fit:cover}.sp-card figcaption{padding:9px 11px 11px;font-size:12.5px;line-height:1.5}.sp-card small{display:block;margin-top:4px;color:#66666b;font-size:11.5px}.sp-card a{color:#2f6f5d}html[lang="en"] .sp-card .ru,html:not([lang="en"]) .sp-card .en{display:none}</style>'
E_=lambda s:html.escape(s,quote=False)
cards={};reg=[]
os.makedirs(ROOT+'images/photos',exist_ok=True)
for i,ch,slug,ru,en,nr,ne,au,lic,fn in D:
    p=SRC%i
    if not os.path.exists(p): print('нет файла',i,slug);continue
    im=Image.open(p).convert('RGB');im.thumbnail((1400,1400))
    out=ROOT+f'images/photos/{slug}.jpg'
    for q in (82,76,70,64,58):
        im.save(out,quality=q,optimize=True,progressive=True)
        if os.path.getsize(out)<=320000:break
    w,h=im.size
    url='https://commons.wikimedia.org/wiki/'+quote('File:'+fn.replace(' ','_'),safe=":_(),.-!'")
    c=(f'<figure class="sp-card"><img src="../images/photos/{slug}.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E_(ru)} / {E_(en)}"><figcaption><b><span class="ru">{E_(ru)}</span><span class="en">{E_(en)}</span></b><small>'
       f'<span class="ru">{E_(nr)} · Фото: {E_(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span>'
       f'<span class="en">{E_(ne)} · Photo: {E_(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span></small></figcaption></figure>')
    cards.setdefault(ch,[]).append(c)
    reg.append(f'| `chemistry/images/photos/{slug}.jpg` | {en} | {au} | {lic} | {url} |')
for ch,L in cards.items():
    p=ROOT+f'chapters/{ch}.html';t=open(p,encoding='utf-8').read()
    if 'sp-gallery' in t: print('уже есть',ch);continue
    k=t.rindex('</main>')
    sec=(f'{CSS}<section class="section"><p class="eyebrow">PHOTO</p><h2><span class="ru">Фото</span><span class="en">Photos</span></h2>'
         f'<p><span class="ru">Настоящие фотографии из Wikimedia Commons: подпись называет автора и лицензию.</span><span class="en">Real photographs from Wikimedia Commons; each caption names the author and the licence.</span></p>'
         f'<div class="sp-gallery">{"".join(L)}</div></section>\n')
    open(p,'w',encoding='utf-8').write(t[:k]+sec+t[k:]);print('галерея',ch,len(L))
if reg:
    open(ROOT+'IMAGE_SOURCES.md','a',encoding='utf-8').write('\n\n## Ещё фото химии (02.12.2026)\nWikimedia Commons, свободные лицензии; сжаты до ≤1400 px.\n\n| Файл | Что | Автор | Лицензия | Источник |\n|---|---|---|---|---|\n'+'\n'.join(reg)+'\n')
