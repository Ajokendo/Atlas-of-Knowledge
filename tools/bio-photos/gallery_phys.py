#!/usr/bin/env python3
"""Фотогалереи в главах физики (02.12.2026). Вход: /mnt/user-data/uploads/Downloads/atlas_ph_<k>.img (Commons)."""
import os, glob, html
from PIL import Image
from urllib.parse import quote
ROOT = '/home/claude/atlas-of-knowledge/physics/'
SRC = '/mnt/user-data/uploads/Downloads/atlas_ph_%d.img'
# k, глава, slug, ru, en, подпись ru, подпись en, автор, лицензия, файл на Commons
D = [
(0,1,'yurt-song-kul','Юрты в долине Сон-Куль','Yurts in the Song-Kul valley','Лагерь чабана: юрта — инженерное сооружение из дерева и войлока, созданное для ветра и холода','A shepherd’s camp: the yurt is an engineered structure of wood and felt, made for wind and cold','Myrzabek Ozubekov','CC BY-SA 4.0','SK yurt camp (1 of 1)-8.jpg'),
(1,1,'yurt-karakul','Юрта у озера Каракуль','A yurt by Lake Karakul','Физика объясняет, почему круглая юрта устойчива к ветру','Physics explains why the round yurt stands up to the wind','Preston Rhea','CC BY-SA 2.0','Kyrgyz Yurt at Karakul Lake.jpg'),
(2,2,'snowflake','Снежинка под микроскопом','A snowflake under the microscope','Кристалл льда: шестилучевая симметрия отражает строение молекул воды','An ice crystal: its six-fold symmetry reflects the arrangement of water molecules','Janeklass','CC BY 4.0','Fernlike stellar dendrite snowflake, brightfield, focus stack.jpg'),
(3,3,'rider-tien-shan','Всадник в горах Тянь-Шаня','A rider in the Tien Shan','Лошадь и всадник: сила, трение и движение по склону (горы южнее Бишкека)','Horse and rider: force, friction and motion on a slope (mountains south of Bishkek)','Thomas Depenbusch (Depi)','CC BY 2.0','Kyrgyzstan (6052093045).jpg'),
(4,4,'aneroid-barometer','Барометр-анероид','An aneroid barometer','Прибор измеряет атмосферное давление по деформации металлической коробки','The instrument measures air pressure by the deformation of a sealed metal capsule','Wikimedia Commons (public domain)','Public domain','Modern Aneroid Barometer.jpg'),
(5,4,'iceberg','Айсберг','An iceberg','Лёд плавает, выступая над водой лишь частью: закон Архимеда','Ice floats with only a part above water: Archimedes’ principle','IlyaHaykinson','CC BY 2.0','Glacial iceberg in Argentina.jpg'),
(6,5,'harbour-cranes','Портовые краны','Harbour cranes','Подъём груза: работа силы тяжести и мощность двигателя крана','Lifting a load: the work against gravity and the power of the crane motor','CEphoto, Uwe Aranas','CC BY-SA 3.0','Dalian Liaoning China Crane-booms-in-Dalian-harbour-01.jpg'),
(7,6,'well-sweep','Колодец с воротом','A hand-dug well','Ворот и блок — простые механизмы, облегчающие подъём воды','A windlass and a pulley are simple machines that make lifting water easier','Cataclasite','CC BY-SA 3.0','Well.handdug.mali.jpg'),
(8,6,'pulley','Блок над колодцем','A pulley over a well','Неподвижный блок меняет направление силы','A fixed pulley changes the direction of the force','ezhuttukari','CC BY-SA 3.0','Water well Pulley.jpg'),
(9,7,'sprinters','Спринтеры на дорожке','Sprinters on the track','Скорость, ускорение, старт: кинематика в спорте','Speed, acceleration and the start: kinematics in sport','Staff Sgt. Christopher Griffin, U.S. Air Force','Public domain','Defense.gov photo essay 110517-F-3646G-224.jpg'),
(10,8,'thermometer','Медицинский термометр','A clinical thermometer','Столбик ртути или спирта расширяется при нагревании: так устроена шкала температуры','The liquid column expands on heating — this is how a temperature scale works','Menchi','CC BY-SA 3.0','Clinical thermometer 38.7.JPG'),
(11,9,'yurt-chongaryk','Юрта у подножия холма','A yurt at the foot of a hill','Войлок — хороший теплоизолятор: он замедляет теплопередачу (Чонгарык близ Бишкека)','Felt is a good thermal insulator: it slows heat transfer (Chongaryk near Bishkek)','Nichelle Anderson, U.S. Air Force','Public domain','Traditional Kyrgyz nomadic Yurt.jpg'),
(12,10,'issyk-kul-shore','Северный берег Иссык-Куля','The northern shore of Issyk-Kul','Большая масса воды нагревается и остывает медленно — поэтому озеро не замерзает','A large mass of water warms and cools slowly, which is why the lake does not freeze','Thomas Depenbusch (Depi)','CC BY 2.0','Kyrgyzstan (6052644436).jpg'),
(13,11,'steam','Пар над кастрюлей','Steam over a pot','Кипение: вода получает теплоту и переходит в пар','Boiling: water absorbs heat and turns into steam','W.carter','CC0','Steam-boiling green asparagus.jpg'),
(14,12,'steam-locomotive','Паровоз','A steam locomotive','Тепловой двигатель: пар совершает работу и толкает поршни','A heat engine: steam does work and pushes the pistons','Geof Sheppard','CC BY-SA 4.0','Minehead 7828 Jubilee Express.jpg'),
(15,13,'weather-station','Метеостанция','A weather station','Датчики измеряют температуру, влажность, ветер и давление','Sensors measure temperature, humidity, wind and pressure','Scott Bauer, USDA','Public domain','Weather Station USDA.jpg'),
(16,14,'static-slide','Волосы на электризованной горке','Hair standing up on a slide','Одноимённо заряженные волосы отталкиваются друг от друга','Like-charged hairs repel one another','Ken Bosma','CC BY 2.0','Static slide.jpg'),
(17,14,'lightning','Молния над озером','Lightning over a lake','Огромный электрический разряд между облаком и землёй','A huge electric discharge between cloud and ground','JJ Harrison','CC BY-SA 3.0','Sheet Lightning over Mt Wellington.jpg'),
(18,15,'plasma-ball','Плазменный шар','A plasma ball','Нити разряда тянутся вдоль линий электрического поля','The discharge filaments follow the electric field','Chocolateoak','CC BY-SA 3.0','Plasma Ball (short exposure).jpg'),
(19,16,'kyzyl-kopuro-pylon','Опора ЛЭП у железной дороги (Кызыл-Копуро)','A power-line pylon beside a railway (Kyzyl-Kopuro)','Электрическая цепь в большом масштабе: провода связывают станции и города (Иссык-Кульская область)','An electric circuit on a large scale: wires link power plants and towns (Issyk-Kul region)','Nikolai Bulykin','CC BY-SA 4.0','Кызыл-Копуро, мост и опора.jpg'),
(20,17,'multimeter','Мультиметр','A multimeter','Прибор измеряет напряжение, силу тока и сопротивление','The instrument measures voltage, current and resistance','Javiereduturcios','CC BY-SA 3.0','Turn the multimeter on.jpg'),
(21,18,'electricity-meter','Счётчики электроэнергии','Electricity meters','Счётчик показывает работу тока в киловатт-часах','The meter shows the work of the current in kilowatt-hours','Asurnipal','CC BY-SA 4.0','Kos-Kos city-Electricity meter-01ASD.jpg'),
(22,19,'copper-electrolysis','Кристаллы меди после электролиза','Copper crystals from electrolysis','Ток в растворе соли переносит ионы меди, и металл оседает на электроде','Current in a salt solution carries copper ions, and the metal deposits on the electrode','范皓程','CC0','Copper crystals obtained by electrolysis.jpg'),
(23,20,'hv-sign','Знак «Высокое напряжение»','A “High voltage” warning sign','Знаки напоминают: близость к линиям и подстанциям смертельно опасна','Warning signs remind us that going near lines and substations can be deadly','Timberwind','Public domain','High voltage warning sign Beromuenster.JPG'),
(24,21,'compass','Компас','A compass','Стрелка-магнит поворачивается вдоль магнитного поля Земли','The magnetic needle turns along the Earth’s magnetic field','Evan-Amos','Public domain','Plastic-compass.jpg'),
(25,21,'iron-filings','Железные опилки в поле магнита','Iron filings in a magnetic field','Опилки выстраиваются вдоль линий магнитного поля','The filings line up along the magnetic field lines','Wikimedia Commons','CC BY-SA 3.0','Field of magnetised iron filings.jpg'),
(26,22,'maglev','Поезд на магнитной подушке','A maglev train','Электромагниты поднимают и толкают состав без колёс (Шанхай)','Electromagnets lift and propel the train with no wheels (Shanghai)','Alex Needham','Public domain','A maglev train coming out, Pudong International Airport, Shanghai.jpg'),
(27,25,'pendulum','Маятник','A pendulum','Колебания с постоянным периодом','Oscillations with a steady period','Chase Bohannon','CC0','Pendulum (Chase Bohannon).jpg'),
(28,26,'ripple-tank','Волны в волновой ванне','Waves in a ripple tank','Круговые волны от точечного источника','Circular waves from a point source','Psgs123xyz','CC0','Spherical Reflection of Waves with the focus as observed in the Ripple Tank Experiment.jpg'),
(29,27,'temir-ooz-komuz','Кыргызский темир-оозкомуз','A Kyrgyz temir ooz komuz (jaw harp)','Язычок колеблется — и звук обретает высоту; рот служит резонатором','The reed vibrates and the sound gains its pitch; the mouth acts as a resonator','Byimyrza','Public domain','Изображение 004.jpg'),
(30,28,'burana-tower','Башня Бурана','The Burana Tower','Древний минарет в Чуйской долине: высота башни уменьшилась из-за землетрясений','An ancient minaret in the Chuy valley, shortened over the centuries by earthquakes','Thomas Depenbusch (Depi)','CC BY 2.0','Kyrgyzstan (36171025581).jpg'),
(31,29,'solar-eclipse','Полное солнечное затмение','A total solar eclipse','Луна закрывает Солнце: тень падает на Землю (1999)','The Moon covers the Sun and its shadow falls on Earth (1999)','Luc Viatour','CC BY-SA 3.0','Solar eclipse 1999 4.jpg'),
(32,29,'sundial','Солнечные часы','A sundial','Тень гномона показывает время','The gnomon’s shadow tells the time','Charlie from UK','CC BY 2.0','Sundial (that seemed to be in shadow even on a sunny day!) (7434806728).jpg'),
(33,30,'mirror-lake','Озеро-зеркало','A mirror-like lake','Гладкая вода даёт чёткое отражение: угол падения равен углу отражения','Calm water gives a sharp reflection: the angle of incidence equals the angle of reflection','Jenny from Taipei','CC BY 2.0','Mirror Lake - Southland.jpg'),
(34,31,'rainbow','Радуга','A rainbow','Свет преломляется и разлагается в капле воды на цвета','Light refracts in a water drop and splits into colours','Askarbek','CC BY-SA 3.0','May 2012 Rainbow - panoramio.jpg'),
(35,32,'human-eye','Человеческий глаз','A human eye','Зрачок меняет размер, регулируя поток света к сетчатке','The pupil changes size, controlling how much light reaches the retina','Qirille','CC BY-SA 4.0','Human eye close up 2.jpg'),
(36,33,'horse-cart','Дунганское село Миляньфан','The Dungan village of Milyanfan','Повозка на сельской улице: сила тяги и инерция (Чуйская долина)','A cart on a village street: pulling force and inertia (Chuy valley)','Vmenkov','CC BY-SA 3.0','E7998-Milyanfan-village-street.jpg'),
(37,33,'soyuz-launch','Старт «Союза»','A Soyuz launch','Реактивная тяга: газы выбрасываются вниз, ракета движется вверх','Jet thrust: gases are expelled downward and the rocket moves up','Bill Ingalls, NASA','Public domain','Soyuz TMA-5 launch.jpg'),
(38,34,'newtons-cradle','Колыбель Ньютона','Newton’s cradle','Импульс передаётся от шара к шару','Momentum passes from ball to ball','Sheila Sund','CC BY 2.0','Newton\'s Cradle (15221366308).jpg'),
(39,35,'skater','Фигурист в вращении','A figure skater','Прижимая руки, фигурист вращается быстрее: сохранение момента импульса','Pulling the arms in makes the skater spin faster: conservation of angular momentum','deerstop','CC0','2011 World Figure Skating Championships.jpg'),
(40,36,'iss-kyrgyzstan','Кыргызстан из космоса','Kyrgyzstan from space','Снимок с борта МКС: Тянь-Шань и озеро — вид с высоты орбиты ≈ 400 км','A photograph from the ISS: the Tien Shan and a lake seen from an altitude of about 400 km','NASA / ISS crew','Public domain','ISS036-E-9717 - View of Kyrgyzstan.jpg'),
(41,37,'roller-coaster','Американские горки','A roller coaster','Потенциальная энергия на вершине переходит в кинетическую','Potential energy at the top turns into kinetic energy','David Clayton Ellsworth','CC BY-SA 4.0','Roller coaster, North Korea 01.jpg'),
(42,38,'iss-kyrgyzstan-2','Горы Кыргызстана со снегом','Snow-covered mountains of Kyrgyzstan','Снимок с МКС: яркий снег отражает почти весь свет Солнца','An ISS photograph: bright snow reflects most of the sunlight','NASA / ISS crew','Public domain','ISS006-E-50447 - View of Kyrgyzstan.jpg'),
(43,39,'noble-gas-tubes','Светящиеся трубки с газами','Glowing gas-discharge tubes','Атомы каждого газа излучают свои линии спектра','Atoms of each gas emit their own spectral lines','Alchemist-hp (www.pse-mendelejew.de)','CC BY-SA 2.0 de','Edelgase in Entladungsroehren.jpg'),
(44,40,'geiger-counter','Счётчик Гейгера','A Geiger counter','Прибор регистрирует ионизирующее излучение','The instrument detects ionising radiation','Boffy b','CC BY-SA 3.0','Geiger counter.jpg'),
(45,41,'cooling-towers','Градирни атомной электростанции','Cooling towers of a nuclear power plant','Тепло ядерной реакции превращают в пар и электричество (Кофрентес, Испания)','The heat of the nuclear reaction becomes steam and electricity (Cofrentes, Spain)','Wikimedia Commons','CC BY-SA 3.0','Cofrentes nuclear power plant cooling towers.jpg'),
(46,42,'saturn','Сатурн','Saturn','Снимок межпланетной станции «Кассини»','A photograph from the Cassini spacecraft','NASA/JPL/Space Science Institute','Public domain','Saturn from Cassini Orbiter (2004-10-06).jpg'),
(47,43,'central-tien-shan','Центральный Тянь-Шань из космоса','The central Tien Shan from space','Хребты Тянь-Шаня видны с борта МКС: вид сверху помогает изучать горы','The Tien Shan ranges seen from the ISS: a view from above helps study mountains','ISS Expedition 27 crew','Public domain','Central Tien Shan, China.JPG'),
(48,44,'hot-air-balloon','Воздушный шар','A hot air balloon','Нагретый воздух менее плотен, шар поднимается','Heated air is less dense, so the balloon rises','Benh Lieu Song','CC BY-SA 3.0','Cappadocia Balloon Inflating Wikimedia Commons.JPG'),
(49,45,'capacitors','Электролитические конденсаторы','Electrolytic capacitors','Конденсатор накапливает заряд и энергию электрического поля','A capacitor stores charge and the energy of the electric field','Elcap','CC0','Electrolytic capacitors-P1090328.JPG'),
(50,46,'aurora','Полярное сияние','An aurora','Заряженные частицы солнечного ветра движутся вдоль магнитных линий Земли','Charged particles from the solar wind follow the Earth’s magnetic field lines','U.S. Air Force','Public domain','Aurora borealis over Eielson Air Force Base, Alaska.jpg'),
(51,47,'substation','Электрическая подстанция','An electrical substation','Трансформаторы меняют напряжение переменного тока','Transformers change the voltage of alternating current','CEphoto, Uwe Aranas','CC BY-SA 3.0','Taipei Taiwan Electrical-Substation-at-Taipei-Zoo-South-Station-01.jpg'),
(52,48,'radio-telescope','Радиотелескоп','A radio telescope','Параболическая антенна собирает радиоволны из космоса','A parabolic dish collects radio waves from space','Steve Jurvetson','CC BY 2.0','Radio telescope The Dish.jpg'),
(53,49,'gps-satellite','Спутник GPS','A GPS satellite','Часы на спутниках идут иначе, чем на Земле: учтены поправки теории относительности','Satellite clocks run differently from clocks on Earth, so relativity corrections are applied','U.S. Air Force','Public domain','GPS Block IIIA.jpg'),
(54,24,'toktogul-reservoir','Токтогульское водохранилище из космоса','The Toktogul Reservoir from space','Водохранилище в Тянь-Шане питает каскад ГЭС, дающих около 90 % электричества страны','The Tien Shan reservoir feeds the cascade of hydro plants that supplies about 90% of the country’s electricity','NASA Johnson Space Center','Public domain','Toktogul Reservoir, an artificial lake located in Kyrgyzstan\'s portion of the Tian Shan mountain range (iss074e0825692).jpg'),
(55,23,'induction-cooktop','Индукционная плита','An induction cooktop','Переменное магнитное поле катушки наводит токи в дне кастрюли — и она нагревается','The coil’s alternating magnetic field induces currents in the pot’s base and heats it','Grillo','CC BY-SA 3.0','Induktionshäll.JPG'),
]
CSS = ('<style>.sp-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}'
       '.sp-card{margin:0;background:#fff;border:1px solid #deded9;min-width:0}.sp-card img{display:block;width:100%;height:170px;object-fit:cover}'
       '.sp-card figcaption{padding:9px 11px 11px;font-size:12.5px;line-height:1.5;color:#57575a}.sp-card small{display:block;margin-top:4px;color:#66666b;font-size:11.5px}'
       '.sp-card a{color:#2f6f5d}</style>')
