# -*- coding: utf-8 -*-
from h5 import *
from JSLIB import JSL

lab1 = model(1, 'ВОЛНА ДЕ БРОЙЛЯ', 'THE DE BROGLIE WAVE', 'dbSvg', '0 0 600 250',
  select('dp', 'Частица', 'Particle') + slider('dv', 'Скорость (степень десяти, м/с)', 'Speed (power of ten, m/s)', -1, 7, 0.25, 6),
  stats([('dM', 'Масса', 'Mass'), ('dV', 'Скорость', 'Speed'), ('dL', 'Длина волны λ = h / (m·v)', 'Wavelength λ = h / (m·v)')]),
  'dbFb', 'Схема условная: шкала длин логарифмическая; h = 6,626·10⁻³⁴ Дж·с.',
  'A schematic drawing: the length scale is logarithmic; h = 6.626·10⁻³⁴ J·s.')
s1 = section('debroglie', 'Частицы — это тоже волны', 'Particles are waves too',
 bd('<p>В 1924 году Луи де Бройль предположил: у любой частицы с импульсом <em>p = m·v</em> есть длина волны <em>λ = h/p</em>, где <em>h</em> — постоянная Планка. Опыты по дифракции электронов на кристаллах подтвердили это. У электрона, летящего с миллионом метров в секунду, волна около 0,7 нм — больше атома. У футбольного мяча или человека волна в триллионы триллионов раз меньше любого атома, поэтому волновые свойства обычных тел заметить невозможно.</p>',
    '<p>In 1924 Louis de Broglie suggested that any particle of momentum <em>p = m·v</em> has a wavelength <em>λ = h/p</em>, where <em>h</em> is Planck’s constant. Experiments on the diffraction of electrons by crystals confirmed this. An electron moving at a million metres per second has a wave of about 0.7 nm — larger than an atom. For a football or a person the wave is many trillions of trillions of times smaller than any atom so the wave properties of everyday bodies cannot be noticed.</p>')
 + formula('λ = h / (m·v),   h = 6,626·10⁻³⁴ Дж·с', 'чем больше масса и скорость, тем короче волна', 'the larger the mass and speed, the shorter the wave'),
 lab1)

lab2 = model(2, 'ЧАСТИЦА В ЯЩИКЕ', 'A PARTICLE IN A BOX', 'bxSvg', '0 0 600 250',
  slider('bl', 'Ширина ящика L', 'Width of the box L', 0.2, 2, 0.1, 1) + slider('bn', 'Номер уровня n', 'Level number n', 1, 5, 1, 2),
  stats([('bE', 'Энергия уровня Eₙ = n²·h² / (8·m·L²)', 'Energy of the level Eₙ = n²·h² / (8·m·L²)'), ('bE1', 'Наименьшая энергия E₁', 'The lowest energy E₁'), ('bP', 'Свет при переходе n → 1: λ = h·c / ΔE', 'Light for the transition n → 1: λ = h·c / ΔE')]),
  'bxFb', 'Схема условная: электрон в идеальном одномерном ящике; уровни показаны не в масштабе энергии между разными L.',
  'A schematic drawing: an electron in an ideal one-dimensional box; the levels are not drawn to a common energy scale for different L.')
s2 = section('box', 'Зажатая частица не может покоиться', 'A confined particle cannot be at rest',
 bd('<p>Если электрон заперт в области шириной <em>L</em>, то на ней должно уместиться целое число полуволн: <em>L = n·λ/2</em>. Отсюда допустимы только особые энергии <em>E<sub>n</sub> = n²·h²/(8mL²)</em> — квантованные уровни. Наименьшая, при n = 1, не равна нулю: заперев частицу, мы вынуждаем её двигаться. Чем теснее ящик, тем выше энергия: <em>E ~ 1/L²</em>. Так же устроены уровни в атоме, только потенциал там другой.</p>',
    '<p>If an electron is trapped in a region of width <em>L</em>, a whole number of half-waves must fit in it: <em>L = n·λ/2</em>. Only special energies <em>E<sub>n</sub> = n²·h²/(8mL²)</em> are therefore allowed — quantised levels. The lowest one, at n = 1, is not zero: by trapping a particle we force it to move. The tighter the box, the higher the energy: <em>E ~ 1/L²</em>. Levels in an atom are arranged in the same way, only the potential is different.</p>')
 + formula('Eₙ = n²·h² / (8·m·L²),   E₁ = 0,376 эВ при L = 1 нм (электрон)', '1 эВ = 1,602·10⁻¹⁹ Дж', '1 eV = 1.602·10⁻¹⁹ J'),
 lab2)

