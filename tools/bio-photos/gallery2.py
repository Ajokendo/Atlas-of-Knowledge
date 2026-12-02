#!/usr/bin/env python3
"""Добавляет галереи фото в общие главы биологии. Вход: /mnt/user-data/uploads/Downloads/atlas_gen_<i>.img (скачаны из Commons через браузерную панель).
Запуск один раз; повторный запуск пропускает главы, где галерея уже есть."""
import os,re,html
from PIL import Image
from urllib.parse import quote
ROOT='/home/claude/atlas-of-knowledge/biology/'
SRC='/mnt/user-data/uploads/Downloads/atlas_ab_%d.img'
# i, chapter, slug, title ru, title en, latin/term, note ru, note en, author, licence, Commons file name
D=[
(0,'anatomy','chest-xray','Рентген грудной клетки','Chest X-ray','','Видны лёгкие, сердце, рёбра, ключицы и диафрагма','Lungs, heart, ribs, collarbones and the diaphragm are visible','Mikael Häggström','CC0','Normal posteroanterior (PA) chest radiograph (X-ray).jpg'),
(1,'anatomy','hands-xray','Кисти рук на рентгене (1896 г.)','Hands on an X-ray (1896)','','Кости пальцев и запястья; один из первых рентгеновских снимков, Артур Шустер','Finger and wrist bones; one of the first X-ray images, by Arthur Schuster','Wellcome Collection','CC BY 4.0','Two hands, viewed through x-ray. Photoprint from radiograph Wellcome L0013210.jpg'),
(2,'anatomy','skeletal-muscle-tem','Скелетная мышца (электронный микроскоп)','Skeletal muscle (electron micrograph)','','Полосатая структура: повторяющиеся саркомеры','The striped pattern: repeating sarcomeres','Louisa Howard','Public domain','Human skeletal muscle tissue 1 - TEM.jpg'),
(3,'anatomy','cardiac-muscle','Сердечная мышца под микроскопом','Cardiac muscle under the microscope','','Продольный срез, вставочные диски между клетками (увеличение 40×)','Longitudinal section with intercalated discs between cells (40×)','Berkshire Community College Bioscience Image Library','CC0','Muscle Tissue Intercalated Discs in Cardiac Muscle (27061943807).jpg'),
(4,'anatomy','blood-smear','Мазок крови человека','Human blood smear','','Эритроциты, тромбоциты и нейтрофил (окраска по Райту)','Red cells, platelets and a neutrophil (Wright stain)','Ajay Kumar Chaurasiya','CC BY-SA 4.0',"WBC (neutrophil) at centre, numerous erythrocytes and platelets (dot like bodies) in Wright's stained peripheral blood smear (PBS) microscopy.jpg"),
(5,'anatomy','thyroid','Щитовидная железа под микроскопом','Thyroid gland under the microscope','','Фолликулы с коллоидом; синим окрашены коллагеновые волокна','Follicles filled with colloid; collagen fibres stained blue','Lazar.zenit','CC BY-SA 4.0','Thyroid gland microscope2.jpg'),
(6,'anatomy','pancreatic-islet','Островок Лангерганса','Pancreatic islet','','Красным — клетки, вырабатывающие глюкагон; синим — инсулин','Red: glucagon-producing cells; blue: insulin','Afferent','CC BY-SA 3.0','Human pancreatic islet.jpg'),
(7,'anatomy','lung-tissue','Ткань лёгкого: бронхиола и альвеолы','Lung tissue: bronchiole and alveoli','','Тонкостенные альвеолы вокруг бронхиолы','Thin-walled alveoli around a bronchiole','Yale Rosen','CC BY-SA 2.0','Normal lung (5414785258).jpg'),
(8,'biochemistry','lysozyme-crystals','Кристаллы белка лизоцима','Lysozyme protein crystals','','Белок можно вырастить в виде кристаллов, их изучают рентгеном','A protein can be grown as crystals and studied with X-rays','Leberechtc','CC BY-SA 3.0','Lysozymkristalle.JPG'),
(9,'biochemistry','strawberry-dna','ДНК клубники в пробирке','Strawberry DNA in a tube','','Белые нити ДНК выделены из клеток обычными бытовыми средствами','White DNA strands extracted from cells with household materials','Drkirstyross','CC BY-SA 4.0','DNA extraction from strawberries.jpg'),
(10,'biochemistry','red-cabbage-ph','Индикатор pH из краснокочанной капусты','Red cabbage pH indicator','','Цвет сока меняется от красного (кислота) до зелёного (щёлочь)','The juice changes from red (acid) to green (alkali)','Supermartl','CC BY-SA 3.0','Indikator-Blaukraut.JPG'),
(11,'biochemistry','iodine-starch','Йодная проба на крахмал','Iodine test for starch','Крахмал + I₂','Тёмное окрашивание показывает, где в яблоке есть крахмал','The dark stain shows where the apple still contains starch','Kopiersperre','CC BY-SA 3.0','Iod-Stärke-Test 2.jpg'),
(12,'biochemistry','egg-denaturation','Денатурация белка яйца','Egg-white protein denaturation','','При нагревании белок меняет форму и свёртывается','On heating, the protein changes shape and coagulates','Gribkov','CC BY 4.0','Яйца всмятку или денатурация альбумина.jpg'),
]
CSS='<style>.sp-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}.sp-card{margin:0;background:#fff;border:1px solid #d9ddd4;min-width:0}.sp-card img{display:block;width:100%;height:170px;object-fit:cover}.sp-card figcaption{padding:9px 11px 11px;font-size:12.5px;line-height:1.5}.sp-card small{display:block;margin-top:4px;color:#6b6762;font-size:11px}.sp-card .en{display:none}html[lang="en"] .sp-card .ru{display:none}html[lang="en"] .sp-card .en{display:inline}</style>'
E=lambda s:html.escape(s,quote=False)
cards={};reg=[]
os.makedirs(ROOT+'images/photos',exist_ok=True)
for i,ch,slug,ru,en,lat,nr,ne,au,lic,fn in D:
    p=SRC%i
    if not os.path.exists(p): print('нет файла',i,slug);continue
    im=Image.open(p).convert('RGB');im.thumbnail((1400,1400))
    for q in (82,76,70,64,58):
        im.save(ROOT+f'images/photos/{ch}-{slug}.jpg',quality=q,optimize=True,progressive=True)
        if os.path.getsize(ROOT+f'images/photos/{ch}-{slug}.jpg')<=320000:break
    w,h=im.size
    url='https://commons.wikimedia.org/wiki/'+quote('File:'+fn.replace(' ','_'),safe=":_(),.-!'")
    latin=f' <i class="latin">{E(lat)}</i>' if lat else ''
    c=(f'<figure class="sp-card"><img src="../images/photos/{ch}-{slug}.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E(ru)} / {E(en)}"><figcaption><b><span class="ru">{E(ru)}</span><span class="en">{E(en)}</span></b>{latin}<small>'
       f'<span class="ru">{E(nr)} · Фото: {E(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span>'
       f'<span class="en">{E(ne)} · Photo: {E(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span></small></figcaption></figure>')
    cards.setdefault(ch,[]).append(c)
    reg.append(f'| `biology/images/photos/{ch}-{slug}.jpg` | {en} | {au} | {lic} | {url} |')
