# -*- coding: utf-8 -*-
"""Реестр глав и блоков астрономии. PLANNED — главы, которых ещё нет."""
BLOCKS = [
 {'id': 'I', 'ru': 'Небо над нами', 'en': 'The sky above us', 'note_ru': 'Небесная сфера, суточное и годовое движение, время и календарь. Уровень — основы.', 'note_en': 'The celestial sphere, daily and yearly motion, time and calendar. Level — basics.'},
 {'id': 'II', 'ru': 'Луна и затмения', 'en': 'The Moon and eclipses', 'note_ru': 'Фазы Луны, приливы, солнечные и лунные затмения. Уровень — основы.', 'note_en': 'Lunar phases, tides, solar and lunar eclipses. Level — basics.'},
 {'id': 'III', 'ru': 'Солнечная система', 'en': 'The Solar System', 'note_ru': 'От Птолемея к Копернику, законы Кеплера, планеты, малые тела и происхождение системы. Уровень — основы и углублённо.', 'note_en': 'From Ptolemy to Copernicus, Kepler’s laws, planets, small bodies and the origin of the system. Level — basics and advanced.'},
 {'id': 'IV', 'ru': 'Солнце и звёзды', 'en': 'The Sun and stars', 'note_ru': 'Солнце, расстояния до звёзд, спектры, диаграмма Герцшпрунга — Рассела, жизнь и конец звёзд. Уровень — углублённо.', 'note_en': 'The Sun, distances to stars, spectra, the Hertzsprung–Russell diagram, the life and death of stars. Level — advanced.'},
 {'id': 'V', 'ru': 'Галактики и Вселенная', 'en': 'Galaxies and the Universe', 'note_ru': 'Млечный Путь, мир галактик, расширение Вселенной, тёмная материя, экзопланеты. Уровень — углублённо.', 'note_en': 'The Milky Way, the world of galaxies, the expanding Universe, dark matter, exoplanets. Level — advanced.'},
 {'id': 'VI', 'ru': 'Практика', 'en': 'Practice', 'note_ru': 'Телескопы, наблюдения невооружённым глазом, космонавтика. Уровень — основы.', 'note_en': 'Telescopes, naked-eye observing, spaceflight. Level — basics.'},
]
PLANNED = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26]
CHAPTERS = [
 ('01', '01-celestial-sphere.html', 'Небесная сфера и созвездия', 'The celestial sphere and constellations', 'Как мы видим небо: координаты на небесной сфере и созвездия.', 'How we see the sky: coordinates on the celestial sphere and constellations.', 'I'),
 ('02', '02-daily-motion.html', 'Суточное движение и широта места', 'Daily motion and your latitude', 'Почему звёзды ходят по кругу и как высота Полярной звезды выдаёт широту.', 'Why the stars circle and how the height of the Pole Star reveals latitude.', 'I'),
 ('03', '03-time-calendar.html', 'Время, календарь, часовые пояса', 'Time, calendar and time zones', 'Солнечное время, сутки, год, високосные годы и пояса.', 'Solar time, the day, the year, leap years and time zones.', 'I'),
 ('04', '04-sun-year.html', 'Годовое движение Солнца и времена года', 'The Sun’s yearly path and the seasons', 'Эклиптика, наклон оси Земли, равноденствия и солнцестояния.', 'The ecliptic, the Earth’s axial tilt, equinoxes and solstices.', 'I'),
 ('05', '05-moon-phases.html', 'Фазы Луны', 'Phases of the Moon', 'Почему Луна меняет вид и как по фазе узнать время.', 'Why the Moon changes shape and how its phase tells the time.', 'II'),
 ('06', '06-tides.html', 'Приливы', 'Tides', 'Как Луна и Солнце поднимают воду океанов.', 'How the Moon and the Sun raise the oceans.', 'II'),
 ('07', '07-eclipses.html', 'Солнечные и лунные затмения', 'Solar and lunar eclipses', 'Когда тень Луны падает на Землю, а тень Земли — на Луну.', 'When the Moon’s shadow falls on the Earth and the Earth’s on the Moon.', 'II'),
 ('08', '08-kepler.html', 'От Птолемея к Копернику. Законы Кеплера', 'From Ptolemy to Copernicus: Kepler’s laws', 'Модели мира и три закона движения планет.', 'Models of the world and the three laws of planetary motion.', 'III'),
 ('09', '09-terrestrial-planets.html', 'Планеты земной группы', 'The terrestrial planets', 'Меркурий, Венера, Земля и Марс.', 'Mercury, Venus, Earth and Mars.', 'III'),
 ('10', '10-giant-planets.html', 'Планеты-гиганты и их спутники', 'The giant planets and their moons', 'Юпитер, Сатурн, Уран, Нептун и их спутники.', 'Jupiter, Saturn, Uranus, Neptune and their moons.', 'III'),
 ('11', '11-small-bodies.html', 'Малые тела: астероиды, кометы, метеориты', 'Small bodies: asteroids, comets, meteorites', 'Пояс астероидов, кометы и «падающие звёзды».', 'The asteroid belt, comets and “shooting stars”.', 'III'),
 ('12', '12-origin-solar-system.html', 'Происхождение Солнечной системы', 'Origin of the Solar System', 'Газопылевое облако, протопланетный диск и рождение планет.', 'The gas–dust cloud, the protoplanetary disc and the birth of planets.', 'III'),
 ('13', '13-sun.html', 'Солнце: строение и активность', 'The Sun: structure and activity', 'Ядро, фотосфера, пятна и космическая погода.', 'The core, the photosphere, spots and space weather.', 'IV'),
 ('14', '14-star-distances.html', 'Расстояния до звёзд', 'Distances to the stars', 'Параллакс, световой год и парсек.', 'Parallax, the light-year and the parsec.', 'IV'),
 ('15', '15-star-light.html', 'Светимость, цвет и спектры звёзд', 'Luminosity, colour and spectra of stars', 'Звёздные величины, температура и спектральные классы.', 'Magnitudes, temperature and spectral classes.', 'IV'),
 ('16', '16-hr-diagram.html', 'Диаграмма Герцшпрунга — Рассела', 'The Hertzsprung–Russell diagram', 'Карта звёзд: главная последовательность, гиганты и карлики.', 'A map of stars: the main sequence, giants and dwarfs.', 'IV'),
 ('17', '17-star-life.html', 'Жизнь звёзд', 'The life of stars', 'От газового облака до красного гиганта.', 'From a gas cloud to a red giant.', 'IV'),
 ('18', '18-star-end.html', 'Конец звезды', 'The end of a star', 'Белые карлики, нейтронные звёзды и чёрные дыры.', 'White dwarfs, neutron stars and black holes.', 'IV'),
 ('19', '19-milky-way.html', 'Млечный Путь', 'The Milky Way', 'Наша галактика, её форма, размеры и положение Солнца.', 'Our galaxy, its shape, size and the Sun’s place in it.', 'V'),
 ('20', '20-galaxies.html', 'Мир галактик', 'The world of galaxies', 'Типы галактик, скопления и Местная группа.', 'Types of galaxies, clusters and the Local Group.', 'V'),
 ('21', '21-expanding-universe.html', 'Расширение Вселенной', 'The expanding Universe', 'Закон Хаббла и Большой взрыв.', 'Hubble’s law and the Big Bang.', 'V'),
 ('22', '22-dark-matter.html', 'Тёмная материя и тёмная энергия', 'Dark matter and dark energy', 'Скрытая масса галактик и ускоренное расширение.', 'The hidden mass of galaxies and accelerating expansion.', 'V'),
 ('23', '23-exoplanets.html', 'Экзопланеты и поиск жизни', 'Exoplanets and the search for life', 'Как находят планеты у других звёзд.', 'How planets around other stars are found.', 'V'),
 ('24', '24-telescopes.html', 'Телескопы и приборы', 'Telescopes and instruments', 'Линзы, зеркала, обсерватории и спектрографы.', 'Lenses, mirrors, observatories and spectrographs.', 'VI'),
 ('25', '25-naked-eye.html', 'Наблюдения невооружённым глазом', 'Naked-eye observing', 'Карта неба и тёмное небо Кыргызстана.', 'The sky map and Kyrgyzstan’s dark skies.', 'VI'),
 ('26', '26-spaceflight.html', 'Космонавтика', 'Spaceflight', 'От Гагарина до наших дней.', 'From Gagarin to the present day.', 'VI'),
]
