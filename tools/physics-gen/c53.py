# -*- coding: utf-8 -*-
from h5 import *
from JSLIB import JSL

lab1 = model(1, 'ПОТЕНЦИАЛ ТОЧЕЧНОГО ЗАРЯДА', 'THE POTENTIAL OF A POINT CHARGE', 'pvSvg', '0 0 600 250',
  slider('pq', 'Заряд q (нКл)', 'Charge q (nC)', -10, 10, 1, 5) + slider('pr', 'Расстояние r (см)', 'Distance r (cm)', 5, 100, 1, 30),
  stats([('pV', 'Потенциал φ = k·q / r', 'Potential φ = k·q / r'), ('pE', 'Напряжённость E = k·q / r²', 'Field strength E = k·q / r²'), ('pW', 'Энергия пробного заряда +1 нКл: W = q₀·φ', 'Energy of a +1 nC test charge: W = q₀·φ')]),
  'pvFb', 'Схема условная: сплошная линия — потенциал, пунктир — напряжённость; обе кривые нормированы на значение при r = 5 см. k = 8,99·10⁹ Н·м²/Кл².',
  'A schematic drawing: the solid line is the potential, the dashed line the field strength; both curves are normalised to their value at r = 5 cm. k = 8.99·10⁹ N·m²/C².')
s1 = section('potential', 'Потенциал: «высота» для зарядов', 'Potential: a “height” for charges',
 bd('<p>Электрическое поле совершает работу над зарядом, как сила тяжести над камнем. Поэтому удобно ввести «высоту» — <em>потенциал</em> φ = W/q: энергия пробного заряда, делённая на его величину. Единица — вольт: 1 В = 1 Дж/Кл. У точечного заряда <em>φ = k·q/r</em>: потенциал убывает медленнее напряжённости (1/r против 1/r²). Потенциалы нескольких зарядов просто складываются — это проще, чем складывать векторы полей.</p><p>Работа поля при переносе заряда зависит только от разности потенциалов: <em>A = q·(φ₁ − φ₂) = q·U</em>. В однородном поле <em>E = U/d</em>. Линии, на которых потенциал одинаков (эквипотенциали), всегда перпендикулярны силовым линиям — как горизонтали на карте перпендикулярны линии крутого спуска.</p>',
    '<p>An electric field does work on a charge like gravity on a stone. So it is handy to introduce a “height” — the <em>potential</em> φ = W/q: the energy of a test charge divided by its size. The unit is the volt: 1 V = 1 J/C. For a point charge <em>φ = k·q/r</em>: the potential falls more slowly than the field strength (1/r versus 1/r²). The potentials of several charges simply add — easier than adding field vectors.</p><p>The work of the field in moving a charge depends only on the potential difference: <em>A = q·(φ₁ − φ₂) = q·U</em>. In a uniform field <em>E = U/d</em>. Lines of equal potential (equipotentials) are always perpendicular to the field lines — as contour lines on a map are perpendicular to the line of steepest descent.</p>')
 + formula('φ = k·q / r,   A = q·U,   E = U / d', '1 В = 1 Дж/Кл; k = 8,99·10⁹ Н·м²/Кл²', '1 V = 1 J/C; k = 8.99·10⁹ N·m²/C²'),
 lab1)

lab2 = model(2, 'ТЕОРЕМА ГАУССА И ЗАРЯЖЕННЫЙ ШАР', 'GAUSS’S LAW AND A CHARGED SPHERE', 'gsSvg', '0 0 600 250',
  slider('gq', 'Заряд шара Q (нКл)', 'Charge of the sphere Q (nC)', 1, 20, 1, 10) + slider('gR', 'Радиус шара R (см)', 'Radius of the sphere R (cm)', 5, 30, 1, 10) + slider('gr', 'Радиус сферы наблюдения r (см)', 'Radius of the observation sphere r (cm)', 1, 60, 1, 20),
  stats([('gE', 'Напряжённость E на расстоянии r', 'Field strength E at distance r'), ('gF', 'Поток через сферу: Φ = E·4π·r²', 'Flux through the sphere: Φ = E·4π·r²'), ('gQ', 'Q / ε₀ (для сравнения)', 'Q / ε₀ (for comparison)')]),
  'gsFb', 'Схема условная: проводящий шар; заряд сидит на его поверхности. ε₀ = 8,85·10⁻¹² Ф/м.',
  'A schematic drawing: a conducting sphere; the charge sits on its surface. ε₀ = 8.85·10⁻¹² F/m.')