INTRO=('Настоящие фотографии и микрофотографии из Wikimedia Commons. Подпись называет автора, лицензию и, где известно, место съёмки.','Real photographs and micrographs from Wikimedia Commons. Each caption names the author, the licence and, where known, the place.')
for ch,L in cards.items():
    p=ROOT+f'chapters/{ch if ch!="cell" else "cell-biology"}.html';t=open(p,encoding='utf-8').read()
    if 'sp-gallery' in t: print('уже есть',ch);continue
    k=t.index('Learning objectives');k=t.rfind('<section',0,k)
    sec=f'{CSS}<section class="section"><p class="eyebrow">PHOTO GALLERY</p><h2><span class="ru">Фотогалерея</span><span class="en">Photo gallery</span></h2><p><span class="ru">{INTRO[0]}</span><span class="en">{INTRO[1]}</span></p><div class="sp-gallery">{"".join(L)}</div></section>\n'
    open(p,'w',encoding='utf-8').write(t[:k]+sec+t[k:])
    print('галерея',ch,len(L))
if reg:
    open(ROOT+'IMAGE_SOURCES.md','a',encoding='utf-8').write('\n\n## Фотогалереи глав «Анатомия» и «Биохимия» (02.12.2026)\nФото Wikimedia Commons (CC0 / общественное достояние / CC BY / CC BY-SA), сжаты до ≤1400 px.\n\n| Файл | Что | Автор | Лицензия | Источник |\n|---|---|---|---|---|\n'+'\n'.join(reg)+'\n')
