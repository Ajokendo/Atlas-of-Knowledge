# -*- coding: utf-8 -*-
from h5 import *
from JSLIB import JSL

lab1 = model(1, 'ДВЕ ЩЕЛИ: ИНТЕРФЕРЕНЦИЯ', 'TWO SLITS: INTERFERENCE', 'inSvg', '0 0 600 250',
  slider('iw', 'Длина волны света', 'Wavelength of light', 400, 750, 10, 550) + slider('ds', 'Расстояние между щелями', 'Distance between the slits', 0.1, 0.5, 0.01, 0.2) + slider('il', 'Расстояние до экрана', 'Distance to the screen', 1, 5, 0.5, 2),
  stats([('iD', 'Расстояние между полосами Δy = λ·L/d', 'Distance between fringes Δy = λ·L/d'), ('iA', 'Угол первого максимума', 'Angle of the first maximum')]),
  'inFb', 'Схема условная: картина на экране шириной 40 мм; щели очень узкие, углы малы.',
  'A schematic drawing: the pattern on a screen 40 mm wide; the slits are very narrow and the angles small.')
s1 = section('interference', 'Интерференция: свет плюс свет может дать темноту', 'Interference: light plus light can give darkness',
 bd('<p>Свет — волна, и волны складываются. Если от двух узких щелей до точки экрана путь отличается на целое число длин волн, горбы совпадают и получается светлая полоса; если на полдлины волны — горб ложится на впадину и получается тёмная. Так в 1801 году Томас Юнг доказал волновую природу света. Расстояние между полосами тем больше, чем длиннее волна и чем ближе друг к другу щели.</p>',
    '<p>Light is a wave and waves add up. If the paths from two narrow slits to a point of the screen differ by a whole number of wavelengths the crests coincide and a bright fringe appears; if by half a wavelength a crest meets a trough and the fringe is dark. In 1801 Thomas Young proved the wave nature of light this way. The farther apart the fringes, the longer the wave and the closer the slits.</p>')
 + formula('d·sin θ = m·λ (максимум),   Δy ≈ λ·L / d', 'm = 0, ±1, ±2, … — порядок максимума; формула верна при малых углах', 'm = 0, ±1, ±2, … is the order of the maximum; the formula holds for small angles'),
 lab1)

lab2 = model(2, 'ДИФРАКЦИОННАЯ РЕШЁТКА', 'THE DIFFRACTION GRATING', 'grSvg', '0 0 600 250',
  slider('gw', 'Длина волны света', 'Wavelength of light', 400, 750, 10, 550) + slider('gl', 'Число штрихов на 1 мм', 'Lines per millimetre', 100, 700, 25, 300),
  stats([('gP', 'Период решётки d', 'Period of the grating d'), ('gA', 'Угол 1-го порядка', 'Angle of the 1st order'), ('gM', 'Всего пятен (с нулевым)', 'Total spots (with the zeroth)')]),
  'grFb', 'Схема условная: лучи показаны до экрана; порядок m — номер максимума справа и слева от центрального.',
  'A schematic drawing: the rays are shown up to the screen; the order m is the number of the maximum to the right and left of the central one.')
s2 = section('grating', 'Дифракционная решётка и компакт-диск', 'The diffraction grating and the compact disc',
 bd('<p>Решётка — множество щелей с одинаковым периодом <em>d</em>. Максимумы получаются очень резкими, а положение зависит от длины волны: <em>d·sin θ = m·λ</em>. Поэтому белый свет раскладывается в спектр: фиолетовый отклоняется меньше, красный больше. Максимальный порядок ограничен: <em>sin θ</em> не больше 1, значит <em>m ≤ d/λ</em>.</p>',
    '<p>A grating is a great number of slits with the same period <em>d</em>. The maxima are very sharp and their position depends on the wavelength: <em>d·sin θ = m·λ</em>. So white light is split into a spectrum: violet is deflected less and red more. The highest order is limited: <em>sin θ</em> cannot exceed 1 so <em>m ≤ d/λ</em>.</p>')
 + formula('d = 1 / N (N — штрихов на метр),   d·sin θ = m·λ,   m ≤ d / λ', 'на компакт-диске дорожки идут с шагом около 1,6 мкм — это 625 штрихов на мм', 'on a compact disc the tracks have a pitch of about 1.6 µm — that is 625 lines per mm'),
 lab2)

