#!/usr/bin/env python3
"""Фотогалереи в главах физики (02.12.2026). Вход: /mnt/user-data/uploads/Downloads/atlas_ph_<k>.img (Commons)."""
import os, glob, html
from PIL import Image
from urllib.parse import quote
ROOT = '/home/claude/atlas-of-knowledge/math/'
SRC = '/mnt/user-data/uploads/Downloads/atlas_mt_%d.img'
# k, глава, slug, ru, en, подпись ru, подпись en, автор, лицензия, файл на Commons
D = [
(0,1,'sheep-on-road','Отара на дороге','A flock of sheep on the road','Считать овец можно поштучно, десятками и сотнями — так начинается счёт','Sheep can be counted one by one, by tens and by hundreds — this is how counting begins','Peretz Partensky','CC BY-SA 2.0','Herding on the Road (3968829772).jpg'),
(1,1,'shepherd-flock','Чабан с отарой в Кыргызстане','A shepherd with a flock in Kyrgyzstan','Сколько овец в отаре? Поможет счёт группами','How many sheep are in the flock? Counting in groups helps','Mirzoulugʻbek','CC0','Shepherd with a flock of sheep in Kyrgyzstan 01.jpg'),
(2,4,'osh-bazaar','Ош-базар в Бишкеке','Osh Bazaar in Bishkek','На базаре умножают: цена одной штуки на число штук','At the bazaar we multiply: price per item times the number of items','neiljs','CC BY 2.0','Osh Bazaar in Bishkek, Kyrgyzstan.jpg'),
(3,8,'pizza-slices','Пицца, разрезанная на доли','A pizza cut into slices','Целое делят на равные доли — так появляются дроби','A whole is split into equal parts — this is how fractions appear','Michael Rivera','CC BY-SA 4.0','Fellini\'s Pizza, Roswell Rd, Atlanta, 2 slices Hawaiian.JPG'),
(4,11,'yurts-altyn-arashan','Юрты в Алтын-Арашане','Yurts in Altyn Arashan','Окружность юрты и площадь пола: периметр и площадь на практике','The circle of a yurt and its floor area: perimeter and area in practice','Adam Harangozó','CC BY-SA 4.0','Yurts in Altyn Arashan, Kyrgyzstan.jpg'),
(5,12,'shyrdak','Ширдак — войлочный ковёр','A shyrdak felt carpet','Узор ширдака симметричен: зеркальные части повторяются','The shyrdak pattern is symmetric: mirror-image parts repeat','Firespeaker','CC BY-SA 3.0','Shyrdak on floor.jpg'),
(6,23,'chessboard','Шахматная доска','A chessboard','Клетка задаётся двумя числами — как точка в системе координат','A square is given by two numbers — like a point in a coordinate system','Tiia Monto','CC BY-SA 4.0','Chessboard 2.jpg'),
(7,36,'roof-truss','Стропила: треугольники в крыше','A roof frame made of triangles','Прямоугольные треугольники и теорема Пифагора — основа строительных расчётов','Right triangles and the Pythagorean theorem underlie building calculations','JiriMatejicek','CC BY-SA 4.0','Horni Alberice Vapenka d.jpg'),
(9,49,'ferris-wheel','Колесо обозрения','A Ferris wheel','Движение по окружности: угол, радиан, синус и косинус','Motion on a circle: angle, radian, sine and cosine','Cayambe','CC BY-SA 3.0','Ferris wheel Nice Dec 2008 a.jpg'),
(10,63,'pyrite-cube','Кристалл пирита в форме куба','A cube-shaped pyrite crystal','Куб — правильный многогранник: 6 граней, 12 рёбер, 8 вершин','A cube is a regular polyhedron: 6 faces, 12 edges, 8 vertices','Vassil','Public domain','Pyrite 60608.jpg'),
(11,63,'quartz','Кристалл кварца','A quartz crystal','Природа строит многогранники: у кристалла плоские грани и острые рёбра','Nature builds polyhedra: a crystal has flat faces and sharp edges','JJ Harrison','CC BY-SA 2.5','Quartz, Tibet.jpg'),
(12,64,'giza-pyramids','Пирамиды в Гизе','The Pyramids of Giza','Правильные четырёхугольные пирамиды: основание — квадрат','Regular square pyramids: the base is a square','Ricardo Liberato','CC BY-SA 2.0','All Gizah Pyramids.jpg'),
(13,65,'burana-tower','Башня Бурана','The Burana Tower','Круглая башня похожа на усечённый конус и цилиндр','The round tower resembles a truncated cone and a cylinder','Ondřej Žváček','CC BY 2.5','Burana.JPG'),
(14,71,'dice','Игральные кости','Dice','Каждая грань выпадает с вероятностью 1/6 — если кубик честный','Each face comes up with probability 1/6 — if the die is fair','Schlurcher','CC BY 4.0','Spielwürfel.jpg'),
(100,3,'abacus','Счёты (абак)','An abacus','Бусины на спицах показывают разряды: единицы, десятки, сотни','Beads on rods show the places: ones, tens, hundreds','Dietmar Rabich','CC BY-SA 4.0','Lübeck, Wissenschaftspfad, Abakus -- 2017 -- 0372.jpg'),
(101,10,'tape-measure','Рулетка','A tape measure','Длину измеряют в сантиметрах и метрах: сравнивают с единицей','Length is measured in centimetres and metres by comparing with a unit','Pastorius','CC BY 3.0','Plastic tape measure.jpg'),
(102,14,'fern-leaf','Лист папоротника','A fern leaf','Каждая часть листа повторяет форму целого — закономерность в природе','Each part of the leaf repeats the shape of the whole — a pattern in nature','Jan Willem Doornenbal','CC BY 2.0','Part of a leaf of a fern - Flickr - mededeler.jpg'),
(103,20,'sale-sign','Табличка со скидкой','A sale sign','Скидка выражается в процентах: «−50 %» значит половину цены','A discount is given in percent: “−50%” means half the price','Martin Abegglen','CC BY-SA 2.0','Sale sign.jpg'),
(104,21,'speedometer','Спидометр','A speedometer','Скорость — путь за единицу времени, км/ч','Speed is distance per unit of time, km/h','Bluescan','Public domain','Speedometer (kmh).JPG'),
(105,30,'truss-bridge','Железный ферменный мост','An iron truss bridge','Жёсткость моста даёт треугольник: его форма не «складывается»','The triangle gives the bridge its rigidity: its shape cannot collapse','Daniel Schwen','CC BY-SA 3.0','Chesterville iron truss bridge.jpg'),
(106,33,'tunduk','Тюндюк — купол юрты','The tunduk, the crown of a yurt','Круг, радиусы и дуги: купол юрты — готовая окружность с лучами-уыками','A circle with radii and arcs: the yurt’s crown is a ready-made circle with its rays of poles','Ada Awa','CC BY-SA 2.0','Түндүк.jpg'),
(107,34,'terrace-fields','Террасные поля','Terraced fields','Площадь участка находят, разбивая его на простые фигуры','The area of a plot is found by splitting it into simple shapes','Jialiang Gao','CC BY-SA 3.0','Terrace field yunnan china denoised.jpg'),
(108,35,'matryoshka','Матрёшки','Matryoshka dolls','Подобные фигуры: форма та же, размеры разные','Similar figures: the same shape, different sizes','Fanghong','CC BY-SA 3.0','Russian-Matroshka no bg.jpg'),
(109,37,'theodolite','Теодолит','A theodolite','Угол на вершину и расстояние дают высоту — через тангенс','The angle to the top and the distance give the height, through the tangent','Fst76','CC BY-SA 3.0','Askania Sekunden-Theodolit TU e 400.jpg'),
(110,43,'satellite-dish','Параболическая антенна','A parabolic satellite dish','Парабола собирает лучи в одной точке — фокусе','A parabola gathers rays at a single point — the focus','Ildar Sagdejev','CC BY-SA 4.0','2008-07-25 Satellite dish at NCCU.jpg'),
(111,47,'spiral-stairs','Лестница','A staircase','Ступени равномерно растут вверх — арифметическая прогрессия','The steps rise evenly — an arithmetic progression','J. Lunau','CC BY 3.0','Klausenturm Treppenhaus.jpg'),
(112,48,'origami','Оригами из сложенной бумаги','Folded-paper origami','Каждое сложение удваивает число слоёв — геометрическая прогрессия','Each fold doubles the number of layers — a geometric progression','Angie','CC BY 2.0','Origami ball.jpg'),
(113,66,'grain-silos','Зернохранилища-цилиндры','Cylindrical grain silos','Объём цилиндра — площадь основания, умноженная на высоту','The volume of a cylinder is base area times height','Leaflet','CC BY-SA 3.0','Ralls Texas Grain Silos 2010.jpg'),
(114,67,'sailboat','Парусная лодка','A sailboat','Ветер и течение — векторы: их складывают по правилу параллелограмма','Wind and current are vectors, added by the parallelogram rule','Ahunt','CC0','Hunter 29.5 sailboat Wind Lass 0970.jpg'),
(115,70,'combination-lock','Кодовый замок','A combination lock','Сколько комбинаций у замка? Считают правилом умножения','How many combinations does the lock have? Use the multiplication rule','Thegreenj','CC BY-SA 3.0','Masterpadlock.jpg'),
(200,7,'vegetable-stall','Овощной прилавок на рынке','A vegetable stall at a market','Цена за килограмм и общая стоимость: задачи на покупки решают на рынке каждый день','Price per kilogram and the total cost: shopping problems are solved at a market every day','David Wright','CC BY-SA 2.0','Vegetable Stall, Brigg Market - geograph.org.uk - 1725905.jpg'),
(201,15,'eggs-six','Шесть яиц в упаковке','Six eggs in a pack','Яйца в упаковке делятся на равные группы: 6 делится на 2 и на 3','Eggs in a pack split into equal groups: 6 is divisible by 2 and by 3','Evan-Amos','Public domain','6-Pack-Chicken-Eggs.jpg'),
(202,16,'measuring-cup','Мерный стакан','A measuring cup','Деления на стакане — доли: половина, треть, четверть','The marks on the cup are fractions: a half, a third, a quarter','Wikimedia Commons','Public domain','Simple Measuring Cup.jpg'),
(203,18,'kitchen-scale','Кухонные весы','A kitchen scale','Весы показывают десятичные дроби: 250,5 г','The scale shows decimals: 250.5 g','Ser Amantio di Nicolao','CC BY-SA 4.0','Escali digital kitchen scale.jpg'),
(204,22,'frozen-thermometer','Уличный термометр на морозе','An outdoor thermometer in frost','Температура ниже нуля — отрицательные числа','A temperature below zero is a negative number','August Geyler','CC BY-SA 4.0','Eingefrorenes Außenthermometer.jpg'),
(205,22,'elevator-negative-floors','Кнопки лифта с этажами ниже нуля','Elevator buttons with floors below zero','Подземные этажи нумеруют отрицательными числами','Underground floors are numbered with negative numbers','Tony Webster','CC BY 2.0','Elevator Negative Floor Numbers in Ireland (16785350923).jpg'),
(206,25,'balance-scale','Чашечные весы с гирями','A balance scale with weights','Уравнение — как равновесие: что сделали с одной чашей, делают и с другой','An equation is like a balance: whatever is done to one pan is done to the other','Wellcome Collection','CC BY 4.0','Folding balance and weights, with case. Wellcome L0012712.jpg'),
(207,29,'railway-tracks','Железнодорожные пути','Railway tracks','Рельсы — параллельные прямые: они не пересекаются','Rails are parallel lines: they never meet','Silvio Tanaka','CC BY 2.0','Sao Paulo Railway.jpg'),
(208,42,'fountain-arc','Струя фонтана','A fountain jet','Вода летит по параболе — графику квадратичной функции','The water follows a parabola, the graph of a quadratic function','Luk','CC BY-SA 3.0','Fontaine de l\'Etang de l\'Olivier Istres arc en ciel.jpg'),
(209,50,'sine-oscilloscope','Синусоида на экране осциллографа','A sine wave on an oscilloscope screen','Колебания описывает синус: график функции y = sin x','Oscillations are described by the sine: the graph of y = sin x','Pittigrilli','CC BY-SA 4.0','Sine wave 10 kHz displayed on analog oscilloscope.jpg'),
(210,53,'bacteria-colony','Колонии микробов на чашке Петри','Microbial colonies on a Petri dish','Колония делится и растёт: число клеток растёт по показательному закону','A colony divides and grows: the number of cells follows an exponential law','ArmanTaev','CC0','Microbial Christmas tree.jpg'),
(211,54,'seismograph','Сейсмограф','A seismograph','Силу землетрясений выражают логарифмической шкалой','The strength of earthquakes is expressed on a logarithmic scale','Wikimedia Commons','CC BY-SA 3.0','Kinemetrics seismograph.jpg'),
(212,62,'sulaiman-too-mosque','Мечеть на горе Сулайман-Тоо, Ош','The mosque on Sulaiman-Too mountain, Osh','Стены, крыша и пол здания — плоскости; их пересечения — прямые','Walls, roof and floor of a building are planes; their intersections are lines','Radosław Botev','CC BY 3.0 PL','Sulaiman-Too Mosque Osh Kyrgyzstan (1).jpg'),
(213,68,'compass-rose','Роза ветров на тротуаре','A compass rose on the pavement','Стороны света задают направления — как векторы','The cardinal directions give directions — like vectors','Artaxerxes','CC BY-SA 3.0','Compass rose Langdon Street downtown Montpelier VT August 2016.jpg'),
(214,69,'kg-license-plate','Номерной знак Кыргызстана','A Kyrgyz licence plate','Сколько номеров можно составить из цифр и букв? Считают правилом умножения','How many plates can be made from digits and letters? Use the multiplication rule','Dickelbers','CC BY 4.0','License plate Kyrgyzstan 02.jpg'),
(215,72,'roulette','Колесо рулетки','A roulette wheel','Каждый бросок независим от предыдущих: прошлые результаты не меняют шансы','Each spin is independent: past results do not change the odds','Håkan Dahlström','CC BY 2.0','Roulette wheel (5276348473).jpg'),
]
CSS = ('<style>.sp-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}'
       '.sp-card{margin:0;background:#fff;border:1px solid #deded9;min-width:0}.sp-card img{display:block;width:100%;height:170px;object-fit:cover}'
       '.sp-card figcaption{padding:9px 11px 11px;font-size:12.5px;line-height:1.5;color:#57575a}.sp-card small{display:block;margin-top:4px;color:#66666b;font-size:11.5px}'
       '.sp-card a{color:#2f6f5d}</style>')
E_ = lambda s: html.escape(s, quote=False)
cards = {}; reg = []
os.makedirs(ROOT + 'images/photos', exist_ok=True)
for k, ch, slug, ru, en, nr, ne, au, lic, fn in D:
    p = (SRC % k) if k<100 else ('/mnt/user-data/uploads/Downloads/atlas_mt2_%d.img' % (k-100) if k<200 else '/mnt/user-data/uploads/Downloads/atlas_mt3_%d.img' % (k-200))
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
        '\n\n## Фото глав математики (02.12.2026)\nWikimedia Commons, свободные лицензии; сжаты до ≤1400 px. Кыргызстанские кадры: гл. 1, 4, 11, 12, 33, 65.\n\n| Глава | Файл | Что | Автор | Лицензия | Источник |\n|---|---|---|---|---|---|\n' + '\n'.join(reg) + '\n')