lab3 = model(3, 'СООТНОШЕНИЕ НЕОПРЕДЕЛЁННОСТЕЙ', 'THE UNCERTAINTY RELATION', 'unSvg', '0 0 600 250',
  slider('ux', 'Неопределённость положения электрона Δx (степень десяти, м)', 'Uncertainty of the electron position Δx (power of ten, m)', -12, -6, 0.25, -10),
  stats([('uX', 'Δx', 'Δx'), ('uV', 'Наименьшая неопределённость скорости Δv = ħ / (2·m·Δx)', 'Least uncertainty of the speed Δv = ħ / (2·m·Δx)'), ('uC', 'Сравнение со скоростью электрона в атоме (2,2·10⁶ м/с)', 'Compared with the electron speed in an atom (2.2·10⁶ m/s)')]),
  'unFb', 'Схема условная: ширина колоколов показывает неопределённость; ħ = 1,055·10⁻³⁴ Дж·с.',
  'A schematic drawing: the width of the bells shows the uncertainty; ħ = 1.055·10⁻³⁴ J·s.')
s3 = section('uncertainty', 'Нельзя знать всё сразу', 'You cannot know everything at once',
 bd('<p>Волна с точным положением — это короткий всплеск, у которого длина волны определена плохо; волна с точной длиной — бесконечная синусоида, которая «размазана» по пространству. Поэтому положение и импульс частицы нельзя одновременно задать сколь угодно точно: <em>Δx·Δp ≥ ħ/2</em>, где <em>ħ = h/2π</em>. Это свойство природы, а не недостаток приборов. Оно объясняет, почему электрон не падает на ядро: в области размером с атом его скорость обязана быть порядка миллионов метров в секунду.</p>',
    '<p>A wave with a precise position is a short burst whose wavelength is poorly defined; a wave with a precise wavelength is an endless sine wave “smeared” across space. So the position and momentum of a particle cannot both be given as precisely as we like: <em>Δx·Δp ≥ ħ/2</em> where <em>ħ = h/2π</em>. This is a property of nature, not a flaw of instruments. It explains why the electron does not fall onto the nucleus: in a region the size of an atom its speed must be of the order of millions of metres per second.</p>')
 + formula('Δx · Δp ≥ ħ / 2,   ħ = h / (2π) = 1,055·10⁻³⁴ Дж·с', 'для электрона Δp = m·Δv', 'for an electron Δp = m·Δv'),
 lab3)