s2 = section('gauss', 'Теорема Гаусса: заряд внутри — поле снаружи', 'Gauss’s law: the charge inside sets the field outside',
 bd('<p>Поток поля через замкнутую поверхность — это сумма «E·площадь» по всей поверхности. Теорема Гаусса утверждает: он зависит только от заряда внутри: <em>Φ = Q/ε₀</em>. Если заряд симметричен, это сразу даёт поле. Для шара радиуса <em>R</em> поверхность радиуса <em>r &gt; R</em> даёт <em>E·4πr² = Q/ε₀</em>, то есть <em>E = k·Q/r²</em>: снаружи шар действует как точечный заряд. Для бесконечной заряженной плоскости <em>E = σ/(2ε₀)</em>, между двумя разноимённо заряженными пластинами — <em>E = σ/ε₀</em>.</p><p>У проводника заряд уходит на поверхность, а внутри поле равно нулю: внутри нет заряда, значит, нет и потока. Поэтому металлический кузов машины или клетка Фарадея защищают от внешних полей — в том числе при ударе молнии.</p>',
    '<p>The flux of a field through a closed surface is the sum of “E·area” over the whole surface. Gauss’s law states that it depends only on the charge inside: <em>Φ = Q/ε₀</em>. If the charge is symmetric, this gives the field at once. For a sphere of radius <em>R</em> a surface of radius <em>r &gt; R</em> gives <em>E·4πr² = Q/ε₀</em>, that is <em>E = k·Q/r²</em>: from outside the sphere acts as a point charge. For an infinite charged plane <em>E = σ/(2ε₀)</em>; between two oppositely charged plates <em>E = σ/ε₀</em>.</p><p>In a conductor the charge moves to the surface and the field inside is zero: there is no charge inside, so there is no flux. That is why a metal car body or a Faraday cage protects against outside fields — lightning strikes included.</p>')
 + formula('Φ = E·S = Q / ε₀,   E = k·Q / r²  (r ≥ R),   E = 0  (r &lt; R)', 'ε₀ = 1/(4π·k) = 8,85·10⁻¹² Ф/м', 'ε₀ = 1/(4π·k) = 8.85·10⁻¹² F/m'),
 lab2)

lab3 = model(3, 'РАЗГОН В ПОЛЕ', 'ACCELERATION IN A FIELD', 'acSvg', '0 0 600 250',
  select('ap', 'Частица', 'Particle') + slider('au', 'Напряжение U (В)', 'Voltage U (V)', 10, 2000, 10, 500),
  stats([('aK', 'Приобретённая энергия A = q·U', 'Energy gained A = q·U'), ('aV', 'Скорость v = √(2·q·U / m)', 'Speed v = √(2·q·U / m)'), ('aC', 'Доля скорости света', 'Fraction of the speed of light')]),
  'acFb', 'Схема условная: частица стартует с покоя у пластины с тем же знаком заряда; поправки теории относительности малы при v ≪ c.',
  'A schematic drawing: the particle starts at rest at the plate with the same sign of charge; relativistic corrections are small when v ≪ c.')
