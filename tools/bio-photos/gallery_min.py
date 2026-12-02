#!/usr/bin/env python3
"""Кыргызстанские минералы в главу химии «Химические элементы» (02.12.2026). Вход: atlas_min_<i>.img (Commons)."""
import os,html
from PIL import Image
from urllib.parse import quote
ROOT='/home/claude/atlas-of-knowledge/chemistry/'
SRC='/mnt/user-data/uploads/Downloads/atlas_min_%d.img'
D=[
(0,'orpiment-khaidarkan','Аурипигмент (сульфид мышьяка As₂S₃)','Orpiment (arsenic sulfide As₂S₃)','Хайдаркан, Кыргызстан — одно из мест, известных редкими минералами сурьмы и ртути','Khaidarkan, Kyrgyzstan — a locality known for rare antimony and mercury minerals','Lech Darski','CC BY 4.0','Aurypigment - Chajdarakan, Kirgistan.jpg'),
(1,'stibnite-kyrgyzstan','Антимонит с баритом (сульфид сурьмы Sb₂S₃)','Stibnite with barite (antimony sulfide Sb₂S₃)','Образец из Кыргызстана; главная руда сурьмы (музей Карнеги, Питтсбург)','A specimen from Kyrgyzstan; the main ore of antimony (Carnegie Museum, Pittsburgh)','James St. John','CC BY 2.0','Stibnite-barite (Kyrgyzstan) (18926121315).jpg'),
(2,'tyuyamunite','Тюямунит — минерал урана и ванадия','Tyuyamunite — a uranium and vanadium mineral','Месторождение Тюя-Муюн (Радиевый рудник), Алайский хребет, Кыргызстан','Tyuya-Muyun deposit (Radium Mine), Alay Range, Kyrgyzstan','Robert M. Lavinsky','CC BY-SA 3.0','Tyuyamunite-270239.jpg'),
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
if cards and 'orpiment-khaidarkan' not in t:
    k=t.index('</div></section>',t.index('class="sp-gallery"'))
    open(p,'w',encoding='utf-8').write(t[:k]+''.join(cards)+t[k:])
    open(ROOT+'IMAGE_SOURCES.md','a',encoding='utf-8').write('\n'+'\n'.join(reg)+'\n')
    print('добавлено',len(cards))