lab3 = model(3, 'ПОЛЯРИЗАЦИЯ: ЗАКОН МАЛЮСА', 'POLARISATION: MALUS’S LAW', 'poSvg', '0 0 600 250',
  slider('pa', 'Угол между осями двух поляроидов', 'Angle between the axes of two polarisers', 0, 90, 1, 45),
  stats([('pB', 'После первого поляроида', 'After the first polariser'), ('pC', 'После второго поляроида', 'After the second polariser')]),
  'poFb', 'Схема условная: неполяризованный свет принят за 100%; потерь в стекле нет.',
  'A schematic drawing: unpolarised light is taken as 100%; there are no losses in the glass.')
s3 = section('polarisation', 'Поляризация света', 'The polarisation of light',
 bd('<p>Свет — поперечная волна: электрическое поле колеблется поперёк луча. В обычном свете направления колебаний любые. Поляроид пропускает только колебания вдоль своей оси, и неполяризованный свет теряет половину. Второй поляроид под углом θ пропускает долю <em>cos²θ</em> — при 90° свет гаснет совсем. Отражённый от воды блик поляризован в основном горизонтально, поэтому очки с вертикальной осью его гасят.</p>',
    '<p>Light is a transverse wave: the electric field oscillates across the ray. In ordinary light the directions are arbitrary. A polariser passes only oscillations along its axis and unpolarised light loses a half. A second polariser at an angle θ passes the fraction <em>cos²θ</em> — at 90° the light goes out completely. A glare reflected from water is polarised mostly horizontally so glasses with a vertical axis cut it.</p>')
 + formula('I₁ = I₀ / 2 (неполяризованный свет),   I₂ = I₁·cos²θ', 'закон Малюса', 'Malus’s law'),
 lab3)