s3 = section('accel', 'Электронвольт и разгон частиц', 'The electronvolt and accelerating particles',
 bd('<p>Заряд <em>q</em>, пройдя разность потенциалов <em>U</em>, набирает кинетическую энергию <em>q·U</em>. Для элементарного заряда это удобная единица — <em>электронвольт</em>: 1 эВ = 1,602·10⁻¹⁹ Дж, энергия электрона после ускорения напряжением 1 В. Из <em>q·U = m·v²/2</em> получаем скорость. Электрон после 100 В летит со скоростью около 6 000 км/с; протон после того же напряжения — в 43 раза медленнее, потому что тяжелее в 1836 раз.</p><p>Так работали кинескопы старых телевизоров и осциллографы, так устроены рентгеновские трубки и электронные микроскопы, а ускорители частиц — тот же принцип, повторённый множество раз.</p>',
    '<p>A charge <em>q</em> that passes through a potential difference <em>U</em> gains kinetic energy <em>q·U</em>. For an elementary charge there is a convenient unit — the <em>electronvolt</em>: 1 eV = 1.602·10⁻¹⁹ J, the energy of an electron after acceleration through 1 V. From <em>q·U = m·v²/2</em> we get the speed. An electron after 100 V moves at about 6,000 km/s; a proton after the same voltage is 43 times slower because it is 1,836 times heavier.</p><p>This is how the picture tubes of old televisions and oscilloscopes worked, and how X-ray tubes and electron microscopes are built; particle accelerators use the same principle repeated many times.</p>')
 + formula('q·U = m·v² / 2,   1 эВ = 1,602·10⁻¹⁹ Дж', 'при v ≪ c', 'for v ≪ c'),
 lab3)