tasks = [
 task(1, 'Волна электрона', 'An electron wave', 'Найдите длину волны де Бройля электрона (m = 9,11·10⁻³¹ кг), летящего со скоростью 10⁶ м/с.', 'Find the de Broglie wavelength of an electron (m = 9.11·10⁻³¹ kg) moving at 10⁶ m/s.',
  'h = 6,626·10⁻³⁴ Дж·с', 'h = 6.626·10⁻³⁴ J·s', 'λ = h / (m·v) = 6,626·10⁻³⁴ / (9,11·10⁻³¹ · 10⁶) = 6,626·10⁻³⁴ / 9,11·10⁻²⁵ ≈ 7,3·10⁻¹⁰ м.', 'λ = h / (m·v) = 6.626·10⁻³⁴ / (9.11·10⁻³¹ · 10⁶) = 6.626·10⁻³⁴ / 9.11·10⁻²⁵ ≈ 7.3·10⁻¹⁰ m.', '≈ 0,73 нм — сравнимо с межатомными расстояниями.', '≈ 0.73 nm — comparable to interatomic distances.', True),
 task(2, 'Волна человека', 'The wave of a person', 'Человек массой 70 кг идёт со скоростью 1,5 м/с. Найдите его длину волны.', 'A person of mass 70 kg walks at 1.5 m/s. Find the wavelength.',
  'p = 70 · 1,5 = 105 кг·м/с', 'p = 70 · 1.5 = 105 kg·m/s', 'λ = h / p = 6,626·10⁻³⁴ / 105 ≈ 6,3·10⁻³⁶ м.', 'λ = h / p = 6.626·10⁻³⁴ / 105 ≈ 6.3·10⁻³⁶ m.', '≈ 6·10⁻³⁶ м — в 10²⁵ раз меньше атома, заметить нельзя.', '≈ 6·10⁻³⁶ m — 10²⁵ times smaller than an atom, impossible to notice.'),
 task(3, 'Электрон после 100 вольт', 'An electron after 100 volts', 'Электрон ускорили напряжением 100 В. Найдите скорость и длину волны. (e = 1,602·10⁻¹⁹ Кл.)', 'An electron was accelerated by 100 V. Find its speed and wavelength. (e = 1.602·10⁻¹⁹ C.)',
  'e·U = m·v²/2', 'e·U = m·v²/2', 'v = √(2eU/m) = √(2 · 1,602·10⁻¹⁹ · 100 / 9,11·10⁻³¹) ≈ 5,9·10⁶ м/с.<br>λ = h / (m·v) = 6,626·10⁻³⁴ / (9,11·10⁻³¹ · 5,9·10⁶) ≈ 1,2·10⁻¹⁰ м.', 'v = √(2eU/m) = √(2 · 1.602·10⁻¹⁹ · 100 / 9.11·10⁻³¹) ≈ 5.9·10⁶ m/s.<br>λ = h / (m·v) = 6.626·10⁻³⁴ / (9.11·10⁻³¹ · 5.9·10⁶) ≈ 1.2·10⁻¹⁰ m.', '5,9·10⁶ м/с и ≈ 0,12 нм — как у рентгеновских лучей, поэтому электроны «видят» атомы.', '5.9·10⁶ m/s and ≈ 0.12 nm — like X-rays, which is why electrons “see” atoms.'),
 task(4, 'Уровни в ящике', 'Levels in a box', 'Электрон в ящике шириной 1 нм. Найдите E₁ и E₂ в эВ и длину волны света при переходе 2 → 1. (hc = 1240 эВ·нм.)', 'An electron in a box 1 nm wide. Find E₁ and E₂ in eV and the wavelength of light for the transition 2 → 1. (hc = 1,240 eV·nm.)',
  'E₁ = h² / (8mL²)', 'E₁ = h² / (8mL²)', 'E₁ = (6,626·10⁻³⁴)² / (8 · 9,11·10⁻³¹ · 10⁻¹⁸) ≈ 6,0·10⁻²⁰ Дж ≈ 0,376 эВ.<br>E₂ = 4·E₁ ≈ 1,50 эВ.<br>ΔE = 3·E₁ ≈ 1,13 эВ; λ = 1240 / 1,13 ≈ 1100 нм.', 'E₁ = (6.626·10⁻³⁴)² / (8 · 9.11·10⁻³¹ · 10⁻¹⁸) ≈ 6.0·10⁻²⁰ J ≈ 0.376 eV.<br>E₂ = 4·E₁ ≈ 1.50 eV.<br>ΔE = 3·E₁ ≈ 1.13 eV; λ = 1,240 / 1.13 ≈ 1,100 nm.', 'E₁ ≈ 0,38 эВ, E₂ ≈ 1,5 эВ, свет ≈ 1100 нм (инфракрасный).', 'E₁ ≈ 0.38 eV, E₂ ≈ 1.5 eV, light ≈ 1,100 nm (infrared).'),
 task(5, 'Электрон в атоме', 'An electron in an atom', 'Электрон локализован в области Δx = 10⁻¹⁰ м (размер атома). Какова наименьшая неопределённость его скорости? (ħ = 1,055·10⁻³⁴ Дж·с.)', 'An electron is localised in a region Δx = 10⁻¹⁰ m (the size of an atom). What is the least uncertainty of its speed? (ħ = 1.055·10⁻³⁴ J·s.)',
  'Δv = ħ / (2·m·Δx)', 'Δv = ħ / (2·m·Δx)', 'Δv = 1,055·10⁻³⁴ / (2 · 9,11·10⁻³¹ · 10⁻¹⁰) = 1,055·10⁻³⁴ / 1,82·10⁻⁴⁰ ≈ 5,8·10⁵ м/с.', 'Δv = 1.055·10⁻³⁴ / (2 · 9.11·10⁻³¹ · 10⁻¹⁰) = 1.055·10⁻³⁴ / 1.82·10⁻⁴⁰ ≈ 5.8·10⁵ m/s.', '≈ 6·10⁵ м/с — сотни километров в секунду.', '≈ 6·10⁵ m/s — hundreds of kilometres per second.'),
 task(6, 'Пылинка', 'A dust grain', 'Пылинка массой 10⁻⁹ кг локализована в области 10⁻⁶ м. Какова наименьшая неопределённость её скорости?', 'A dust grain of mass 10⁻⁹ kg is localised in a region of 10⁻⁶ m. What is the least uncertainty of its speed?',
  'Δv = ħ / (2·m·Δx)', 'Δv = ħ / (2·m·Δx)', 'Δv = 1,055·10⁻³⁴ / (2 · 10⁻⁹ · 10⁻⁶) = 1,055·10⁻³⁴ / 2·10⁻¹⁵ ≈ 5,3·10⁻²⁰ м/с.', 'Δv = 1.055·10⁻³⁴ / (2 · 10⁻⁹ · 10⁻⁶) = 1.055·10⁻³⁴ / 2·10⁻¹⁵ ≈ 5.3·10⁻²⁰ m/s.', '≈ 5·10⁻²⁰ м/с — неуловимо мало, поэтому в обычном мире неопределённость не видна.', '≈ 5·10⁻²⁰ m/s — immeasurably small, so in the everyday world the uncertainty is not seen.'),
]