tasks = [
 task(1, 'Расстояние между полосами', 'Distance between fringes', 'Свет с λ = 600 нм падает на две щели на расстоянии 0,3 мм друг от друга. Экран в 1,5 м. Найдите расстояние между соседними светлыми полосами.', 'Light with λ = 600 nm falls on two slits 0.3 mm apart. The screen is 1.5 m away. Find the distance between neighbouring bright fringes.',
  'λ = 6·10⁻⁷ м, d = 3·10⁻⁴ м, L = 1,5 м', 'λ = 6·10⁻⁷ m, d = 3·10⁻⁴ m, L = 1.5 m', 'Δy = λ·L / d = 6·10⁻⁷ · 1,5 / 3·10⁻⁴ = 3·10⁻³ м.', 'Δy = λ·L / d = 6·10⁻⁷ · 1.5 / 3·10⁻⁴ = 3·10⁻³ m.', '3 мм.', '3 mm.', True),
 task(2, 'Длина волны по полосам', 'Wavelength from the fringes', 'Расстояние между полосами 2,2 мм, щели на расстоянии 0,5 мм, экран в 2 м. Найдите длину волны.', 'The distance between fringes is 2.2 mm, the slits are 0.5 mm apart, the screen is 2 m away. Find the wavelength.',
  'Δy = 2,2·10⁻³ м, d = 5·10⁻⁴ м, L = 2 м', 'Δy = 2.2·10⁻³ m, d = 5·10⁻⁴ m, L = 2 m', 'λ = Δy·d / L = 2,2·10⁻³ · 5·10⁻⁴ / 2 = 5,5·10⁻⁷ м.', 'λ = Δy·d / L = 2.2·10⁻³ · 5·10⁻⁴ / 2 = 5.5·10⁻⁷ m.', '550 нм — зелёный свет.', '550 nm — green light.'),
 task(3, 'Угол на решётке', 'An angle on a grating', 'Решётка имеет 500 штрихов на 1 мм. На неё падает свет с λ = 600 нм. Под каким углом виден максимум 1-го порядка?', 'A grating has 500 lines per mm. Light with λ = 600 nm falls on it. At what angle is the first-order maximum seen?',
  'd = 1 мм / 500 = 2·10⁻⁶ м', 'd = 1 mm / 500 = 2·10⁻⁶ m', 'sin θ = m·λ / d = 6·10⁻⁷ / 2·10⁻⁶ = 0,3.<br>θ = arcsin 0,3 ≈ 17,5°.', 'sin θ = m·λ / d = 6·10⁻⁷ / 2·10⁻⁶ = 0.3.<br>θ = arcsin 0.3 ≈ 17.5°.', 'около 17,5°.', 'about 17.5°.'),
 task(4, 'Сколько порядков', 'How many orders', 'Для той же решётки (d = 2 мкм) и λ = 600 нм найдите наибольший порядок и общее число светлых пятен.', 'For the same grating (d = 2 µm) and λ = 600 nm find the highest order and the total number of bright spots.',
  'm ≤ d / λ', 'm ≤ d / λ', 'd / λ = 2·10⁻⁶ / 6·10⁻⁷ ≈ 3,33, значит m = 3.<br>Пятен: порядки −3…+3, всего 7.', 'd / λ = 2·10⁻⁶ / 6·10⁻⁷ ≈ 3.33 so m = 3.<br>Spots: orders −3…+3, 7 in all.', 'наибольший порядок 3; всего 7 пятен.', 'the highest order is 3; 7 spots in all.'),
 task(5, 'Закон Малюса', 'Malus’s law', 'Поляризованный свет интенсивностью 80 Вт/м² падает на поляроид, ось которого повёрнута на 60° к направлению поляризации. Какова интенсивность за ним?', 'Polarised light of intensity 80 W/m² falls on a polariser whose axis is rotated by 60° to the direction of polarisation. What is the intensity behind it?',
  'I₀ = 80 Вт/м², θ = 60°', 'I₀ = 80 W/m², θ = 60°', 'I = I₀·cos²θ = 80 · (0,5)² = 80 · 0,25 = 20 Вт/м².', 'I = I₀·cos²θ = 80 · (0.5)² = 80 · 0.25 = 20 W/m².', '20 Вт/м².', '20 W/m².'),
 task(6, 'Два поляроида', 'Two polarisers', 'Обычный свет проходит два поляроида, оси которых образуют угол 30°. Какая доля света пройдёт?', 'Ordinary light passes two polarisers whose axes make an angle of 30°. What fraction of the light gets through?',
  'θ = 30°, cos²30° = 0,75', 'θ = 30°, cos²30° = 0.75', 'После первого: 1/2 = 0,5.<br>После второго: 0,5 · 0,75 = 0,375.', 'After the first: 1/2 = 0.5.<br>After the second: 0.5 · 0.75 = 0.375.', '37,5% (при 90° было бы 0).', '37.5% (at 90° it would be 0).'),
]

