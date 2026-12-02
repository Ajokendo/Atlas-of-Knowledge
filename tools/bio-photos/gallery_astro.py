#!/usr/bin/env python3
"""Астрономия: блок «Фото» (02.12.2026). Вход: /mnt/user-data/uploads/Downloads/atlas_as_<i>.img (Wikimedia Commons, миниатюра 1600 px).
Пишет tools/astro-gen/photos/NN.html, сжатые jpg в astronomy/images/photos/, реестр astronomy/IMAGE_SOURCES.md."""
import os, html, glob
from PIL import Image
from urllib.parse import quote
ROOT='/home/claude/atlas-of-knowledge/astronomy/'
PH='/home/claude/atlas-of-knowledge/tools/astro-gen/photos/'
SRC='/mnt/user-data/uploads/Downloads/atlas_as_%d.img'
E_=lambda s: html.escape(s, quote=False)
PD=('общественное достояние','public domain')
# i, глава, slug, ru, en, подпись ru, подпись en, автор, лицензия (str | PD), файл на Commons
D=[
(0,1,'big-dipper','Большая Медведица','The Big Dipper','Семь ярких звёзд «ковша»: две крайние указывают на Полярную звезду','Seven bright stars of the “dipper”: the two end ones point to Polaris','Prof. Chen Hualin','CC BY-SA 4.0','The Big Dipper (Ursa Major).jpg'),
(1,2,'star-trails','Следы звёзд вокруг Полярной','Star trails around Polaris','Длинная выдержка: суточное вращение неба рисует дуги вокруг полюса мира','A long exposure: the sky’s daily rotation draws arcs around the celestial pole','Heyzeuss','CC BY-SA 3.0','Circumpolar star trails.jpg'),
(2,3,'sundial','Солнечные часы','A sundial','Тень стрелки показывает солнечное время — самые старые часы человечества','The shadow of the gnomon shows solar time — humanity’s oldest clock','DeFacto','CC BY-SA 4.0','Sundial on the porch of St. Giles Church, Chesterton.jpg'),
(3,4,'analemma','Аналемма','An analemma','Положение Солнца в один и тот же час в течение года рисует «восьмёрку»','The Sun’s position at the same hour through the year draws a “figure eight”','neopeo','CC BY-SA 3.0','Analemma - panoramio.jpg'),
(4,5,'moon-phases','Фазы Луны','Phases of the Moon','Визуализация NASA: как освещённая Солнцем половина Луны видна с Земли','A NASA visualisation: how the Sun-lit half of the Moon is seen from the Earth',"NASA's Scientific Visualization Studio",PD,'Lunar Near and Far Side Phases (SVS14992 - Moon Phases Waxing Thumbnail V3).jpg'),
(5,6,'fundy-high','Бухта Фанди: прилив','The Bay of Fundy: high tide','Здесь разница уровней достигает 12–16 м: Луна и Солнце поднимают воду дважды в сутки','The tidal range here reaches 12–16 m: the Moon and Sun raise the water twice a day','Dylan Kereluk','CC BY 2.0','Bay of Fundy - Tide In.jpg'),
(6,6,'fundy-low','Бухта Фанди: отлив','The Bay of Fundy: low tide','То же место через несколько часов — вода ушла, дно обнажено','The same place a few hours later — the water has gone, the bed is exposed','Dylan Kereluk','CC BY 2.0','Bay of Fundy - Tide Out.jpg'),
(7,7,'solar-eclipse-2017','Полное солнечное затмение 2017 г.','The total solar eclipse of 2017','Диск Луны закрыл Солнце, видна корона','The Moon’s disc covers the Sun and the corona is visible',"O'Dea",'CC BY-SA 4.0','Total solar eclipse 2017 at Orin Junction, Wyoming - 02.jpg'),
(8,7,'lunar-eclipse-composite','Лунное затмение: фазы','A lunar eclipse in phases','Составной снимок: Луна входит в тень Земли и становится красноватой','A composite: the Moon enters the Earth’s shadow and turns reddish','Norah Moran / NASA',PD,'Composite photograph of 2018 lunar eclipse through its full phases.jpg'),
(9,8,'kepler','Иоганн Кеплер','Johannes Kepler','Предполагаемый портрет (около 1612 г., приписывается Гансу фон Аахену)','A presumed portrait (about 1612, attributed to Hans von Aachen)','Hans von Aachen (приписывается / attributed)',PD,'Johannes Kepler, portrait by Hans von Aachen.jpg'),
(10,9,'mercury','Меркурий (карта «Мессенджера»)','Mercury (a MESSENGER map)','Мозаика зонда с усиленными цветами: покрыт кратерами, как Луна','A MESSENGER mosaic with enhanced colours: cratered like the Moon','NASA / JHU APL / Carnegie Institution',PD,'Mercury map by MESSENGER global mosaic enhancedcolor over completebasemap.png'),
(11,9,'venus-radar','Венера по радарным данным','Venus from radar data','Компьютерная сборка по данным «Магеллана»: под облаками — вулканы и равнины','A computer composite from Magellan data: volcanoes and plains beneath the clouds','NASA / JPL',PD,'PIA00257 Venus (Computer Simulated Global View Centered at 0 Degrees East Longitude).jpg'),
(12,9,'curiosity','Марсоход «Кьюриосити»','The Curiosity rover','Автопортрет на Марсе: красноватая пустыня с низкой атмосферой','A self-portrait on Mars: a reddish desert under a thin atmosphere','NASA / JPL-Caltech / MSSS',PD,'Curiosity Self-Portrait, Wide View.jpg'),
(13,10,'jupiter-grs','Юпитер и Большое Красное Пятно','Jupiter and the Great Red Spot','Снимок «Юноны»: гигантский вихрь размером больше Земли','A Juno image: a giant storm larger than the Earth','NASA / SwRI / MSSS / G. Eichstädt / S. Doran',PD,'Great red spot juno 20170712.jpg'),
(14,10,'saturn-rings','Кольца Сатурна','The rings of Saturn','Вид сверху, «Кассини»: кольца — миллиарды ледяных частиц','A top view from Cassini: the rings are billions of ice particles','NASA / JPL-Caltech / SSI / Cornell',PD,'Top view of the rings of Saturn by Cassini - October 10, 2013.jpg'),
(15,11,'halley-1986','Комета Галлея, 1986 г.','Halley’s comet, 1986','Снимок с самолёта-обсерватории: комета на фоне Млечного Пути','A photo from an airborne observatory: the comet against the Milky Way','Kuiper Airborne Observatory / NASA',PD,'Comet Halley.jpg'),
(16,11,'meteor-shower','Метеорный поток','A meteor shower','Следы метеоров — это сгорающие в атмосфере частицы кометной пыли','The meteor trails are comet-dust particles burning in the atmosphere','NASA / Bill Ingalls',PD,'Meteor Shower (NHQ202508030001).jpg'),
(17,12,'hl-tau','Диск вокруг молодой звезды HL Тельца','The disc around the young star HL Tauri','Снимок ALMA: тёмные щели — места, где формируются планеты','An ALMA image: the dark gaps are places where planets are forming','ALMA (ESO/NAOJ/NRAO)','CC BY 4.0','HL Tau protoplanetary disk.jpg'),
(18,13,'solar-flare','Вспышка на Солнце','A solar flare','Космическая обсерватория SDO в ультрафиолете: яркое пятно — вспышка','The SDO space observatory in ultraviolet: the bright spot is a flare',"NASA's Scientific Visualization Studio",PD,'Sun Releases Strong Solar Flare on October 23, 2024 (SVS14709 - SDO X3pt3 10-23-2024 0342 131-304).jpg'),
(19,14,'proxima','Проксима Центавра','Proxima Centauri','Ближайшая к нам звезда после Солнца (4,2 св. года), снимок «Хаббла»','The nearest star after the Sun (4.2 light-years), a Hubble image','ESA / Hubble & NASA','CC BY 4.0','New shot of Proxima Centauri, our nearest neighbour.jpg'),
(20,15,'solar-spectrum','Спектр Солнца','The spectrum of the Sun','Тёмные линии — «отпечатки» химических элементов','The dark lines are the “fingerprints” of chemical elements','J. H. Madden','CC BY 4.0','Spectrum of the Sun during eclipse.jpg'),
(21,16,'hr-diagram','Диаграмма Герцшпрунга — Рассела','The Hertzsprung–Russell diagram','Реальные звёзды: главная последовательность, гиганты, белые карлики','Real stars: the main sequence, giants and white dwarfs','ESO','CC BY 4.0','Hertzsprung-Russell Diagram - ESO.png'),
(22,17,'orion-nebula','Туманность Ориона','The Orion Nebula','Колыбель звёзд в 1350 св. годах от нас; снимок «Хаббла»','A stellar nursery 1350 light-years away; a Hubble image','NASA / ESA / M. Robberto (STScI/ESA) & Hubble Space Telescope Orion Treasury Project Team',PD,'Orion Nebula - Hubble 2006 mosaic 18000.jpg'),
(23,18,'crab-nebula','Крабовидная туманность','The Crab Nebula','Остаток сверхновой 1054 г.; в центре — пульсар','The remnant of the supernova of 1054; a pulsar at its centre','NASA / ESA / J. Hester & A. Loll (ASU)',PD,'Crab Nebula.jpg'),
(24,18,'m87-black-hole','Чёрная дыра в галактике M87','The black hole in galaxy M87','Первое изображение тени чёрной дыры (2019)','The first image of a black hole’s shadow (2019)','Event Horizon Telescope','CC BY 4.0','Black hole - Messier 87.jpg'),
(25,19,'milky-way-eso','Млечный Путь','The Milky Way','Диск нашей Галактики, видимый изнутри: полоса звёзд и тёмные прожилки пыли','The disc of our Galaxy seen from inside: a band of stars and dark dust lanes','ESO / S. Brunier','CC BY 4.0','ESO - Milky Way.jpg'),
(26,19,'milky-way-son-kol','Млечный Путь над озером Сон-Куль','The Milky Way above Lake Song-Kol','Тёмное небо Кыргызстана: у юрт лагеря Кочкор','The dark sky of Kyrgyzstan: by the yurts of the Kochkor camp','Benjamin Goetzinger','CC BY-SA 4.0','Milky way, Lake Son Kol, Kyrgyzstan.jpg'),
(27,20,'andromeda','Галактика Андромеды (M31)','The Andromeda Galaxy (M31)','Ближайшая к нам большая галактика (2,5 млн св. лет), мозаика «Хаббла»','The nearest big galaxy (2.5 million light-years), a Hubble mosaic','NASA / ESA / J. Dalcanton, B. F. Williams, L. C. Johnson (Univ. of Washington) et al.','CC BY 4.0','Andromeda Galaxy M31 - Heic1502a Full resolution.jpg'),
(28,21,'cmb','Реликтовое излучение','The cosmic microwave background','Карта «Планка»: тёплые и холодные пятна — «семена» будущих галактик','A Planck map: warm and cool spots — the “seeds” of future galaxies','ESA and the Planck Collaboration','CC BY 4.0','Cosmic Microwave Background (Planck-CMB-SMICA).jpg'),
(29,21,'hubble-deep-field','Сверхглубокое поле «Хаббла»','The Hubble Ultra Deep Field','Каждое пятнышко — галактика, свет некоторых шёл более 13 млрд лет','Each speck is a galaxy; the light of some travelled over 13 billion years','NASA / ESA',PD,'Hubble ultra deep field.jpg'),
(30,22,'abell-2218','Скопление Abell 2218 — гравитационная линза','The galaxy cluster Abell 2218 — a gravitational lens','Растянутые дуги — искажённые изображения далёких галактик','The stretched arcs are distorted images of distant galaxies','NASA / ESA / A. Fruchter & the ERO Team (STScI, ST-ECF)',PD,'The galaxy cluster Abell 2218 (heic0113c).jpg'),
(31,22,'bullet-cluster','«Скопление-пуля»','The Bullet Cluster','Розовое — горячий газ, синее — тёмная масса, определённая по линзированию','Pink is hot gas, blue is dark mass determined from lensing','NASA / CXC / M. Weiss',PD,'1e0657 scale.jpg'),
(32,23,'trappist-1c','TRAPPIST-1 c (рисунок художника)','TRAPPIST-1 c (an artist’s concept)','Это иллюстрация, а не фотография: планету пока нельзя увидеть так','This is an illustration, not a photograph: the planet cannot yet be seen like this','NASA / ESA / CSA / J. Olmsted (STScI)',PD,'Rocky Exoplanet TRAPPIST-1 c (Artist Concept).jpg'),
(33,24,'jwst-mirror','Зеркало телескопа «Джеймс Уэбб»','The mirror of the James Webb Space Telescope','Основное зеркало диаметром 6,5 м собрано из 18 позолоченных сегментов','The 6.5 m primary mirror is made of 18 gold-coated segments','NASA / MSFC / D. Higginbotham',PD,'James Webb Primary Mirror.jpg'),
(34,24,'vlt','Очень Большой Телескоп (VLT), Параналь','The Very Large Telescope (VLT), Paranal','Четыре телескопа по 8,2 м в чилийской пустыне Атакама','Four 8.2 m telescopes in Chile’s Atacama Desert','ESO / B. Tafreshi (twanight.org)','CC BY 4.0','Very Large Telescope against a beautiful twilight on Cerro Paranal.jpg'),
(35,25,'night-sky-kyrgyzstan','Ночное небо в Кыргызстане','The night sky in Kyrgyzstan','Тёмное небо вдали от города (точное место на Commons не указано)','A dark sky far from a city (the exact place is not given on Commons)','Mshayati','CC BY-SA 4.0','MSH00316 Mainpic 6 jp.jpg'),
(36,26,'gagarin','Юрий Гагарин','Yuri Gagarin','На пресс-конференции в Финляндии, 3 июля 1961 г.','At a press conference in Finland, 3 July 1961','Arto Jousi / Finnish Museum of Photography',PD,'Yuri Gagarin (1961) - Restoration.jpg'),
(37,26,'apollo-11','Баз Олдрин на Луне, «Аполлон-11»','Buzz Aldrin on the Moon, Apollo 11','В шлеме отражён фотограф — Нил Армстронг, 20 июля 1969 г.','The photographer, Neil Armstrong, is reflected in the visor, 20 July 1969','Neil Armstrong / NASA',PD,'Aldrin Apollo 11 original.jpg'),
(38,26,'iss-dragon','Корабль Dragon у МКС','A Dragon spacecraft at the ISS','МКС — международная станция на высоте около 400 км','The ISS — an international station at an altitude of about 400 km','NASA',PD,'SpaceX CRS-16 Dragon approaches the ISS (2).jpg'),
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
    reg.append(f'| {ch} | `astronomy/images/photos/{slug}.jpg` | {en} | {au} | {le} | {url} |')
for ch,Lc in sorted(cards.items()):
    open(PH+f'{ch:02d}.html','w',encoding='utf-8').write(CSS+'<section class="section" id="photos"><h2><span data-l="ru">Фото</span><span data-l="en">Photos</span></h2><p><span data-l="ru">Настоящие фотографии и снимки обсерваторий (NASA, ESA, ESO, Wikimedia Commons); подпись называет автора и лицензию. Рисунки художников помечены.</span><span data-l="en">Real photographs and observatory images (NASA, ESA, ESO, Wikimedia Commons); each caption names the author and licence. Artists’ illustrations are marked.</span></p><div class="sp-gallery">'+''.join(Lc)+'</div></section>')
hdr='# Источники изображений: астрономия\n\nСхемы и модели — свои (SVG), CC BY 4.0. Фотографии — Wikimedia Commons, только CC0 / общественное достояние / CC BY / CC BY-SA; указаны автор и лицензия. Миниатюры 1600 px сжаты до ≤ 320 КБ.\n\n| Глава | Файл | Что | Автор | Лицензия | Страница |\n|---|---|---|---|---|---|\n'
open(ROOT+'IMAGE_SOURCES.md','w',encoding='utf-8').write(hdr+'\n'.join(reg)+'\n')
print(len(reg),'фото;',len(cards),'глав')