quiz = [
 qz('Что утверждает гипотеза де Бройля?', 'У любой частицы есть длина волны λ = h/p', 'Что у света нет импульса', 'Что электрон — шарик без волны', 'Это подтверждено дифракцией электронов.',
    'What does de Broglie’s hypothesis state?', 'Any particle has a wavelength λ = h/p', 'That light has no momentum', 'That an electron is a ball without a wave', 'This was confirmed by electron diffraction.'),
 qz('Почему волны мяча или человека не заметны?', 'Их длина волны ничтожно мала', 'У мяча нет массы', 'Волны есть только у света', 'λ = h/(mv): большие m и v дают крохотное λ.',
    'Why are the waves of a ball or a person not noticed?', 'Their wavelength is negligibly small', 'A ball has no mass', 'Only light has waves', 'λ = h/(mv): large m and v give a tiny λ.'),
 qz('Как изменится длина волны электрона при росте скорости вдвое?', 'Уменьшится вдвое', 'Увеличится вдвое', 'Не изменится', 'λ обратно пропорциональна v.',
    'How does the wavelength of an electron change when its speed doubles?', 'It halves', 'It doubles', 'It does not change', 'λ is inversely proportional to v.'),
 qz('Что происходит с наименьшей энергией частицы в ящике, если сузить ящик вдвое?', 'Вырастет в 4 раза', 'Вырастет в 2 раза', 'Станет нулевой', 'E₁ ~ 1/L².',
    'What happens to the lowest energy of a particle in a box if the box is made half as wide?', 'It grows 4 times', 'It grows 2 times', 'It becomes zero', 'E₁ ~ 1/L².'),
 qz('Может ли частица в ящике иметь нулевую энергию?', 'Нет: наименьшая энергия E₁ больше нуля', 'Да, если стоит на месте', 'Да, при низкой температуре', 'Заперев частицу, мы заставляем её «двигаться».',
    'Can a particle in a box have zero energy?', 'No: the lowest energy E₁ is above zero', 'Yes, if it stands still', 'Yes, at low temperature', 'By trapping the particle we make it “move”.'),
 qz('Что говорит соотношение неопределённостей?', 'Δx·Δp не может быть меньше ħ/2', 'Что приборы неточны', 'Что скорость света — предел', 'Это свойство природы, а не приборов.',
    'What does the uncertainty relation say?', 'Δx·Δp cannot be less than ħ/2', 'That instruments are inaccurate', 'That the speed of light is a limit', 'It is a property of nature, not of instruments.'),
 qz('Что происходит с неопределённостью скорости, если точнее задать положение?', 'Растёт', 'Падает', 'Не меняется', 'Δv ≥ ħ/(2mΔx).',
    'What happens to the uncertainty of the speed if the position is given more precisely?', 'It grows', 'It falls', 'It does not change', 'Δv ≥ ħ/(2mΔx).'),
 qz('Почему электрон не падает на ядро?', 'Запертый в атоме, он обязан иметь большую кинетическую энергию', 'Ядро его не притягивает', 'Он слишком лёгкий', 'Сжатие области повышает энергию (E ~ 1/L²).',
    'Why does the electron not fall onto the nucleus?', 'Confined in an atom it must have a large kinetic energy', 'The nucleus does not attract it', 'It is too light', 'Squeezing the region raises the energy (E ~ 1/L²).'),
]