quiz = [
 qz('Когда на экране от двух щелей получается светлая полоса?', 'Разность путей — целое число длин волн', 'Разность путей — полволны', 'Разность путей равна нулю только', 'Горбы совпадают с горбами.',
    'When does a bright fringe appear on the screen from two slits?', 'The path difference is a whole number of wavelengths', 'The path difference is half a wavelength', 'Only when the path difference is zero', 'Crests coincide with crests.'),
 qz('Как изменятся расстояния между полосами, если взять красный свет вместо синего?', 'Увеличатся', 'Уменьшатся', 'Не изменятся', 'Δy = λL/d, а у красного λ больше.',
    'How do the fringe distances change if red light is used instead of blue?', 'They increase', 'They decrease', 'They do not change', 'Δy = λL/d and red has the larger λ.'),
 qz('Что даёт дифракционная решётка с белым светом?', 'Спектр', 'Только тёмные полосы', 'Только один луч', 'Для каждой λ — свой угол.',
    'What does a diffraction grating give with white light?', 'A spectrum', 'Only dark fringes', 'Just one ray', 'Each λ has its own angle.'),
 qz('Какой цвет решётка отклоняет сильнее всего?', 'Красный', 'Фиолетовый', 'Зелёный', 'sin θ = mλ/d: больше λ — больше угол.',
    'Which colour does a grating deflect the most?', 'Red', 'Violet', 'Green', 'sin θ = mλ/d: the larger λ the larger the angle.'),
 qz('Почему компакт-диск переливается радугой?', 'Дорожки работают как дифракционная решётка', 'В нём краска всех цветов', 'Он нагревается', 'Шаг дорожек около 1,6 мкм, как у длины волны света.',
    'Why does a compact disc shine with rainbow colours?', 'The tracks work as a diffraction grating', 'It has paint of all colours', 'It heats up', 'The track pitch is about 1.6 µm, close to the wavelength of light.'),
 qz('Что доказывает поляризация света?', 'Что свет — поперечная волна', 'Что свет — продольная волна', 'Что свет не имеет энергии', 'Колебания поля идут поперёк луча.',
    'What does the polarisation of light prove?', 'That light is a transverse wave', 'That light is a longitudinal wave', 'That light has no energy', 'The field oscillates across the ray.'),
 qz('Оси двух поляроидов перпендикулярны. Что за ними?', 'Темнота', 'Половина света', 'Весь свет', 'cos²90° = 0.',
    'The axes of two polarisers are perpendicular. What is behind them?', 'Darkness', 'Half the light', 'All the light', 'cos²90° = 0.'),
 qz('Какой наибольший порядок даёт решётка с d = 2,2 мкм при λ = 500 нм?', '4', '2', '8', 'm ≤ d/λ = 4,4, значит m = 4.',
    'What is the highest order of a grating with d = 2.2 µm at λ = 500 nm?', '4', '2', '8', 'm ≤ d/λ = 4.4 so m = 4.'),
]