tasks = [
 task(1, 'Потенциал и поле', 'Potential and field', 'Точечный заряд 5 нКл. Найдите потенциал и напряжённость на расстоянии 30 см.', 'A point charge of 5 nC. Find the potential and the field strength at a distance of 30 cm.',
  'q = 5·10⁻⁹ Кл, r = 0,3 м', 'q = 5·10⁻⁹ C, r = 0.3 m', 'φ = k·q / r = 8,99·10⁹ · 5·10⁻⁹ / 0,3 ≈ 150 В.<br>E = k·q / r² = 8,99·10⁹ · 5·10⁻⁹ / 0,09 ≈ 500 В/м.', 'φ = k·q / r = 8.99·10⁹ · 5·10⁻⁹ / 0.3 ≈ 150 V.<br>E = k·q / r² = 8.99·10⁹ · 5·10⁻⁹ / 0.09 ≈ 500 V/m.', 'φ ≈ 150 В, E ≈ 500 В/м.', 'φ ≈ 150 V, E ≈ 500 V/m.', True),
 task(2, 'Работа поля', 'Work of the field', 'Заряд 2 нКл переносят из точки с потенциалом 300 В в точку с потенциалом 100 В. Какую работу совершает поле?', 'A charge of 2 nC is moved from a point at a potential of 300 V to a point at 100 V. What work does the field do?',
  'q = 2·10⁻⁹ Кл, φ₁ = 300 В, φ₂ = 100 В', 'q = 2·10⁻⁹ C, φ₁ = 300 V, φ₂ = 100 V', 'A = q·(φ₁ − φ₂) = 2·10⁻⁹ · 200 = 4·10⁻⁷ Дж.', 'A = q·(φ₁ − φ₂) = 2·10⁻⁹ · 200 = 4·10⁻⁷ J.', '4·10⁻⁷ Дж = 0,4 мкДж; работа положительна — заряд «скатился» к меньшему потенциалу.', '4·10⁻⁷ J = 0.4 μJ; the work is positive — the charge “rolled down” to the lower potential.'),
 task(3, 'Диполь', 'A dipole', 'Заряды +4 нКл и −4 нКл находятся на расстоянии 20 см. Найдите потенциал и напряжённость в середине между ними.', 'Charges +4 nC and −4 nC are 20 cm apart. Find the potential and the field strength at the midpoint.',
  'r = 0,1 м от каждого', 'r = 0.1 m from each', 'Потенциалы складываются: φ = k·4·10⁻⁹/0,1 − k·4·10⁻⁹/0,1 = 0.<br>Поля направлены в одну сторону (к отрицательному): E = 2 · k·q/r² = 2 · 8,99·10⁹ · 4·10⁻⁹ / 0,01 ≈ 7,2·10³ В/м.', 'The potentials add: φ = k·4·10⁻⁹/0.1 − k·4·10⁻⁹/0.1 = 0.<br>The fields point the same way (towards the negative charge): E = 2 · k·q/r² = 2 · 8.99·10⁹ · 4·10⁻⁹ / 0.01 ≈ 7.2·10³ V/m.', 'φ = 0, E ≈ 7,2 кВ/м. Потенциал нулевой, а поле — нет: это разные величины.', 'φ = 0, E ≈ 7.2 kV/m. The potential is zero but the field is not: they are different quantities.'),
 task(4, 'Поток поля', 'Flux of the field', 'Внутри замкнутой поверхности находится заряд 8,85 нКл. Найдите поток напряжённости через эту поверхность.', 'A charge of 8.85 nC is inside a closed surface. Find the flux of the field strength through the surface.',
  'Q = 8,85·10⁻⁹ Кл, ε₀ = 8,85·10⁻¹² Ф/м', 'Q = 8.85·10⁻⁹ C, ε₀ = 8.85·10⁻¹² F/m', 'Φ = Q / ε₀ = 8,85·10⁻⁹ / 8,85·10⁻¹² = 1000 В·м.', 'Φ = Q / ε₀ = 8.85·10⁻⁹ / 8.85·10⁻¹² = 1,000 V·m.', '1000 В·м; форма поверхности не важна.', '1,000 V·m; the shape of the surface does not matter.'),
 task(5, 'Заряженный проводящий шар', 'A charged conducting sphere', 'Проводящий шар радиусом 10 см несёт заряд 10 нКл. Найдите напряжённость на расстоянии 20 см от центра, на расстоянии 5 см и потенциал поверхности шара.', 'A conducting sphere of radius 10 cm carries a charge of 10 nC. Find the field strength 20 cm from the centre, 5 cm from the centre and the potential of the surface.',
  'R = 0,1 м, Q = 10⁻⁸ Кл', 'R = 0.1 m, Q = 10⁻⁸ C', 'При r = 0,2 м: E = k·Q / r² = 8,99·10⁹ · 10⁻⁸ / 0,04 ≈ 2,2·10³ В/м.<br>При r = 0,05 м внутри проводника E = 0.<br>φ(R) = k·Q / R = 8,99·10⁹ · 10⁻⁸ / 0,1 ≈ 900 В.', 'At r = 0.2 m: E = k·Q / r² = 8.99·10⁹ · 10⁻⁸ / 0.04 ≈ 2.2·10³ V/m.<br>At r = 0.05 m, inside the conductor, E = 0.<br>φ(R) = k·Q / R = 8.99·10⁹ · 10⁻⁸ / 0.1 ≈ 900 V.', '≈ 2,2 кВ/м; 0; ≈ 900 В. Потенциал внутри шара постоянен и равен 900 В.', '≈ 2.2 kV/m; 0; ≈ 900 V. The potential inside the sphere is constant, equal to 900 V.'),
 task(6, 'Электрон в электронной пушке', 'An electron in an electron gun', 'Электрон ускорен напряжением 500 В из состояния покоя. Найдите его энергию в эВ и скорость. (m = 9,11·10⁻³¹ кг, e = 1,602·10⁻¹⁹ Кл.)', 'An electron is accelerated from rest by 500 V. Find its energy in eV and its speed. (m = 9.11·10⁻³¹ kg, e = 1.602·10⁻¹⁹ C.)',
  'U = 500 В', 'U = 500 V', 'A = e·U = 500 эВ = 500 · 1,602·10⁻¹⁹ ≈ 8,0·10⁻¹⁷ Дж.<br>v = √(2·A / m) = √(2 · 8,0·10⁻¹⁷ / 9,11·10⁻³¹) ≈ 1,3·10⁷ м/с.', 'A = e·U = 500 eV = 500 · 1.602·10⁻¹⁹ ≈ 8.0·10⁻¹⁷ J.<br>v = √(2·A / m) = √(2 · 8.0·10⁻¹⁷ / 9.11·10⁻³¹) ≈ 1.3·10⁷ m/s.', '500 эВ и ≈ 1,3·10⁷ м/с — около 4 % скорости света, расчёт без поправок ещё допустим.', '500 eV and ≈ 1.3·10⁷ m/s — about 4 % of the speed of light, so a calculation without corrections is still acceptable.'),
]