js = JSL + r'''
const T={ru:{dbLabel:"Волна частицы на шкале размеров",bxLabel:"Электрон в ящике: волна и уровни",unLabel:"Положение и скорость нельзя задать точно одновременно",
 parts:["Электрон","Нейтрон","Футбольный мяч (0,43 кг)","Человек (70 кг)"],dbFb:"",bxFb:"",unFb:""},
 en:{dbLabel:"The particle’s wave on a scale of sizes",bxLabel:"An electron in a box: the wave and the levels",unLabel:"Position and speed cannot both be given precisely",
 parts:["Electron","Neutron","Football (0.43 kg)","Person (70 kg)"],dbFb:"",bxFb:"",unFb:""}};
const MS=[9.109e-31,1.675e-27,0.43,70],H=6.626e-34,HB=1.0546e-34,EV=1.602e-19,ME=9.109e-31;
function xs(lg){return 50+(lg+40)/34*500}
function drawDb(){const t=tt(),k=+$("dp").value,e=+$("dv").value,v=Math.pow(10,e),m=MS[k],lam=H/(m*v),lg=Math.log10(lam);
 let g='<line x1="50" y1="150" x2="550" y2="150" stroke="#18181a" stroke-width="2"/>';
 [[-15,U("ядро","nucleus")],[-10,U("атом","atom")],[-4,U("волос","hair")]].forEach(a=>{g+='<line x1="'+xs(a[0])+'" y1="140" x2="'+xs(a[0])+'" y2="160" stroke="#66666b"/>'+svgText(xs(a[0]),180,a[1],"#66666b","middle",11)+svgText(xs(a[0]),195,"10"+sup(a[0])+" "+U("м","m"),"#66666b","middle",10)});
 const x=Math.max(50,Math.min(550,xs(lg)));g+='<circle cx="'+x+'" cy="150" r="9" fill="#b6533f"/>'+svgText(x,120,"λ","#b6533f","middle",15);
 $("dbSvg").innerHTML=g;$("dvOut").textContent="10"+sup(e)+" "+U("м/с","m/s");
 $("dM").textContent=sci(m,2)+" "+U("кг","kg");$("dV").textContent=sci(v,2)+" "+U("м/с","m/s");$("dL").textContent=sci(lam,2)+" "+U("м","m");
 $("dbFb").textContent=lam>1e-10?U("Волна больше атома — волновые свойства заметны.","The wave is larger than an atom — wave properties are noticeable."):lam>1e-14?U("Волна меньше атома, но ещё заметна в опытах с кристаллами или ядрами.","The wave is smaller than an atom but still noticeable in experiments with crystals or nuclei."):U("Волна ничтожно мала — у такого тела волновые свойства не наблюдаются.","The wave is negligibly small — such a body shows no wave properties.")}
["dp","dv"].forEach(id=>$(id).addEventListener(id==="dp"?"change":"input",drawDb));
function drawBx(){const t=tt(),L=+$("bl").value*1e-9,n=+$("bn").value,E1=H*H/(8*ME*L*L),En=n*n*E1,E1e=E1/EV,Ene=En/EV;
 let g='<rect x="60" y="40" width="200" height="170" fill="#fbfaf5" stroke="#18181a" stroke-width="2"/><line x1="60" y1="125" x2="260" y2="125" stroke="#c9c2b0"/>';
 let p='';for(let i=0;i<=100;i++){const x=60+i*2,y=125-Math.sin(n*Math.PI*i/100)*70;p+=(i?"L":"M")+x+" "+y+" "}
 g+='<path d="'+p+'" fill="none" stroke="#3f5f8f" stroke-width="2.5"/>'+svgText(160,232,"L = "+fmt(L*1e9,1)+" "+U("нм","nm"),"#18181a","middle",12);
 for(let j=1;j<=5;j++){const y=215-j*j*7.2;g+='<line x1="330" y1="'+y+'" x2="520" y2="'+y+'" stroke="'+(j===n?"#b6533f":"#66666b")+'" stroke-width="'+(j===n?3.5:2)+'"/>'+svgText(325,y+4,"n="+j,"#18181a","end",10)+svgText(526,y+4,fmt(j*j*E1e,2)+" "+U("эВ","eV"),"#18181a","start",10)}
 $("bxSvg").innerHTML=g;$("blOut").textContent=fmt(L*1e9,1)+" "+U("нм","nm");$("bnOut").textContent=n;
 $("bE").textContent=fmt(Ene,3)+" "+U("эВ","eV");$("bE1").textContent=fmt(E1e,3)+" "+U("эВ","eV");
 $("bP").textContent=n>1?fmt(1239.84/((n*n-1)*E1e),0)+" "+U("нм","nm"):U("— (n = 1)","— (n = 1)");
 $("bxFb").textContent=U("Уже на нижнем уровне энергия не равна нулю: у запертой частицы всегда есть «нулевое движение».","Even at the lowest level the energy is not zero: a trapped particle always has “zero-point motion”.")}
["bl","bn"].forEach(id=>$(id).addEventListener("input",drawBx));
function drawUn(){const t=tt(),e=+$("ux").value,dx=Math.pow(10,e),dv=HB/(2*ME*dx),wx=15+(e+12)*18,wp=15+(-6-e)*18;
 let g='';[[150,wx,"#3f5f8f",U("положение","position")],[450,wp,"#b6533f",U("скорость","speed")]].forEach(a=>{let p='M'+(a[0]-130)+' 200 ';for(let i=-130;i<=130;i+=5){p+='L'+(a[0]+i)+' '+(200-120*Math.exp(-i*i/(2*a[1]*a[1])))+' '}g+='<path d="'+p+'" fill="none" stroke="'+a[2]+'" stroke-width="2.5"/>'+svgText(a[0],225,a[3],"#18181a","middle",12)});
 $("unSvg").innerHTML=g;$("uxOut").textContent="10"+sup(e)+" "+U("м","m");
 $("uX").textContent=sci(dx,2)+" "+U("м","m");$("uV").textContent=sci(dv,2)+" "+U("м/с","m/s");$("uC").textContent=fmt(dv/2.19e6,2)+" "+U("× скорости в атоме","× the speed in an atom");
 $("unFb").textContent=dv>2.19e6?U("Неопределённость скорости больше самой скорости электрона в атоме — так тесно его не запереть.","The speed uncertainty exceeds the electron’s own speed in an atom — it cannot be confined so tightly."):U("Чем уже левый колокол, тем шире правый.","The narrower the left bell, the wider the right one.")}
$("ux").addEventListener("input",drawUn);
const LAB={ru:{dbSvg:T.ru.dbLabel,bxSvg:T.ru.bxLabel,unSvg:T.ru.unLabel},en:{dbSvg:T.en.dbLabel,bxSvg:T.en.bxLabel,unSvg:T.en.unLabel}};
function drawAll(){fillSel("dp",T[lang].parts,0);drawDb();drawBx();drawUn()}
'''

