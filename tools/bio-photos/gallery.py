#!/usr/bin/env python3
"""Добавляет галереи фото в общие главы биологии. Вход: /mnt/user-data/uploads/Downloads/atlas_gen_<i>.img (скачаны из Commons через браузерную панель).
Запуск один раз; повторный запуск пропускает главы, где галерея уже есть."""
import os,re,html
from PIL import Image
from urllib.parse import quote
ROOT='/home/claude/atlas-of-knowledge/biology/'
SRC='/mnt/user-data/uploads/Downloads/atlas_gen_%d.img'
# i, chapter, slug, title ru, title en, latin/term, note ru, note en, author, licence, Commons file name
D=[
(0,'zoology','trout','Форель','Brown trout','Salmo trutta','Рыбы: плавники, чешуя, обтекаемое тело. США, рыбоводное хозяйство','Fish: fins, scales, streamlined body. USA, a fish hatchery','USFWS Mountain Prairie','Public domain','Brown Trout (51238488071).jpg'),
(1,'zoology','frog','Травяная лягушка','Common frog','Rana temporaria','Земноводные: влажная кожа, жизнь в воде и на суше. Чехия','Amphibians: moist skin, life in water and on land. Czech Republic','Chmee2','CC BY 3.0','Rana temporaria in nature park Trhoň in 2014 (2).jpg'),
(2,'zoology','agama','Степная агама','Steppe agama','Trapelus sanguinolentus','Пресмыкающиеся: сухая кожа с чешуями. Средняя Азия','Reptiles: dry scaly skin. Central Asia','Dûrzan cîrano','CC BY-SA 3.0','Gumgumok-3.jpg'),
(3,'zoology','eagle','Беркут','Golden eagle','Aquila chrysaetos','Птицы: перья, крылья, лёгкий скелет. Швейцария','Birds: feathers, wings, light skeleton. Switzerland','Giles Laurent','CC BY-SA 4.0','016 Wild Golden Eagle in flight at Pfyn-Finges (Switzerland) Photo by Giles Laurent.jpg'),
(4,'zoology','snow-leopard','Снежный барс','Snow leopard','Panthera uncia','Млекопитающие: шерсть, выкармливание молоком. Животное в зоопарке (Швейцария)','Mammals: fur, milk feeding. A zoo animal (Switzerland)','Tambako The Jaguar (обработка: Niabot)','CC BY-SA 2.0','Snow leopard portrait-2010-07-09.jpg'),
(5,'zoology','honeybee','Медоносная пчела','Honey bee','Apis mellifera','Насекомые: шесть ног, три отдела тела, хоботок','Insects: six legs, three body parts, a proboscis','John Severns','Public domain','European honey bee extracts nectar.jpg'),
(6,'zoology','snail','Садовая улитка','Garden snail','Cornu aspersum','Моллюски: мягкое тело и раковина. Израиль','Molluscs: a soft body and a shell. Israel','Zachi Evenor','CC BY 2.0','Snail-wiki-120-Zachi-Evenor.jpg'),
(7,'zoology','orb-weaver','Паук-кругопряд','Orb-weaver spider','Trichonephila inaurata','Паукообразные: восемь ног, паутина. Сейшельские острова','Arachnids: eight legs, silk webs. Seychelles','NorbertNagel','CC BY-SA 4.0','2025 - Red-legged Orb-weaver - Trichonephila inaurata - 02.jpg'),
(8,'botany','leaf-surface','Поверхность листа под электронным микроскопом','Leaf surface under an electron microscope','Nicotiana alata','Сканирующий электронный микроскоп: волоски и устьица на листе','Scanning electron microscope: hairs and stomata on a leaf','Louisa Howard (Dartmouth Electron Microscope Facility)','Public domain','Leaf epidermis.jpg'),
(9,'botany','vascular-bundle','Проводящий пучок корневища папоротника','Vascular bundle of a fern rhizome','Pteridium pinetorum','Срез: проводящие ткани (ксилема и флоэма)','A cross-section showing conducting tissue (xylem and phloem)','Anatoly Mikhaltsov','CC BY 4.0','Pteridium pinetorum ssp. sibiricum.jpg'),
(10,'botany','root-hairs','Корневые волоски','Root hairs','','Корневые волоски увеличивают поверхность всасывания воды','Root hairs increase the surface area for water uptake','Oregon Caves from Cave Junction, USA','CC BY 2.0','Mycorhizae fungus (10333483254).jpg'),
(11,'botany','fern-sori','Спорангии на листе папоротника','Fern sori','','Папоротники размножаются спорами, а не семенами','Ferns reproduce by spores, not seeds','Vitaium','CC BY-SA 4.0','Monarch fern sori.jpeg'),
(12,'botany','moss','Мох со спорофитами','Moss with sporophytes','','У мхов видны оба поколения: зелёный гаметофит и тонкие спорофиты','Mosses show both generations: the green gametophyte and slender sporophytes','Bob Blaylock','CC BY-SA 4.0','Moss Gametophytes Sporophytes.JPG'),
(13,'botany','wheat','Колосья пшеницы','Wheat ears','Triticum aestivum','Культурное растение: главный зерновой злак. Англия','A crop plant: a staple cereal. England','ㇹヮィㇳ','CC BY 2.0','Ears of Wheat - Aylesham, Dover district of Kent - England.jpg'),
(14,'microbiology','e-coli','Кишечная палочка (электронный микроскоп)','Escherichia coli (electron micrograph)','Escherichia coli','Палочковидные бактерии, видны жгутики и ворсинки','Rod-shaped bacteria','NIAID','Public domain','E. coli Bacteria (7316101966).jpg'),
(15,'microbiology','bacillus','Сенная палочка, окраска по Граму','Bacillus subtilis, Gram stain','Bacillus subtilis','Бациллы под световым микроскопом','Bacilli under a light microscope','Dr Graham Beards','CC BY-SA 4.0','Bacillus subtilis 2.jpg'),
(16,'microbiology','influenza','Вирус гриппа А (электронный микроскоп)','Influenza A virus (electron micrograph)','','Вирусы намного меньше бактерий и видны только в электронный микроскоп','Viruses are far smaller than bacteria and visible only by electron microscopy','Центры по контролю и профилактике заболеваний США (CDC)','Public domain','Influenza A virus - negative stain image TEM.JPG'),
(17,'microbiology','phage','Бактериофаг Т2','Bacteriophage T2','','Вирус бактерий: «головка» с ДНК и «хвост»','A virus of bacteria: a DNA-filled head and a tail','SnaxMikn','CC BY-SA 4.0','Enterobacteria phage T2 transmission electron micrograph.jpg'),
(18,'microbiology','colonies','Колонии бактерий на агаре','Bacterial colonies on agar','','Каждая колония вырастает из одной клетки','Each colony grows from a single cell','Bill Branson (обработка Fir0002, Drhx), NCI','Public domain','Agarplate redbloodcells edit.jpg'),
(19,'microbiology','mold','Колонии плесневых грибов','Mould colonies','','Грибы на питательной среде в чашке Петри','Fungi on a nutrient medium in a Petri dish','Andrei Trigubovich','CC BY-SA 4.0','Колонии плесневых грибов на питательной среде.jpg'),
(20,'microbiology','lactobacillus','Молочнокислые бактерии','Lactic acid bacteria','Lactobacillus','Бактерии, которые сквашивают молоко (йогурт, кефир, кумыс)','Bacteria that ferment milk (yogurt, kefir, kymyz)','Gengiskanhg (предположительно)','CC BY-SA 3.0','Lactobacillus bulgaricus.jpeg'),
(21,'ecology','song-kul','Горный луг у озера Сон-Куль','Alpine meadow near Song-Kul','','Пастбищная экосистема Кыргызстана. Снято в Кыргызстане','A grazing ecosystem of Kyrgyzstan. Photographed in Kyrgyzstan','Peretz Partensky','CC BY-SA 2.0','Horses alpine meadow Kyrgyzstan.jpg'),
(22,'ecology','khan-tengri-valleys','Лесные долины и альпийские луга, парк Хан-Тенгри','Forested valleys and alpine meadows, Khan Tengri Nature Park','','Высотная поясность: лес сменяется лугом. Тянь-Шань','Altitudinal zonation: forest gives way to meadow. Tien Shan','Maryliflower','CC BY-SA 4.0','Aerial view of forested valleys and alpine meadows, Khan Tengri Nature Park, Tien Shan.jpg'),
(23,'ecology','shepherd','Чабан с отарой','Shepherd with a flock','','Человек как часть экосистемы пастбища. Снято в Кыргызстане','People as part of a pasture ecosystem. Photographed in Kyrgyzstan','Mirzoulugʻbek','CC0','Shepherd with a flock of sheep in Kyrgyzstan 01.jpg'),
(24,'ecology','lichen','Лишайники на камне','Lichens on rock','','Первые поселенцы на голой скале (первичная сукцессия)','Pioneer colonisers of bare rock (primary succession)','Tomascastelazo','CC BY-SA 4.0','Rock covered with multicolored patches of lichen.jpg'),
(25,'ecology','issyk-kul','Берег Иссык-Куля','Issyk-Kul shore','','Озёрная экосистема. Снято в Кыргызстане (южный берег)','A lake ecosystem. Photographed in Kyrgyzstan (south shore)','Mzximvs VdB','CC BY-SA 2.0','Issyk-Kul lake sunset (14939485577).jpg'),
(26,'ecology','talas','Долина в Таласской области','A valley in the Talas region','','Горные экосистемы Кыргызстана. Снято в Кыргызстане','Mountain ecosystems of Kyrgyzstan. Photographed in Kyrgyzstan','Калачев Сергей','CC BY 3.0','Talas, Kyrgyzstan - panoramio (3).jpg'),
(27,'evolution','finch','Галапагосский земляной вьюрок','Genovesa ground finch','Geospiza acutirostris','Один из «вьюрков Дарвина»: клювы приспособлены к разной пище. Галапагосы','One of «Darwin’s finches»: beaks adapted to different foods. Galápagos','D. Gordon E. Robertson','CC BY-SA 3.0','Genovesa Ground Finch, female, Genovesa.jpg'),
(28,'evolution','trilobite','Окаменелость трилобита','Trilobite fossil','','Вымершие членистоногие палеозоя','Extinct arthropods of the Palaeozoic','Anonymsiy','CC0','Trilobite Fossil.jpg'),
(29,'evolution','ammonite','Аммонит в разрезе','Ammonite in section','','Вымершие головоногие моллюски: раковина сохранила камеры','Extinct cephalopods: the shell preserved its chambers','Tomomarusan','CC BY 2.5','Ammonite section.JPG'),
(30,'evolution','peppered-moth','Берёзовая пяденица','Peppered moth','Biston betularia','Классический пример естественного отбора: окраска и среда','A classic example of natural selection: colour and environment','Ben Sale','CC BY 2.0','-1931- Peppered Moth (Biston betularia) (40936387433).jpg'),
(31,'evolution','tortoise','Галапагосская слоновая черепаха','Galápagos giant tortoise','Chelonoidis niger hoodensis','Острова Галапагосы помогли Дарвину увидеть, как виды различаются','The Galápagos helped Darwin see how species differ','E bailey','CC BY-SA 4.0','Galápagos giant tortoise, head profile (Chelonoidis niger hoodensis).jpg'),
(32,'evolution','darwin','Чарльз Дарвин (1809–1882)','Charles Darwin (1809–1882)','','Фотография Джулии Маргарет Кэмерон','A photograph by Julia Margaret Cameron','Julia Margaret Cameron','Public domain','Charles Darwin 01.jpg'),
(33,'systematics','linnaeus','Карл Линней','Carl Linnaeus','','Автор двойных латинских названий видов (портрет А. Рослина)','Author of the binomial Latin names of species (portrait by A. Roslin)','Alexander Roslin','Public domain','Carl von Linné.jpg'),
(34,'systematics','amanita','Мухомор красный','Fly agaric','Amanita muscaria','Грибы — отдельное царство, не растения. Новая Зеландия','Fungi form their own kingdom, they are not plants. New Zealand','Tony Wills','CC BY-SA 3.0','Fly Agaric mushroom 04.jpg'),
(35,'systematics','herbarium','Гербарный лист','A herbarium sheet','Rosa','Гербарий хранит образцы для определения и сравнения видов','Herbaria keep specimens for identifying and comparing species','Musée national d’histoire naturelle Luxembourg','CC BY-SA 4.0','Ferdinand Paul Wirtgen herbarium specimen Rosa.jpg'),
(36,'cell','onion-cells','Клетки кожицы лука','Onion epidermis cells','Allium cepa','Растительные клетки с клеточными стенками','Plant cells with cell walls','loganrickert','CC BY 2.0','Onion Epidermis Cells W.M. 40x - 276.jpg'),
(37,'cell','onion-mitosis','Митоз в кончике корня лука','Mitosis in an onion root tip','Allium cepa','Видны разные стадии деления клеток','Different stages of cell division are visible','staticd','CC BY-SA 3.0','Onion root mitosis.jpg'),
(38,'cell','red-blood-cells','Эритроциты (электронный микроскоп)','Red blood cells (electron micrograph)','','Клетки без ядра в форме двояковогнутого диска','Cells without a nucleus, shaped like biconcave discs','Scootdive','CC BY-SA 3.0','Red blood cells (2).jpg'),
(39,'cell','paramecium','Инфузория-туфелька','Paramecium','Paramecium','Одна клетка — целый организм','A single cell is a whole organism','Sayanur Rahaman','CC BY-SA 4.0','Gram-negative Bacteria and Paramecium forming cyst.jpg'),
(40,'cell','elodea','Хлоропласты в клетках элодеи','Chloroplasts in Elodea cells','Elodea canadensis','Зелёные пластиды, где идёт фотосинтез','Green plastids where photosynthesis takes place','Juan Carlos Fonseca Mata','CC BY-SA 4.0','Chloroplasts - Microscopic view of Elodea canadensis.jpg'),
(41,'genetics','mendel','Грегор Мендель','Gregor Mendel','','Основатель генетики; современный портрет маслом работы Д. Фэйрбенкса','Founder of genetics; a modern oil portrait by D. Fairbanks','Daniel J. Fairbanks','CC BY-SA 4.0','Portrait of Gregor Johann Mendel by Daniel J. Fairbanks.jpg'),
(42,'genetics','drosophila','Плодовая мушка','Fruit fly','Drosophila melanogaster','Классический объект генетических опытов','A classic organism for genetic experiments','Sanjay Acharya','CC BY-SA 4.0','Drosophila melanogaster Proboscis.jpg'),
(43,'genetics','karyotype','Кариотип человека (схема)','Human karyotype (diagram)','Homo sapiens','23 пары хромосом, схема с полосами','23 pairs of chromosomes, banded diagram','Mikael Häggström','CC0','Human karyotype with bands and sub-bands.png'),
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
    open(ROOT+'IMAGE_SOURCES.md','a',encoding='utf-8').write('\n\n## Фотогалереи общих глав (02.12.2026)\nФото Wikimedia Commons (CC0 / общественное достояние / CC BY / CC BY-SA), сжаты до ≤1400 px.\n\n| Файл | Что | Автор | Лицензия | Источник |\n|---|---|---|---|---|\n'+'\n'.join(reg)+'\n')