quiz = [
 qz('Что такое потенциал точечного заряда на расстоянии r?', 'φ = k·q / r', 'φ = k·q / r²', 'φ = k·q·r', 'Потенциал убывает как 1/r, а напряжённость — как 1/r².',
    'What is the potential of a point charge at distance r?', 'φ = k·q / r', 'φ = k·q / r²', 'φ = k·q·r', 'The potential falls as 1/r and the field strength as 1/r².'),
 qz('Чему равна работа поля при переносе заряда q между точками с разностью потенциалов U?', 'A = q·U', 'A = q / U', 'A = q·U²', 'Работа не зависит от пути, только от разности потенциалов.',
    'What is the work of the field in moving a charge q between points with potential difference U?', 'A = q·U', 'A = q / U', 'A = q·U²', 'The work does not depend on the path, only on the potential difference.'),
 qz('Как расположены эквипотенциальные линии относительно силовых?', 'Перпендикулярно', 'Параллельно', 'Под углом 45°', 'Вдоль эквипотенциали поле работы не совершает.',
    'How do equipotential lines lie relative to field lines?', 'Perpendicular', 'Parallel', 'At 45°', 'Along an equipotential the field does no work.'),
 qz('Чему равна напряжённость поля внутри заряженного проводящего шара?', 'Нулю', 'k·Q / R²', 'k·Q / R', 'Заряд уходит на поверхность, внутри поток равен нулю.',
    'What is the field strength inside a charged conducting sphere?', 'Zero', 'k·Q / R²', 'k·Q / R', 'The charge goes to the surface; inside, the flux is zero.'),
 qz('От чего зависит поток поля через замкнутую поверхность?', 'Только от заряда внутри', 'От формы поверхности', 'От заряда снаружи', 'Φ = Q / ε₀.',
    'What does the flux through a closed surface depend on?', 'Only on the charge inside', 'The shape of the surface', 'The charge outside', 'Φ = Q / ε₀.'),
 qz('Электрон и протон прошли одно напряжение. У кого больше скорость?', 'У электрона', 'У протона', 'Одинаковы', 'Энергии равны (q·U), а масса электрона меньше.',
    'An electron and a proton passed through the same voltage. Which has the greater speed?', 'The electron', 'The proton', 'They are equal', 'The energies are equal (q·U) but the electron has a smaller mass.'),
 qz('Сколько джоулей в одном электронвольте?', '1,6·10⁻¹⁹', '1,6·10⁻⁹', '1,6·10¹⁹', 'Это энергия элементарного заряда при разности потенциалов 1 В.',
    'How many joules are in one electronvolt?', '1.6·10⁻¹⁹', '1.6·10⁻⁹', '1.6·10¹⁹', 'It is the energy of an elementary charge at a potential difference of 1 V.'),
 qz('Почему в металлическом кузове автомобиля безопасно во время грозы?', 'Внутри проводящей оболочки поле почти нулевое', 'Колёса — изоляторы, а ток не течёт', 'Молния не ударяет в машины', 'Заряд растекается по внешней поверхности кузова.',
    'Why is it safe inside a metal car body during a thunderstorm?', 'Inside a conducting shell the field is almost zero', 'The wheels are insulators so no current flows', 'Lightning never strikes cars', 'The charge spreads over the outer surface of the body.'),
]

