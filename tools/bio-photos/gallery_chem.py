#!/usr/bin/env python3
"""Фотогалереи в главах химии (02.12.2026). Вход: /mnt/user-data/uploads/Downloads/atlas_ch_<i>.img (Commons)."""
import os,html
from PIL import Image
from urllib.parse import quote
ROOT='/home/claude/atlas-of-knowledge/chemistry/'
SRC='/mnt/user-data/uploads/Downloads/atlas_ch_%d.img'
D=[
(0,'acids-and-bases','litmus','Лакмусовая бумага','Litmus paper','Красный цвет — кислая среда, синий — щелочная','Red means an acidic solution, blue an alkaline one','Chemicalinterest','Public domain','Litmus paper.JPG'),
(1,'acids-and-bases','soda-vinegar','Сода и уксус','Baking soda and vinegar','Кислота реагирует с карбонатом, выделяется углекислый газ','The acid reacts with the carbonate and carbon dioxide is released','katerha','CC BY 2.0','Baking soda and vinegar.jpg'),
(2,'atomic-structure','noble-gases','Благородные газы в разрядных трубках','Noble gases in discharge tubes','Каждый газ светится своим цветом: линии спектра зависят от строения атома','Each gas glows in its own colour: spectral lines depend on atomic structure','Alchemist-hp (www.pse-mendelejew.de)','CC BY-SA 2.0 de','Edelgase in Entladungsroehren.jpg'),
(3,'atomic-structure','neon-tube','Неон в разрядной трубке','Neon in a discharge tube','Красно-оранжевое свечение возбуждённых атомов неона','The red-orange glow of excited neon atoms','Pslawinski','CC BY-SA 2.5','NeTube.jpg'),
(4,'chemical-bonding','diamond-graphite','Алмаз и графит','Diamond and graphite','Две формы углерода: прочная трёхмерная сеть связей и слои, скользящие друг по другу','Two forms of carbon: a strong three-dimensional network and layers that slide over each other','Itub','CC BY-SA 3.0','Diamond and graphite.jpg'),
(5,'chemical-bonding','rock-salt','Каменная соль','Rock salt','Природный кристаллический хлорид натрия с ионной связью (рудник Хьюра, Пакистан)','Natural crystalline sodium chloride with ionic bonding (Khewra mine, Pakistan)','James St. John','CC BY 2.0','Rock salt (halitite) (Billianwala Salt Member, Salt Range Formation, Ediacaran to Lower Cambrian; Khewra Salt Mine, Salt Range, Pakistan) 7 (32588167134).jpg'),
(6,'chemical-elements','sulfur','Самородная сера','Native sulfur','Жёлтые кристаллы простого вещества (месторождение близ Самары, Россия)','Yellow crystals of a simple substance (a deposit near Samara, Russia)','James St. John','CC BY 2.0','Native sulfur (Vodinskoe Deposit; quarry near Samara, Russia) 9.jpg'),
(7,'chemical-elements','gold','Самородок золота','Gold nugget','Золото встречается в природе в виде простого вещества','Gold occurs in nature as the free element','James St. John','CC BY 2.0','Gold nugget (placer gold) 1 (17001285916).jpg'),
(8,'chemical-reactions','magnesium','Горение магния','Burning magnesium','2Mg + O₂ → 2MgO: яркая белая вспышка','2Mg + O₂ → 2MgO: a bright white flash','Capt. John Yossarian','CC BY-SA 3.0','Magnesium ribbon burning.jpg'),
(9,'redox','thermite','Термитная реакция','Thermite reaction','Алюминий восстанавливает оксид железа: Fe₂O₃ + 2Al → Al₂O₃ + 2Fe','Aluminium reduces iron oxide: Fe₂O₃ + 2Al → Al₂O₃ + 2Fe','Nikthestunned','CC BY-SA 3.0','ThermiteReaction.jpg'),
(10,'redox','rust','Ржавчина на железе','Rust on iron','Железо окисляется кислородом воздуха в присутствии влаги','Iron is oxidised by atmospheric oxygen in the presence of moisture','Laitr Keiows','CC BY-SA 3.0','Rust on iron.jpg'),
(12,'solutions','sodium-acetate','Кристаллы ацетата натрия','Sodium acetate crystals','Кристаллы вырастают из пересыщенного раствора','Crystals grow out of a supersaturated solution','Milos Aleksandric','CC BY-SA 4.0','Kristali Natrijum- acetata.jpg'),
(13,'organic-chemistry','crude-oil','Сырая нефть','Crude oil','Природная смесь углеводородов, сырьё для органического синтеза','A natural mixture of hydrocarbons, a raw material for organic synthesis','Glasbruch2007','CC BY-SA 3.0','Crude oil.JPG'),
(14,'chemistry-of-life','vitamin-c','Таблетки витамина C','Vitamin C tablets','Аскорбиновая кислота — органическая молекула, необходимая организму','Ascorbic acid is an organic molecule the body needs','Mx. Granger','CC0','Vitamin C supplements 2.jpg'),
(15,'amount-of-substance','balance','Лабораторные весы','Laboratory balance','Массу вещества измеряют на весах, а число молей считают по формуле n = m/M','Mass is measured on a balance and the amount of substance follows from n = m/M','Karelj','Public domain','Balance Scaltec.jpg'),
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
    open(ROOT+'IMAGE_SOURCES.md','a',encoding='utf-8').write('\n\n## Фото глав химии (02.12.2026)\nWikimedia Commons, свободные лицензии; сжаты до ≤1400 px.\n\n| Файл | Что | Автор | Лицензия | Источник |\n|---|---|---|---|---|\n'+'\n'.join(reg)+'\n')