E_ = lambda s: html.escape(s, quote=False)
cards = {}; reg = []
os.makedirs(ROOT + 'images/photos', exist_ok=True)
for k, ch, slug, ru, en, nr, ne, au, lic, fn in D:
    p = SRC % k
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
    reg.append(f'| {ch} | `physics/images/photos/{slug}.jpg` | {en} | {au} | {lic} | {url} |')
for ch, L in sorted(cards.items()):
    p = glob.glob(ROOT + f'chapters/{ch:02d}-*.html')[0]
    t = open(p, encoding='utf-8').read()
    if 'sp-gallery' in t: print('уже есть', ch); continue
    k = t.index('<section class="section" id="sources"')
    sec = (f'{CSS}<section class="section" id="photos"><h2><span data-l="ru">Фото</span><span data-l="en">Photos</span></h2>'
           f'<p><span data-l="ru">Настоящие фотографии из Wikimedia Commons: подпись называет автора и лицензию.</span><span data-l="en">Real photographs from Wikimedia Commons; each caption names the author and the licence.</span></p>'
           f'<div class="sp-gallery">{"".join(L)}</div></section>\n')
    open(p, 'w', encoding='utf-8').write(t[:k] + sec + t[k:]); print('галерея', ch, len(L))
if reg:
    open(ROOT + 'IMAGE_SOURCES.md', 'a', encoding='utf-8').write(
        '\n\n## Фото глав физики (02.12.2026)\nWikimedia Commons, свободные лицензии; сжаты до ≤1400 px. Кыргызстанские кадры: гл. 1, 3, 9, 10, 16, 24, 28, 33, 36, 38, 43 (и комуз в гл. 27).\n\n| Глава | Файл | Что | Автор | Лицензия | Источник |\n|---|---|---|---|---|---|\n' + '\n'.join(reg) + '\n')