js = JSL + r'''
const K=8.99e9,E0=8.854e-12,QE=1.602e-19,MS=[9.109e-31,1.6726e-27];
const T={ru:{pvL:"Потенциал и напряжённость точечного заряда",gsL:"Поле заряженного проводящего шара",acL:"Частица в поле плоского конденсатора",parts:["Электрон","Протон"]},
 en:{pvL:"Potential and field strength of a point charge",gsL:"The field of a charged conducting sphere",acL:"A particle in the field of a parallel-plate capacitor",parts:["Electron","Proton"]}};
function drawPv(){const q=+$("pq").value*1e-9,r=+$("pr").value/100,V=K*q/r,E=K*Math.abs(q)/(r*r),W=1e-9*V;
 let g='<line x1="60" y1="210" x2="560" y2="210" stroke="#18181a" stroke-width="1.5"/><line x1="60" y1="30" x2="60" y2="210" stroke="#18181a" stroke-width="1.5"/>';
 let a='',b='';for(let i=0;i<=95;i++){const rc=0.05+i*0.01,x=60+(rc-0.05)/0.95*500;a+=(i?"L":"M")+x+" "+(210-170*0.05/rc)+" ";b+=(i?"L":"M")+x+" "+(210-170*Math.pow(0.05/rc,2))+" "}
 g+='<path d="'+b+'" fill="none" stroke="#b6533f" stroke-width="2" stroke-dasharray="6 4"/><path d="'+a+'" fill="none" stroke="#3f5f8f" stroke-width="3"/>';
 const x=60+(r-0.05)/0.95*500;g+='<line x1="'+x+'" y1="210" x2="'+x+'" y2="'+(210-170*0.05/r)+'" stroke="#66666b" stroke-dasharray="3 3"/><circle cx="'+x+'" cy="'+(210-170*0.05/r)+'" r="6" fill="#3f5f8f"/>';
 g+=svgText(310,236,U("расстояние r, см (5 … 100)","distance r, cm (5 … 100)"),"#18181a","middle",12)+svgText(240,50,"— φ","#3f5f8f","middle",13)+svgText(330,50,"- - E","#b6533f","middle",13);
 $("pvSvg").innerHTML=g;$("pqOut").textContent=fmt(q*1e9,0)+" "+U("нКл","nC");$("prOut").textContent=fmt(r*100,0)+" "+U("см","cm");
 $("pV").textContent=fmt(V,1)+" "+U("В","V");$("pE").textContent=fmt(E,1)+" "+U("В/м","V/m");$("pW").textContent=sci(W,2)+" "+U("Дж","J");
 $("pvFb").textContent=q===0?U("Заряд нулевой — поле и потенциал отсутствуют.","The charge is zero — there is no field or potential."):q>0?U("Положительный заряд: потенциал положителен, пробный положительный заряд отталкивается.","A positive charge: the potential is positive and a positive test charge is repelled."):U("Отрицательный заряд: потенциал отрицателен, пробный положительный заряд притягивается.","A negative charge: the potential is negative and a positive test charge is attracted.")}
["pq","pr"].forEach(id=>$(id).addEventListener("input",drawPv));
function drawGs(){const Q=+$("gq").value*1e-9,R=+$("gR").value/100,r=+$("gr").value/100;
 const E=r<R?0:K*Q/(r*r),F=E*4*Math.PI*r*r,s=1.9;
 let g='<circle cx="140" cy="125" r="'+R*100*s+'" fill="#e8e3d3" stroke="#18181a" stroke-width="2"/><circle cx="140" cy="125" r="'+r*100*s+'" fill="none" stroke="#b6533f" stroke-width="2.5" stroke-dasharray="6 4"/>';
 for(let i=0;i<12;i++){const a=i*Math.PI/6;g+=svgText(140+Math.cos(a)*R*100*s,125+Math.sin(a)*R*100*s+4,"+","#b6533f","middle",13)}
 const Em=K*Q/(R*R);let p='M330 210 ';for(let i=0;i<=60;i++){const rc=i/100,x=330+i*4.2,e=rc<R?0:K*Q/(rc*rc);p+='L'+x+' '+(210-150*e/Em)+' '}
 g+='<line x1="330" y1="210" x2="585" y2="210" stroke="#18181a"/><line x1="330" y1="40" x2="330" y2="210" stroke="#18181a"/><path d="'+p+'" fill="none" stroke="#3f5f8f" stroke-width="3"/>';
 const xr=330+r*100*4.2;g+='<circle cx="'+xr+'" cy="'+(210-150*E/Em)+'" r="6" fill="#b6533f"/>'+svgText(457,232,U("r, см (0 … 60)","r, cm (0 … 60)"),"#18181a","middle",12)+svgText(457,34,"E(r)","#18181a","middle",12);
 $("gsSvg").innerHTML=g;$("gqOut").textContent=fmt(Q*1e9,0)+" "+U("нКл","nC");$("gROut").textContent=fmt(R*100,0)+" "+U("см","cm");$("grOut").textContent=fmt(r*100,0)+" "+U("см","cm");
 $("gE").textContent=fmt(E,0)+" "+U("В/м","V/m");$("gF").textContent=fmt(F,0)+" "+U("В·м","V·m");$("gQ").textContent=fmt(Q/E0,0)+" "+U("В·м","V·m");
 $("gsFb").textContent=r<R?U("Сфера наблюдения внутри проводника: заряда внутри неё нет — поток и поле равны нулю.","The observation sphere lies inside the conductor: no charge inside it — the flux and the field are zero."):U("Поток через сферу равен Q/ε₀ при любом r > R — поле падает как 1/r², а площадь растёт как r².","The flux through the sphere equals Q/ε₀ for any r > R — the field falls as 1/r² while the area grows as r².")}
["gq","gR","gr"].forEach(id=>$(id).addEventListener("input",drawGs));
function drawAc(){const k=+$("ap").value,m=MS[k],U_=+$("au").value,A=U_,v=Math.sqrt(2*QE*U_/m);
 let g='<rect x="110" y="40" width="10" height="170" fill="'+(k===0?"#3f5f8f":"#b6533f")+'"/><rect x="480" y="40" width="10" height="170" fill="'+(k===0?"#b6533f":"#3f5f8f")+'"/>';
 g+=svgText(115,32,k===0?"−":"+","#18181a","middle",16)+svgText(485,32,k===0?"+":"−","#18181a","middle",16);
 for(let i=0;i<5;i++){const y=65+i*35;g+='<line x1="130" y1="'+y+'" x2="470" y2="'+y+'" stroke="#c9c2b0"/>'}
 const L=Math.min(300,30+Math.pow(v/3e7,0.5)*270),x0=135,dir=1;
 g+='<circle cx="'+x0+'" cy="125" r="'+(k===0?6:9)+'" fill="'+(k===0?"#3f5f8f":"#b6533f")+'"/><line x1="'+x0+'" y1="125" x2="'+(x0+dir*L)+'" y2="125" stroke="#18181a" stroke-width="3"/><path d="M'+(x0+dir*L)+' 125 l'+(-dir*12)+' -7 l0 14z" fill="#18181a"/>'+svgText(300,100,"v","#18181a","middle",14);
 $("acSvg").innerHTML=g;$("auOut").textContent=U_+" "+U("В","V");
 $("aK").textContent=A+" "+U("эВ","eV")+" = "+sci(A*QE,2)+" "+U("Дж","J");$("aV").textContent=fmt(v/1000,0)+" "+U("км/с","km/s");$("aC").textContent=fmt(v/2.998e8*100,2)+" %";
 $("acFb").textContent=v>0.1*2.998e8?U("Скорость больше 10 % скорости света — нужны поправки теории относительности.","The speed is above 10 % of the speed of light — relativistic corrections are needed."):U("Эта формула верна: скорость много меньше скорости света.","The formula holds: the speed is much less than the speed of light.")}
$("au").addEventListener("input",drawAc);$("ap").addEventListener("change",drawAc);
const LAB={ru:{pvSvg:T.ru.pvL,gsSvg:T.ru.gsL,acSvg:T.ru.acL},en:{pvSvg:T.en.pvL,gsSvg:T.en.gsL,acSvg:T.en.acL}};
function drawAll(){fillSel("ap",T[lang].parts,0);drawPv();drawGs();drawAc()}
'''