js = JSL + r'''
const T={ru:{inLabel:"Картина от двух щелей на экране",grLabel:"Лучи от дифракционной решётки",poLabel:"Свет через два поляроида",inFb:"",grFb:"",poFb:""},
 en:{inLabel:"The pattern of two slits on a screen",grLabel:"Rays from a diffraction grating",poLabel:"Light through two polarisers",inFb:"",grFb:"",poFb:""}};
function drawIn(){const t=tt(),w=+$("iw").value*1e-9,d=+$("ds").value*1e-3,L=+$("il").value,dy=w*L/d;
 let g='<rect x="50" y="40" width="500" height="140" fill="#111"/>';
 const col=hue(+$("iw").value);
 for(let i=0;i<500;i++){const y=(i-250)/250*0.02,I=Math.pow(Math.cos(Math.PI*d*y/(w*L)),2);g+='<rect x="'+(50+i)+'" y="40" width="1.2" height="140" fill="'+col+'" fill-opacity="'+I.toFixed(3)+'"/>'}
 g+=svgText(300,205,U("Экран, ширина 40 мм","Screen, width 40 mm"),"#66666b","middle",11)+svgText(300,225,"Δy = "+fmt(dy*1000,2)+" "+U("мм","mm"),"#18181a","middle",13);
 $("inSvg").innerHTML=g;$("iwOut").textContent=$("iw").value+" "+U("нм","nm");$("dsOut").textContent=fmt(+$("ds").value,2)+" "+U("мм","mm");$("ilOut").textContent=fmt(+$("il").value,1)+" "+U("м","m");
 $("iD").textContent=fmt(dy*1000,2)+" "+U("мм","mm");$("iA").textContent=fmt(Math.asin(w/d)*180/Math.PI,3)+"°";
 $("inFb").textContent=dy>0.02?U("Полоса шире экрана — видна почти одна.","A fringe wider than the screen — almost only one is seen."):U("Светлые и тёмные полосы чередуются.","Bright and dark fringes alternate.")}
["iw","ds","il"].forEach(id=>$(id).addEventListener("input",drawIn));
function drawGr(){const t=tt(),lam=+$("gw").value*1e-9,N=+$("gl").value*1000,d=1/N,col=hue(+$("gw").value);
 let g='<rect x="200" y="226" width="200" height="6" fill="#18181a"/>'+svgText(300,246,U("решётка","grating"),"#66666b","middle",11);
 let mm=Math.floor(d/lam+1e-9),spots=0;
 for(let m=-mm;m<=mm;m++){const s=m*lam/d;if(Math.abs(s)>=0.9999)continue;spots++;const th=Math.asin(s),x2=300+Math.sin(th)*190,y2=226-Math.cos(th)*190;
  g+='<line x1="300" y1="226" x2="'+x2+'" y2="'+y2+'" stroke="'+col+'" stroke-width="2.5"/>'+svgText(x2,y2-6,"m="+m,"#18181a","middle",10)}
 $("grSvg").innerHTML=g;$("gwOut").textContent=$("gw").value+" "+U("нм","nm");$("glOut").textContent=$("gl").value;
 $("gP").textContent=fmt(d*1e6,2)+" "+U("мкм","µm");const s1=lam/d;$("gA").textContent=s1<1?fmt(Math.asin(s1)*180/Math.PI,1)+"°":U("нет","none");$("gM").textContent=spots;
 $("grFb").textContent=U("Больше штрихов — шире расходятся лучи, но порядков меньше.","More lines — the rays spread wider but there are fewer orders.")}
["gw","gl"].forEach(id=>$(id).addEventListener("input",drawGr));
function drawPo(){const t=tt(),a=+$("pa").value,r=a*Math.PI/180,i1=50,i2=50*Math.pow(Math.cos(r),2);
 let g='';const xs=[110,300,490];
 g+='<rect x="'+(xs[0]-20)+'" y="'+(130-100*0.5)+'" width="40" height="100" fill="#e6c85c"/>'+svgText(xs[0],240,"100%","#18181a","middle",12);
 g+='<rect x="'+(xs[1]-20)+'" y="'+(130-i1)+'" width="40" height="'+(2*i1*0.5)+'" fill="#e6c85c"/>'+svgText(xs[1],240,"50%","#18181a","middle",12);
 const h2=i2;g+='<rect x="'+(xs[2]-20)+'" y="'+(130-h2*0.5)+'" width="40" height="'+(h2)+'" fill="#e6c85c"/>'+svgText(xs[2],240,fmt(i2,1)+"%","#18181a","middle",12);
 g+='<circle cx="205" cy="130" r="28" fill="none" stroke="#18181a" stroke-width="2"/><line x1="205" y1="102" x2="205" y2="158" stroke="#3f5f8f" stroke-width="3"/>'
  +'<circle cx="395" cy="130" r="28" fill="none" stroke="#18181a" stroke-width="2"/><line x1="'+(395-Math.sin(r)*28)+'" y1="'+(130-Math.cos(r)*28)+'" x2="'+(395+Math.sin(r)*28)+'" y2="'+(130+Math.cos(r)*28)+'" stroke="#b6533f" stroke-width="3"/>'
  +svgText(205,80,U("поляроид 1","polariser 1"),"#66666b","middle",11)+svgText(395,80,U("поляроид 2","polariser 2"),"#66666b","middle",11)
  +arrow(150,130,175,130,"#18181a",2)+arrow(245,130,265,130,"#18181a",2)+arrow(335,130,365,130,"#18181a",2)+arrow(430,130,455,130,"#18181a",2);
 $("poSvg").innerHTML=g;$("paOut").textContent=a+"°";$("pB").textContent="50%";$("pC").textContent=fmt(i2,1)+"%";
 $("poFb").textContent=a>=89?U("Оси перпендикулярны — свет погас.","The axes are perpendicular — the light goes out."):U("Доля света, прошедшая второй поляроид: cos²θ.","The fraction passing the second polariser: cos²θ.")}
$("pa").addEventListener("input",drawPo);
const LAB={ru:{inSvg:T.ru.inLabel,grSvg:T.ru.grLabel,poSvg:T.ru.poLabel},en:{inSvg:T.en.inLabel,grSvg:T.en.grLabel,poSvg:T.en.poLabel}};
function drawAll(){drawIn();drawGr();drawPo()}
'''

