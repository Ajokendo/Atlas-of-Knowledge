#!/usr/bin/env python3
"""Кыргызстанские минералы в главу химии «Химические элементы» (02.12.2026). Вход: atlas_min_<i>.img (Commons)."""
import os,html
from PIL import Image
from urllib.parse import quote
ROOT='/home/claude/atlas-of-knowledge/chemistry/'
SRC='/mnt/user-data/uploads/Downloads/atlas_min2_%d.img'
D=[
(0,'kumtor-mine','Золотодобыча: рудник Кумтор','Gold mining: the Kumtor mine','Крупнейшее золоторудное месторождение Кыргызстана, высокогорье Тянь-Шаня','The largest gold deposit of Kyrgyzstan, high in the Tien Shan','Michael Karavanov','CC BY-SA 3.0','Kumtor Gold Mine - panoramio - Michael Karavanov.jpg'),
(1,'fluorite-stibnite-kadamjay','Флюорит и антимонит, рудник Кадамжай','Fluorite and stibnite, Kadamjay mine','Фторид кальция CaF₂ и сульфид сурьмы Sb₂S₃ из Баткенской области','Calcium fluoride CaF₂ and antimony sulfide Sb₂S₃ from Batken Region','Robert M. Lavinsky','CC BY-SA 3.0','Fluorite-Stibnite-149515.jpg'),
]
E_=lambda s:html.escape(s,quote=False)
p=ROOT+'chapters/chemical-elements.html';t=open(p,encoding='utf-8').read()
cards=[];reg=[]
for i,slug,ru,en,nr,ne,au,lic,fn in D:
    f=SRC%i
    if not os.path.exists(f): print('нет',i);continue
    im=Image.open(f).convert('RGB');im.thumbnail((1400,1400));out=ROOT+f'images/photos/{slug}.jpg'
    for q in (82,76,70,64,58):
        im.save(out,quality=q,optimize=True,progressive=True)
        if os.path.getsize(out)<=320000:break
    w,h=im.size;url='https://commons.wikimedia.org/wiki/'+quote('File:'+fn.replace(' ','_'),safe=":_(),.-!'")
    cards.append(f'<figure class="sp-card"><img src="../images/photos/{slug}.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E_(ru)} / {E_(en)}"><figcaption><b><span class="ru">{E_(ru)}</span><span class="en">{E_(en)}</span></b><small><span class="ru">{E_(nr)} · Фото: {E_(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span><span class="en">{E_(ne)} · Photo: {E_(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span></small></figcaption></figure>')
    reg.append(f'| `chemistry/images/photos/{slug}.jpg` | {en} | {au} | {lic} | {url} |')
if cards and 'kumtor-mine' not in t:
    k=t.index('</div></section>',t.index('class="sp-gallery"'))
    open(p,'w',encoding='utf-8').write(t[:k]+''.join(cards)+t[k:])
    open(ROOT+'IMAGE_SOURCES.md','a',encoding='utf-8').write('\n'+'\n'.join(reg)+'\n')
    print('добавлено',len(cards))