c = dict(n='53', slug='53-electrostatics-in-detail.html', block='X', level_ru='УГЛУБЛЁННО', level_en='ADVANCED',
 title=('Электростатика в деталях', 'Electrostatics in detail'),
 desc='Глава 53 Атласа физики: потенциал и разность потенциалов, эквипотенциали, теорема Гаусса, поле заряженного шара, электронвольт и разгон частиц.',
 lead=('Почему в машине безопасно в грозу. Потенциал, теорема Гаусса и разгон заряженных частиц.',
       'Why a car is safe in a thunderstorm. Potential, Gauss’s law and the acceleration of charged particles.'),
 toc=[('riddle', 'Загадка', 'Puzzle'), ('potential', 'Потенциал', 'Potential'), ('gauss', 'Теорема Гаусса', 'Gauss’s law'), ('accel', 'Электронвольт', 'The electronvolt'), ('tasks', 'Задачи', 'Worked problems'), ('quiz', 'Тест', 'Quiz')],
 riddle=('<p>Водитель на горном перевале попал в грозу. Молния ударила в машину, но люди внутри остались невредимы, хотя кузов был под токами в десятки тысяч ампер, а колёса — резиновые.</p><p>Что защитило пассажиров?</p>',
         '<p>A driver on a mountain pass was caught in a thunderstorm. Lightning struck the car yet the people inside were unharmed, although currents of tens of thousands of amperes passed through the body and the wheels are rubber.</p><p>What protected the passengers?</p>'),
 hint=stdhint('Теорема Гаусса и заряженный шар', 'Gauss’s law and a charged sphere'),
 sections=[s1, s2, s3], tasks=tasks, quiz=quiz,
 answer_h=('Разгадка: внутри проводящей оболочки поля нет', 'The answer: there is no field inside a conducting shell'),
 answer=('<p>Металлический кузов — замкнутая проводящая оболочка. Заряды молнии растекаются по её внешней поверхности, а внутри, по теореме Гаусса, зарядов нет, значит, нет и поля (модель 2: при r &lt; R напряжённость равна нулю). Резина колёс тут почти ни при чём: воздух между облаком и землёй пробивается и на многие метры. Опасно касаться металла кузова изнутри в местах, где есть разрыв, и высовываться наружу; в кабриолете с тканевой крышей такой защиты нет.</p>',
         '<p>A metal body is a closed conducting shell. The lightning charge spreads over its outer surface and inside, by Gauss’s law, there is no charge, so there is no field (model 2: for r &lt; R the field strength is zero). The rubber of the wheels is hardly relevant: air between cloud and ground breaks down over many metres anyway. It is risky to touch the metal body from inside where there is a gap, or to lean outside; a convertible with a fabric roof has no such protection.</p>'),
 sources=[
  ('Потенциал, теорема Гаусса, проводники —', 'Potential, Gauss’s law, conductors —', LINK('https://openstax.org/books/university-physics-volume-2/pages/6-introduction', 'OpenStax University Physics, Vol. 2, гл. 6–7') + ', ' + LINK('https://en.wikipedia.org/wiki/Gauss%27s_law', 'Wikipedia: Gauss’s law')),
  ('Константы k, ε₀, e, m (CODATA) —', 'Constants k, ε₀, e, m (CODATA) —', LINK('https://physics.nist.gov/cuu/Constants/', 'NIST: Fundamental Physical Constants')),
  ('Молния и автомобиль —', 'Lightning and a car —', LINK('https://www.weather.gov/safety/lightning-vehicles', 'NWS: Lightning safety — vehicles'))],
 note=stdnote('Модели рассматривают идеальный шар и однородное поле; настоящие заряженные тела имеют неоднородное распределение заряда.', 'The models treat an ideal sphere and a uniform field; real charged bodies have a non-uniform charge distribution.'),
 prev=('52-quantum-mechanics.html', 'Глава 52 · Квантовая механика: волны вещества', 'Chapter 52 · Quantum mechanics: matter waves'),
 next=('54-elementary-particles.html', 'Глава 54 · Элементарные частицы', 'Chapter 54 · Elementary particles'),
 js=js)
build(c)