c = dict(n='51', slug='51-wave-optics.html', block='IX', level_ru='УГЛУБЛЁННО', level_en='ADVANCED',
 title=('Волновая оптика', 'Wave optics'),
 desc='Глава 51 Атласа физики: интерференция света, опыт Юнга, дифракционная решётка, поляризация и закон Малюса.',
 lead=('Радуга на компакт-диске и очки, гасящие блики. Интерференция, дифракционная решётка и поляризация света.',
       'A rainbow on a compact disc and glasses that cut glare. Interference, the diffraction grating and the polarisation of light.'),
 toc=[('riddle', 'Загадка', 'Puzzle'), ('interference', 'Интерференция', 'Interference'), ('grating', 'Решётка', 'Grating'), ('polarisation', 'Поляризация', 'Polarisation'), ('tasks', 'Задачи', 'Worked problems'), ('quiz', 'Тест', 'Quiz')],
 riddle=('<p>В компакт-диске нет ни капли цветной краски — серебристый алюминий под прозрачным пластиком. Но стоит наклонить диск на свету, как по нему бегут все цвета радуги.</p><p>Откуда берутся цвета, если красить нечем?</p>',
         '<p>A compact disc has not a drop of coloured paint — silvery aluminium under clear plastic. But tilt it in the light and all the colours of the rainbow run across it.</p><p>Where do the colours come from if there is nothing coloured?</p>'),
 hint=stdhint('Дифракционная решётка', 'The diffraction grating'),
 sections=[s1, s2, s3], tasks=tasks, quiz=quiz,
 answer_h=('Разгадка: дорожки — это решётка', 'The answer: the tracks are a grating'),
 answer=('<p>Информация на диске записана на спиральной дорожке с шагом около 1,6 мкм — это примерно 625 штрихов на миллиметр. Такая структура — дифракционная решётка: каждая длина волны даёт максимум под своим углом (<em>d·sin θ = m·λ</em>). Наклоняя диск, вы меняете угол, под которым в глаз попадает то красный, то зелёный, то фиолетовый свет. Поставьте в модели 2 значение 625 — получится угол первого порядка около 20° для зелёного света.</p>',
         '<p>The information on a disc is recorded on a spiral track with a pitch of about 1.6 µm — about 625 lines per millimetre. Such a structure is a diffraction grating: each wavelength gives a maximum at its own angle (<em>d·sin θ = m·λ</em>). By tilting the disc you change the angle at which red, green or violet light reaches the eye. Set 625 in model 2 — the first order for green light comes out at about 20°.</p>'),
 sources=[
  ('Интерференция, дифракция, поляризация —', 'Interference, diffraction, polarisation —', LINK('https://openstax.org/books/university-physics-volume-3/pages/3-introduction', 'OpenStax University Physics, Vol. 3, гл. 3–4') + ', ' + LINK('https://en.wikipedia.org/wiki/Double-slit_experiment', 'Wikipedia: Double-slit experiment')),
  ('Шаг дорожек компакт-диска (1,6 мкм) —', 'Track pitch of a compact disc (1.6 µm) —', LINK('https://en.wikipedia.org/wiki/Compact_disc', 'Wikipedia: Compact disc'))],
 note=stdnote('Модели считают щели бесконечно узкими, поэтому все максимумы одинаково яркие; реальная картина имеет дифракционную огибающую. Утверждение о блике на воде — упрощение: поляризация максимальна под углом Брюстера.', 'The models take the slits as infinitely narrow so all maxima are equally bright; a real pattern has a diffraction envelope. The statement about the glare from water is a simplification: polarisation is greatest at Brewster’s angle.'),
 prev=('50-thermodynamics.html', 'Глава 50 · Термодинамика', 'Chapter 50 · Thermodynamics'),
 next=('52-quantum-mechanics.html', 'Глава 52 · Квантовая механика', 'Chapter 52 · Quantum mechanics'),
 js=js)
build(c)