c = dict(n='52', slug='52-quantum-mechanics.html', block='IX', level_ru='УГЛУБЛЁННО', level_en='ADVANCED',
 title=('Квантовая механика: волны вещества', 'Quantum mechanics: matter waves'),
 desc='Глава 52 Атласа физики: волны де Бройля, частица в ящике и квантование энергии, соотношение неопределённостей Гейзенберга.',
 lead=('Почему электрон не падает на ядро. Волна де Бройля, частица в ящике и соотношение неопределённостей.',
       'Why the electron does not fall onto the nucleus. The de Broglie wave, a particle in a box and the uncertainty relation.'),
 toc=[('riddle', 'Загадка', 'Puzzle'), ('debroglie', 'Волны вещества', 'Matter waves'), ('box', 'Частица в ящике', 'Particle in a box'), ('uncertainty', 'Неопределённость', 'Uncertainty'), ('tasks', 'Задачи', 'Worked problems'), ('quiz', 'Тест', 'Quiz')],
 riddle=('<p>По классической физике электрон, летая вокруг ядра, должен излучать, терять энергию и за ничтожную долю секунды упасть на ядро. Но атомы стабильны миллиарды лет, а размер атома — около 10⁻¹⁰ м.</p><p>Что не даёт электрону упасть?</p>',
         '<p>By classical physics an electron circling a nucleus should radiate, lose energy and fall onto the nucleus in a negligible fraction of a second. Yet atoms are stable for billions of years and an atom is about 10⁻¹⁰ m across.</p><p>What keeps the electron from falling?</p>'),
 hint=stdhint('Частица в ящике', 'A particle in a box'),
 sections=[s1, s2, s3], tasks=tasks, quiz=quiz,
 answer_h=('Разгадка: волну нельзя сжать бесплатно', 'The answer: a wave cannot be squeezed for free'),
 answer=('<p>Электрон — не шарик, а волна. Чтобы он упал на ядро, волну пришлось бы сжать в точку, а это требует всё большей энергии: <em>E ~ 1/L²</em> (модель 2). Соотношение неопределённостей говорит то же: при Δx около 10⁻¹⁰ м скорость электрона обязана быть порядка 10⁶ м/с (модель 3, задача 5). Выигрыш в электрическом притяжении перестаёт покрывать рост кинетической энергии на размере атома, где и устанавливается равновесие — так возникают устойчивые уровни.</p>',
         '<p>The electron is not a ball but a wave. For it to fall onto the nucleus the wave would have to be squeezed into a point and this takes ever more energy: <em>E ~ 1/L²</em> (model 2). The uncertainty relation says the same: at Δx of about 10⁻¹⁰ m the electron’s speed must be of the order of 10⁶ m/s (model 3, problem 5). At the size of an atom the gain in electric attraction stops covering the growth of kinetic energy and an equilibrium sets in — so stable levels arise.</p>'),
 sources=[
  ('Волны де Бройля, частица в ящике, соотношение неопределённостей —', 'De Broglie waves, a particle in a box, the uncertainty relation —', LINK('https://openstax.org/books/university-physics-volume-3/pages/6-introduction', 'OpenStax University Physics, Vol. 3, гл. 6–7') + ', ' + LINK('https://en.wikipedia.org/wiki/Matter_wave', 'Wikipedia: Matter wave')),
  ('Постоянные h, ħ, масса электрона (CODATA) —', 'Constants h, ħ, electron mass (CODATA) —', LINK('https://physics.nist.gov/cuu/Constants/', 'NIST: Fundamental Physical Constants'))],
 note=stdnote('Модель «частица в ящике» — идеализация: бесконечно высокие стенки, одно измерение. Объяснение устойчивости атома упрощено; точные уровни водорода получаются из уравнения Шрёдингера, которое в школьной программе обычно не изучают.', 'The “particle in a box” model is an idealisation: infinitely high walls, one dimension. The explanation of the stability of the atom is simplified; the exact levels of hydrogen come from the Schrödinger equation, which is usually not studied at school.'),
 prev=('51-wave-optics.html', 'Глава 51 · Волновая оптика', 'Chapter 51 · Wave optics'),
 next=('53-electrostatics-in-detail.html', 'Глава 53 · Электростатика в деталях', 'Chapter 53 · Electrostatics in detail'),
 js=js)
build(c)
