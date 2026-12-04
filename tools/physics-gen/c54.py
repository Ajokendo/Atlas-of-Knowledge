# -*- coding: utf-8 -*-
from h5 import *
from JSLIB import JSL

lab1 = model(1, 'СТАНДАРТНАЯ МОДЕЛЬ', 'THE STANDARD MODEL', 'smSvg', '0 0 600 250',
  select('sp', 'Частица', 'Particle'),
  stats([('sC', 'Класс', 'Class'), ('sQ', 'Электрический заряд (в единицах e)', 'Electric charge (in units of e)'), ('sM', 'Масса', 'Mass'), ('sS', 'Спин', 'Spin'), ('sI', 'Взаимодействия', 'Interactions')]),
  'smFb', 'Схема условная: показаны 12 частиц вещества и 5 частиц-переносчиков; античастицы не нарисованы. Массы кварков — «токовые».',
  'A schematic drawing: 12 matter particles and 5 force carriers are shown; antiparticles are not drawn. The quark masses are “current” masses.')
s1 = section('standard', 'Из чего всё состоит', 'What everything is made of',
 bd('<p>Атомы состоят из электронов и ядер, ядра — из протонов и нейтронов, а те — из кварков. Современная теория, <em>Стандартная модель</em>, насчитывает 12 частиц вещества. Это шесть кварков (верхний и нижний, очарованный и странный, истинный и прелестный) и шесть лептонов: электрон, мюон, тау и три нейтрино. Они образуют три «поколения»: обычное вещество построено только из первого — u, d и электрона; остальные тяжелее и быстро распадаются.</p><p>Силы возникают от обмена частицами-переносчиками: фотон переносит электромагнитное взаимодействие, глюоны — сильное, бозоны W и Z — слабое (оно отвечает за бета-распад). Бозон Хиггса связан с механизмом, дающим массу другим частицам; его открыли в 2012 году на Большом адронном коллайдере. Протон — это <em>uud</em>, нейтрон — <em>udd</em>: заряды 2/3 + 2/3 − 1/3 = +1 и 2/3 − 1/3 − 1/3 = 0.</p>',
    '<p>Atoms consist of electrons and nuclei, nuclei of protons and neutrons, and these of quarks. The modern theory, the <em>Standard Model</em>, lists 12 matter particles: six quarks (up and down, charm and strange, top and bottom) and six leptons: the electron, muon, tau and three neutrinos. They form three “generations”: ordinary matter is built from the first only — u, d and the electron; the others are heavier and decay quickly.</p><p>Forces arise from the exchange of carrier particles: the photon carries the electromagnetic interaction, gluons the strong one, and the W and Z bosons the weak one (responsible for beta decay). The Higgs boson is tied to the mechanism that gives other particles their mass; it was discovered in 2012 at the Large Hadron Collider. A proton is <em>uud</em> and a neutron is <em>udd</em>: charges 2/3 + 2/3 − 1/3 = +1 and 2/3 − 1/3 − 1/3 = 0.</p>')
 + formula('p = uud,   n = udd', 'заряд u = +2/3, заряд d = −1/3', 'charge of u = +2/3, charge of d = −1/3'),
 lab1)

lab2 = model(2, 'ЗАКОНЫ СОХРАНЕНИЯ В РЕАКЦИЯХ', 'CONSERVATION LAWS IN REACTIONS', 'rxSvg', '0 0 600 250',
  select('rr', 'Реакция', 'Reaction'),
  stats([('rQ', 'Заряд: слева → справа', 'Charge: left → right'), ('rB', 'Барионное число: слева → справа', 'Baryon number: left → right'), ('rL', 'Лептонное число: слева → справа', 'Lepton number: left → right'), ('rM', 'Энергия покоя (МэВ): слева → справа', 'Rest energy (MeV): left → right')]),
  'rxFb', 'Схема условная: считается, что исходные частицы покоятся; нейтрино считаем безмассовыми; антилептоны несут лептонное число −1.',
  'A schematic drawing: the initial particles are assumed to be at rest; neutrinos are taken as massless; antileptons carry lepton number −1.')
s2 = section('conserve', 'Что разрешено, а что запрещено', 'What is allowed and what is forbidden',
 bd('<p>Превращения частиц подчиняются законам сохранения. Электрический заряд, барионное число (протон и нейтрон — по +1, кварк — 1/3) и лептонное число (электрон и нейтрино +1, их античастицы −1) в реакции не меняются. Сумма энергии покоя тоже не может вырасти сама собой: распад идёт, только если исходная частица тяжелее продуктов, а разность уносится как кинетическая энергия.</p><p>Поэтому свободный нейтрон распадается на протон, электрон и антинейтрино (в среднем за 15 минут), а протон — нет: он легче и лёгких барионов уже нет. Распад протона не обнаружен, и эксперименты показывают, что его время жизни не меньше 10³⁴ лет.</p>',
    '<p>Transformations of particles obey conservation laws. In a reaction the electric charge, baryon number (proton and neutron +1 each, a quark 1/3) and lepton number (electron and neutrino +1, their antiparticles −1) do not change. The sum of rest energies cannot grow by itself either: a decay goes only if the initial particle is heavier than the products, and the difference is carried away as kinetic energy.</p><p>Therefore a free neutron decays into a proton, an electron and an antineutrino (in about 15 minutes on average), while a proton does not: it is lighter and there are no lighter baryons. Proton decay has not been observed, and experiments show its lifetime is at least 10³⁴ years.</p>')
 + formula('заряд, B, L: Σ(слева) = Σ(справа);   M(слева) ≥ M(справа)', 'для распада из состояния покоя', 'for a decay from rest'),
 lab2)

lab3 = model(3, 'УСКОРИТЕЛЬ ПРОТОНОВ', 'A PROTON ACCELERATOR', 'axSvg', '0 0 600 250',
  slider('ae', 'Энергия протона E (шкала логарифмическая)', 'Proton energy E (logarithmic scale)', 0, 4, 0.01, 3.83),
  stats([('aE', 'Энергия протона E', 'Proton energy E'), ('aG', 'Фактор Лоренца γ = E / (m·c²)', 'Lorentz factor γ = E / (m·c²)'), ('aD', 'На сколько скорость меньше c: c − v', 'By how much the speed is below c: c − v'), ('aS', 'Энергия встречных пучков 2E', 'Energy of colliding beams 2E')]),
  'axFb', 'Схема условная: шкала энергии логарифмическая; масса протона m·c² = 0,938 ГэВ; энергия E — полная.',
  'A schematic drawing: the energy scale is logarithmic; the proton mass m·c² = 0.938 GeV; E is the total energy.')
s3 = section('accelerator', 'Ускорители: рождение новых частиц', 'Accelerators: making new particles',
 bd('<p>Энергия — это и есть масса: <em>E = m·c²</em>. Если столкнуть два протона со встречными пучками, их энергия может превратиться в новые частицы, масса которых во много раз больше массы протона. Чем выше энергия, тем тяжелее частицу удаётся создать. Для бозона Хиггса (125 ГэВ, около 133 масс протона) нужно, чтобы доступная энергия превышала 125 ГэВ; на Большом адронном коллайдере каждый пучок несёт около 6,8 ТэВ.</p><p>При такой энергии протон движется почти со скоростью света: γ ≈ 7 000, а до c не хватает всего нескольких метров в секунду. Это ещё одно подтверждение теории относительности — тех же эффектов, что и в главе 49.</p>',
    '<p>Energy is mass: <em>E = m·c²</em>. If two protons are collided head-on, their energy can turn into new particles with a mass many times that of a proton. The higher the energy, the heavier the particle that can be made. For the Higgs boson (125 GeV, about 133 proton masses) the available energy must exceed 125 GeV; at the Large Hadron Collider each beam carries about 6.8 TeV.</p><p>At such energy a proton moves almost at the speed of light: γ ≈ 7,000 and it falls short of c by only a few metres per second. This is yet another confirmation of the theory of relativity — the same effects as in chapter 49.</p>')
 + formula('E = γ·m·c²,   1 − v/c ≈ 1 / (2·γ²)', 'при γ ≫ 1', 'for γ ≫ 1'),
 lab3)

tasks = [
 task(1, 'Кварки в частицах', 'Quarks in particles', 'Найдите заряды протона (uud) и нейтрона (udd), если u = +2/3, d = −1/3 (в единицах e).', 'Find the charges of the proton (uud) and the neutron (udd) if u = +2/3, d = −1/3 (in units of e).',
  'u = +2/3, d = −1/3', 'u = +2/3, d = −1/3', 'Протон: 2/3 + 2/3 − 1/3 = +1.<br>Нейтрон: 2/3 − 1/3 − 1/3 = 0.', 'Proton: 2/3 + 2/3 − 1/3 = +1.<br>Neutron: 2/3 − 1/3 − 1/3 = 0.', '+1 и 0 — заряды, которые мы измеряем.', '+1 and 0 — the charges we measure.', True),
 task(2, 'Распад нейтрона', 'Neutron decay', 'Проверьте реакцию n → p + e⁻ + ν̄ₑ по заряду, барионному и лептонному числу.', 'Check the reaction n → p + e⁻ + ν̄ₑ for charge, baryon number and lepton number.',
  'ν̄ₑ — антинейтрино, L = −1', 'ν̄ₑ — antineutrino, L = −1', 'Заряд: 0 → +1 − 1 + 0 = 0.<br>Барионное: 1 → 1 + 0 + 0 = 1.<br>Лептонное: 0 → 0 + 1 − 1 = 0.', 'Charge: 0 → +1 − 1 + 0 = 0.<br>Baryon: 1 → 1 + 0 + 0 = 1.<br>Lepton: 0 → 0 + 1 − 1 = 0.', 'Все три числа сохраняются, реакция разрешена. Без антинейтрино нарушилось бы лептонное число.', 'All three numbers are conserved so the reaction is allowed. Without the antineutrino lepton number would be violated.'),
 task(3, 'Аннигиляция', 'Annihilation', 'Электрон и позитрон (по 0,511 МэВ) аннигилируют в покое в два фотона. Найдите энергию и длину волны каждого фотона. (hc = 1240 эВ·нм.)', 'An electron and a positron (0.511 MeV each) annihilate at rest into two photons. Find the energy and wavelength of each photon. (hc = 1,240 eV·nm.)',
  'm·c² = 0,511 МэВ = 511 000 эВ', 'm·c² = 0.511 MeV = 511,000 eV', 'Энергия делится поровну: E = 2 · 0,511 / 2 = 0,511 МэВ.<br>λ = hc / E = 1240 / 511 000 ≈ 2,4·10⁻³ нм.', 'The energy is shared equally: E = 2 · 0.511 / 2 = 0.511 MeV.<br>λ = hc / E = 1,240 / 511,000 ≈ 2.4·10⁻³ nm.', '0,511 МэВ и ≈ 2,4 пм — гамма-излучение; именно его регистрирует позитронный томограф.', '0.511 MeV and ≈ 2.4 pm — gamma rays; this is what a positron emission tomograph detects.'),
 task(4, 'Протон в коллайдере', 'A proton in a collider', 'Протон с энергией 6,8 ТэВ (m·c² = 0,938 ГэВ). Найдите γ и на сколько метров в секунду его скорость меньше c.', 'A proton of energy 6.8 TeV (m·c² = 0.938 GeV). Find γ and by how many metres per second its speed is below c.',
  'E = 6800 ГэВ', 'E = 6,800 GeV', 'γ = E / (m·c²) = 6800 / 0,938 ≈ 7250.<br>1 − v/c ≈ 1 / (2·γ²) = 1 / (2 · 5,26·10⁷) ≈ 9,5·10⁻⁹.<br>c − v ≈ 3,0·10⁸ · 9,5·10⁻⁹ ≈ 2,9 м/с.', 'γ = E / (m·c²) = 6,800 / 0.938 ≈ 7,250.<br>1 − v/c ≈ 1 / (2·γ²) = 1 / (2 · 5.26·10⁷) ≈ 9.5·10⁻⁹.<br>c − v ≈ 3.0·10⁸ · 9.5·10⁻⁹ ≈ 2.9 m/s.', 'γ ≈ 7250; скорость меньше c примерно на 3 м/с — быстрее шага человека.', 'γ ≈ 7,250; the speed is below c by about 3 m/s — roughly a person’s walking pace.'),
 task(5, 'Хиггс в массах протона', 'The Higgs in proton masses', 'Масса бозона Хиггса 125 ГэВ/c². Во сколько раз она больше массы протона (0,938 ГэВ/c²)?', 'The mass of the Higgs boson is 125 GeV/c². How many times is it greater than the proton mass (0.938 GeV/c²)?',
  'M = 125 ГэВ, m = 0,938 ГэВ', 'M = 125 GeV, m = 0.938 GeV', 'M / m = 125 / 0,938 ≈ 133.', 'M / m = 125 / 0.938 ≈ 133.', 'Около 130 масс протона — его нельзя получить, пока энергия столкновения меньше 125 ГэВ.', 'About 130 proton masses — it cannot be made while the collision energy is below 125 GeV.'),
 task(6, 'Мюоны из космоса', 'Muons from space', 'Мюон живёт в среднем 2,2 мкс. Космический мюон летит со скоростью 0,998 c (γ ≈ 15,8). Какое расстояние он пролетит за время жизни в системе Земли и без учёта относительности?', 'A muon lives 2.2 μs on average. A cosmic muon moves at 0.998 c (γ ≈ 15.8). How far does it travel in its lifetime in the Earth frame, and how far without relativity?',
  'τ = 2,2·10⁻⁶ с, v = 0,998 c', 'τ = 2.2·10⁻⁶ s, v = 0.998 c', 'Без относительности: s₀ = v·τ = 0,998 · 3,0·10⁸ · 2,2·10⁻⁶ ≈ 660 м.<br>С замедлением времени: s = γ·s₀ ≈ 15,8 · 660 ≈ 10,4 км.', 'Without relativity: s₀ = v·τ = 0.998 · 3.0·10⁸ · 2.2·10⁻⁶ ≈ 660 m.<br>With time dilation: s = γ·s₀ ≈ 15.8 · 660 ≈ 10.4 km.', '≈ 660 м против ≈ 10 км: поэтому мюоны, рождённые высоко в атмосфере, доходят до поверхности Земли.', '≈ 660 m versus ≈ 10 km: that is why muons born high in the atmosphere reach the Earth’s surface.'),
]

quiz = [
 qz('Из каких кварков состоит протон?', 'uud', 'udd', 'uus', 'Заряд: 2/3 + 2/3 − 1/3 = +1.',
    'Which quarks is a proton made of?', 'uud', 'udd', 'uus', 'Charge: 2/3 + 2/3 − 1/3 = +1.'),
 qz('Какая частица переносит электромагнитное взаимодействие?', 'Фотон', 'Глюон', 'Бозон Хиггса', 'Глюоны — сильное, W и Z — слабое.',
    'Which particle carries the electromagnetic interaction?', 'The photon', 'The gluon', 'The Higgs boson', 'Gluons carry the strong, W and Z the weak interaction.'),
 qz('Сколько в Стандартной модели частиц вещества (фермионов)?', '12', '6', '17', 'Шесть кварков и шесть лептонов; 17 — вместе с переносчиками.',
    'How many matter particles (fermions) are in the Standard Model?', '12', '6', '17', 'Six quarks and six leptons; 17 counting the carriers.'),
 qz('Почему свободный протон не распадается на нейтрон, позитрон и нейтрино?', 'Нейтрон тяжелее протона — не хватает энергии', 'Нарушился бы заряд', 'Нарушилось бы лептонное число', 'M(п) < M(н) + M(e⁺).',
    'Why does a free proton not decay into a neutron, a positron and a neutrino?', 'The neutron is heavier than the proton — there is not enough energy', 'Charge would be violated', 'Lepton number would be violated', 'M(p) < M(n) + M(e⁺).'),
 qz('Какой закон нарушает реакция n → p + e⁻ (без антинейтрино)?', 'Сохранение лептонного числа', 'Сохранение заряда', 'Сохранение барионного числа', 'Заряд и барионное число сохраняются, а L: 0 → +1.',
    'Which law does the reaction n → p + e⁻ (no antineutrino) violate?', 'Conservation of lepton number', 'Conservation of charge', 'Conservation of baryon number', 'Charge and baryon number are conserved, but L: 0 → +1.'),
 qz('Что происходит при аннигиляции электрона и позитрона в покое?', 'Рождаются два гамма-фотона по 0,511 МэВ', 'Рождается один протон', 'Ничего: частицы исчезают без следа', 'Энергия покоя пары (1,022 МэВ) уходит в фотоны.',
    'What happens when an electron and a positron annihilate at rest?', 'Two gamma photons of 0.511 MeV appear', 'One proton appears', 'Nothing: the particles vanish without trace', 'The rest energy of the pair (1.022 MeV) goes into photons.'),
 qz('Почему протон на ускорителе почти не ускоряется выше c, хотя его энергия растёт?', 'Скорость света — предел, растёт γ и энергия', 'Масса протона уменьшается', 'Нет сил для ускорения', 'E = γ·m·c² растёт при v → c.',
    'Why does a proton in an accelerator hardly exceed c though its energy grows?', 'The speed of light is a limit; γ and the energy grow', 'The proton mass decreases', 'There are no forces to accelerate it', 'E = γ·m·c² grows as v → c.'),
 qz('Что даёт обмен W-бозонами?', 'Слабое взаимодействие, например бета-распад', 'Сильное взаимодействие', 'Тяготение', 'Через W d-кварк превращается в u: n → p + e⁻ + ν̄.',
    'What does the exchange of W bosons give?', 'The weak interaction, for example beta decay', 'The strong interaction', 'Gravity', 'Through a W a d quark turns into u: n → p + e⁻ + ν̄.'),
]

js = JSL + r'''
const T={ru:{smL:"Частицы Стандартной модели",rxL:"Реакция и проверка законов сохранения",axL:"Энергия протона на логарифмической шкале",
 cls:["Кварк","Лептон","Переносчик взаимодействия","Бозон Хиггса"],
 gen:["I","II","III"],
 parts:["u — верхний кварк","c — очарованный кварк","t — истинный кварк","d — нижний кварк","s — странный кварк","b — прелестный кварк","e — электрон","μ — мюон","τ — тау-лептон","νₑ — электронное нейтрино","ν_μ — мюонное нейтрино","ν_τ — тау-нейтрино","γ — фотон","g — глюон","Z — бозон Z","W — бозон W","H — бозон Хиггса"],
 rx:["n → p + e⁻ + ν̄ₑ  (распад нейтрона)","μ⁻ → e⁻ + ν̄ₑ + ν_μ  (распад мюона)","e⁻ + e⁺ → γ + γ  (аннигиляция)","n → p + e⁻","p → e⁺ + γ","p → n + e⁺ + νₑ","e⁻ → νₑ + γ"]},
 en:{smL:"Particles of the Standard Model",rxL:"A reaction and a check of the conservation laws",axL:"Proton energy on a logarithmic scale",
 cls:["Quark","Lepton","Force carrier","Higgs boson"],
 gen:["I","II","III"],
 parts:["u — up quark","c — charm quark","t — top quark","d — down quark","s — strange quark","b — bottom quark","e — electron","μ — muon","τ — tau lepton","νₑ — electron neutrino","ν_μ — muon neutrino","ν_τ — tau neutrino","γ — photon","g — gluon","Z — Z boson","W — W boson","H — Higgs boson"],
 rx:["n → p + e⁻ + ν̄ₑ  (neutron decay)","μ⁻ → e⁻ + ν̄ₑ + ν_μ  (muon decay)","e⁻ + e⁺ → γ + γ  (annihilation)","n → p + e⁻","p → e⁺ + γ","p → n + e⁺ + νₑ","e⁻ → νₑ + γ"]}};
/* [symbol, class(0 quark,1 lepton,2 carrier,3 Higgs), charge text, mass ru, mass en, spin ru, spin en, x, y] */
const P=[["u",0,"+2/3","≈ 2,2 МэВ/c²","≈ 2.2 MeV/c²","1/2 · сильное, слабое, электромагнитное","1/2 · strong, weak, electromagnetic",20,20],
["c",0,"+2/3","≈ 1,27 ГэВ/c²","≈ 1.27 GeV/c²","1/2 · сильное, слабое, электромагнитное","1/2 · strong, weak, electromagnetic",118,20],
["t",0,"+2/3","≈ 172,7 ГэВ/c²","≈ 172.7 GeV/c²","1/2 · сильное, слабое, электромагнитное","1/2 · strong, weak, electromagnetic",216,20],
["d",0,"−1/3","≈ 4,7 МэВ/c²","≈ 4.7 MeV/c²","1/2 · сильное, слабое, электромагнитное","1/2 · strong, weak, electromagnetic",20,78],
["s",0,"−1/3","≈ 93 МэВ/c²","≈ 93 MeV/c²","1/2 · сильное, слабое, электромагнитное","1/2 · strong, weak, electromagnetic",118,78],
["b",0,"−1/3","≈ 4,18 ГэВ/c²","≈ 4.18 GeV/c²","1/2 · сильное, слабое, электромагнитное","1/2 · strong, weak, electromagnetic",216,78],
["e",1,"−1","0,511 МэВ/c²","0.511 MeV/c²","1/2 · слабое, электромагнитное","1/2 · weak, electromagnetic",20,136],
["μ",1,"−1","105,66 МэВ/c²","105.66 MeV/c²","1/2 · слабое, электромагнитное","1/2 · weak, electromagnetic",118,136],
["τ",1,"−1","1776,9 МэВ/c²","1,776.9 MeV/c²","1/2 · слабое, электромагнитное","1/2 · weak, electromagnetic",216,136],
["νₑ",1,"0","< 1 эВ/c² (очень мала)","< 1 eV/c² (very small)","1/2 · только слабое","1/2 · weak only",20,194],
["ν_μ",1,"0","< 1 эВ/c² (очень мала)","< 1 eV/c² (very small)","1/2 · только слабое","1/2 · weak only",118,194],
["ν_τ",1,"0","< 1 эВ/c² (очень мала)","< 1 eV/c² (very small)","1/2 · только слабое","1/2 · weak only",216,194],
["γ",2,"0","0","0","1 · электромагнитное","1 · electromagnetic",350,20],
["g",2,"0","0","0","1 · сильное","1 · strong",350,78],
["Z",2,"0","≈ 91,19 ГэВ/c²","≈ 91.19 GeV/c²","1 · слабое","1 · weak",450,20],
["W",2,"±1","≈ 80,38 ГэВ/c²","≈ 80.38 GeV/c²","1 · слабое","1 · weak",450,78],
["H",3,"0","≈ 125,25 ГэВ/c²","≈ 125.25 GeV/c²","0 · связан с массой частиц","0 · linked to particle mass",400,136]];
const PC=["#3f5f8f","#4a7c59","#b6533f","#8a6a2f"];
function drawSm(){const k=+$("sp").value;let g='';
 P.forEach((p,i)=>{const sel=i===k;g+='<rect x="'+p[7]+'" y="'+p[8]+'" width="92" height="50" rx="6" fill="'+(sel?PC[p[1]]:"#fbfaf5")+'" stroke="'+PC[p[1]]+'" stroke-width="'+(sel?3:1.5)+'"/>'+svgText(p[7]+46,p[8]+32,p[0],sel?"#ffffff":PC[p[1]],"middle",22)});
 g+=svgText(66,15,U("I поколение","generation I"),"#66666b","middle",10)+svgText(164,15,U("II поколение","generation II"),"#66666b","middle",10)+svgText(262,15,U("III поколение","generation III"),"#66666b","middle",10);
 g+=svgText(450,15,U("переносчики","carriers"),"#66666b","middle",10);
 $("smSvg").innerHTML=g;const p=P[k];
 $("sC").textContent=T[lang].cls[p[1]];$("sQ").textContent=p[2];$("sM").textContent=U(p[3],p[4]);const sp_=U(p[5],p[6]).split(" · ");$("sS").textContent=sp_[0];$("sI").textContent=sp_[1];
 $("smFb").textContent=k===0||k===3?U("Из u и d построены протоны и нейтроны — вещество вокруг нас.","Protons and neutrons are built from u and d — the matter around us."):k===6?U("Электрон — единственный заряженный лептон первого поколения, стабильный и входящий в атомы.","The electron is the only charged first-generation lepton: stable and part of atoms."):k===16?U("Бозон Хиггса открыт в 2012 году на Большом адронном коллайдере (ЦЕРН).","The Higgs boson was discovered in 2012 at the Large Hadron Collider (CERN)."):p[1]===0?U("Кварки не наблюдаются поодиночке — только внутри частиц (адронов).","Quarks are never seen alone — only inside particles (hadrons)."):p[1]===1?(k>8?U("Нейтрино почти не взаимодействуют с веществом: через вас каждую секунду проходят триллионы.","Neutrinos hardly interact with matter: trillions pass through you every second."):U("Заряженные лептоны второго и третьего поколений тяжелее электрона и быстро распадаются.","The charged leptons of the second and third generations are heavier than the electron and decay quickly.")):U("Частицы-переносчики передают взаимодействия между частицами вещества.","Carrier particles transmit interactions between matter particles.")}
$("sp").addEventListener("change",drawSm);
/* name, Q, B, L, mass MeV */
const PD={n:["n",0,1,0,939.565],p:["p",1,1,0,938.272],e:["e⁻",-1,0,1,0.511],ep:["e⁺",1,0,-1,0.511],nu:["νₑ",0,0,1,0],anu:["ν̄ₑ",0,0,-1,0],mu:["μ⁻",-1,0,1,105.658],numu:["ν_μ",0,0,1,0],g:["γ",0,0,0,0]};
const RX=[[["n"],["p","e","anu"]],[["mu"],["e","anu","numu"]],[["e","ep"],["g","g"]],[["n"],["p","e"]],[["p"],["ep","g"]],[["p"],["n","ep","nu"]],[["e"],["nu","g"]]];
function sm(a,i){return a.reduce((s,x)=>s+PD[x][i],0)}
function drawRx(){const k=+$("rr").value,L=RX[k][0],R=RX[k][1];let g='';
 function row(arr,x0){arr.forEach((a,i)=>{const x=x0+i*62;g+='<circle cx="'+x+'" cy="75" r="24" fill="#fbfaf5" stroke="#3f5f8f" stroke-width="2"/>'+svgText(x,81,PD[a][0],"#18181a","middle",16)})}
 row(L,70);row(R,370);g+='<line x1="230" y1="75" x2="320" y2="75" stroke="#18181a" stroke-width="3"/><path d="M322 75 l-12 -7 l0 14z" fill="#18181a"/>';
 const names=[["Q",1,U("заряд","charge")],["B",2,U("барионное","baryon")],["L",3,U("лептонное","lepton")]],ok=[];
 names.forEach((n,i)=>{const a=sm(L,n[1]),b=sm(R,n[1]),good=a===b;ok.push(good);g+=svgText(70,135+i*30,n[2]+": "+a+" → "+b,good?"#4a7c59":"#b6533f","start",14)+svgText(480,135+i*30,good?"✓":"✗",good?"#4a7c59":"#b6533f","middle",18)});
 const ml=sm(L,4),mr=sm(R,4),good=ml>=mr-1e-9;ok.push(good);g+=svgText(70,225,U("энергия покоя, МэВ: ","rest energy, MeV: ")+fmt(ml,2)+" → "+fmt(mr,2),good?"#4a7c59":"#b6533f","start",14)+svgText(480,225,good?"✓":"✗",good?"#4a7c59":"#b6533f","middle",18);
 $("rxSvg").innerHTML=g;
 $("rQ").textContent=sm(L,1)+" → "+sm(R,1);$("rB").textContent=sm(L,2)+" → "+sm(R,2);$("rL").textContent=sm(L,3)+" → "+sm(R,3);$("rM").textContent=fmt(ml,2)+" → "+fmt(mr,2);
 const all=ok.every(x=>x);$("rxFb").textContent=all?U("Все проверки пройдены — реакция разрешена.","All checks passed — the reaction is allowed."):(!ok[0]?U("Нарушен закон сохранения заряда — реакция запрещена.","Charge conservation is violated — the reaction is forbidden."):!ok[1]?U("Нарушено барионное число — реакция запрещена.","Baryon number is violated — the reaction is forbidden."):!ok[2]?U("Нарушено лептонное число — реакция запрещена.","Lepton number is violated — the reaction is forbidden."):U("Продукты тяжелее исходной частицы: из состояния покоя реакция невозможна — не хватает энергии.","The products are heavier than the initial particle: from rest the reaction is impossible — not enough energy."))}
$("rr").addEventListener("change",drawRx);
function drawAx(){const e=+$("ae").value,E=Math.pow(10,e),m=0.938272,gm=E/m,b=gm>1?Math.sqrt(1-1/(gm*gm)):0,dc=gm>1?2.998e8/(gm*gm*(1+b))*1:0;
 const X=v=>50+(Math.log10(v)+1)/5*500;
 let g='<line x1="50" y1="190" x2="550" y2="190" stroke="#18181a" stroke-width="2"/>';
 [0.1,1,10,100,1000,10000].forEach(v=>{g+='<line x1="'+X(v)+'" y1="186" x2="'+X(v)+'" y2="194" stroke="#18181a"/>'+svgText(X(v),208,fmt(v,v<1?1:0),"#66666b","middle",10)});
 g+=svgText(300,232,U("энергия, ГэВ (логарифмическая шкала)","energy, GeV (logarithmic scale)"),"#18181a","middle",12);
 [[0.938,U("протон","proton"),"#66666b",138],[80.4,"W","#66666b",116],[125.25,U("бозон Хиггса","Higgs boson"),"#b6533f",94],[172.7,U("t-кварк","top quark"),"#66666b",72]].forEach(a=>{g+='<line x1="'+X(a[0])+'" y1="190" x2="'+X(a[0])+'" y2="'+a[3]+'" stroke="'+a[2]+'" stroke-dasharray="3 3"/>'+svgText(X(a[0])+4,a[3]+4,a[1],a[2],"start",11)});
 const x1=Math.min(550,X(E)),x2=Math.min(550,X(2*E));g+='<rect x="50" y="170" width="'+(x1-50)+'" height="10" fill="#3f5f8f"/><rect x="50" y="154" width="'+(x2-50)+'" height="10" fill="#8a6a2f" opacity="0.8"/>'+svgText(48,179,"E","#3f5f8f","end",11)+svgText(48,163,"2E","#8a6a2f","end",11);
 $("axSvg").innerHTML=g;$("aeOut").textContent="10"+sup(Math.round(e*100)/100>=0?Math.floor(e):Math.floor(e))+"…";$("aeOut").textContent=fmt(E,E<10?2:0)+" "+U("ГэВ","GeV");
 $("aE").textContent=E>=1000?fmt(E/1000,2)+" "+U("ТэВ","TeV"):fmt(E,1)+" "+U("ГэВ","GeV");$("aG").textContent=fmt(gm,gm<10?3:0);$("aD").textContent=gm>1.0001?(dc<1e4?fmt(dc,dc<1?3:1)+" "+U("м/с","m/s"):sci(dc,2)+" "+U("м/с","m/s")):"≈ 3·10⁸ "+U("м/с","m/s");
 $("aS").textContent=2*E>=1000?fmt(2*E/1000,2)+" "+U("ТэВ","TeV"):fmt(2*E,1)+" "+U("ГэВ","GeV");
 $("axFb").textContent=2*E>=125.25?U("Энергии встречных пучков хватает, чтобы создать бозон Хиггса.","The energy of the colliding beams is enough to make a Higgs boson."):U("Энергии встречных пучков не хватает на бозон Хиггса (125 ГэВ).","The energy of the colliding beams is not enough for a Higgs boson (125 GeV).")}
$("ae").addEventListener("input",drawAx);
const LAB={ru:{smSvg:T.ru.smL,rxSvg:T.ru.rxL,axSvg:T.ru.axL},en:{smSvg:T.en.smL,rxSvg:T.en.rxL,axSvg:T.en.axL}};
function drawAll(){fillSel("sp",T[lang].parts,0);fillSel("rr",T[lang].rx,0);drawSm();drawRx();drawAx()}
'''

c = dict(n='54', slug='54-elementary-particles.html', block='X', level_ru='УГЛУБЛЁННО', level_en='ADVANCED',
 title=('Элементарные частицы', 'Elementary particles'),
 desc='Глава 54 Атласа физики: Стандартная модель, кварки и лептоны, законы сохранения в реакциях, ускорители и бозон Хиггса.',
 lead=('Откуда у распада нейтрона берётся электрон. Кварки, лептоны, законы сохранения и ускорители.',
       'Where the electron in neutron decay comes from. Quarks, leptons, conservation laws and accelerators.'),
 toc=[('riddle', 'Загадка', 'Puzzle'), ('standard', 'Стандартная модель', 'Standard Model'), ('conserve', 'Законы сохранения', 'Conservation laws'), ('accelerator', 'Ускорители', 'Accelerators'), ('tasks', 'Задачи', 'Worked problems'), ('quiz', 'Тест', 'Quiz')],
 riddle=('<p>Вне ядра нейтрон живёт около 15 минут и превращается в протон, электрон и ещё одну частицу. Но электронов внутри нейтрона нет: он состоит из других частиц.</p><p>Откуда же берётся электрон?</p>',
         '<p>Outside a nucleus a neutron lives about 15 minutes and turns into a proton, an electron and one more particle. Yet there are no electrons inside a neutron: it is made of other particles.</p><p>Where does the electron come from?</p>'),
 hint=stdhint('Законы сохранения в реакциях', 'Conservation laws in reactions'),
 sections=[s1, s2, s3], tasks=tasks, quiz=quiz,
 answer_h=('Разгадка: частицы рождаются, а не прячутся внутри', 'The answer: particles are created, not hidden inside'),
 answer=('<p>Электрон не «сидел» в нейтроне — он рождается в момент распада из энергии. В нейтроне udd один d-кварк через слабое взаимодействие испускает виртуальный W⁻-бозон и становится u-кварком; нейтрон превращается в протон uud. W⁻ тут же превращается в электрон и антинейтрино. Заряд, барионное число и лептонное число сохраняются (модель 2, задача 2), а масса нейтрона больше суммы масс продуктов, так что энергии хватает.</p>',
         '<p>The electron was not “sitting” in the neutron — it is created at the moment of decay from energy. In a neutron udd one d quark emits a virtual W⁻ boson through the weak interaction and becomes a u quark; the neutron turns into a proton uud. The W⁻ at once turns into an electron and an antineutrino. Charge, baryon number and lepton number are conserved (model 2, problem 2) and the neutron mass exceeds the sum of the masses of the products so there is enough energy.</p>'),
 sources=[
  ('Частицы и их свойства (массы, заряды, времена жизни) —', 'Particles and their properties (masses, charges, lifetimes) —', LINK('https://pdg.lbl.gov/', 'Particle Data Group (PDG)')),
  ('Стандартная модель, бозон Хиггса, Большой адронный коллайдер —', 'The Standard Model, the Higgs boson, the Large Hadron Collider —', LINK('https://home.cern/science/physics/standard-model', 'CERN: The Standard Model') + ', ' + LINK('https://home.cern/science/accelerators/large-hadron-collider', 'CERN: Large Hadron Collider')),
  ('Время жизни свободного нейтрона, предел для распада протона —', 'Free neutron lifetime, limit on proton decay —', LINK('https://en.wikipedia.org/wiki/Neutron', 'Wikipedia: Neutron') + ', ' + LINK('https://en.wikipedia.org/wiki/Proton_decay', 'Wikipedia: Proton decay'))],
 note=stdnote('Массы и заряды — округлённые справочные значения (PDG). Массы кварков зависят от определения и приведены ориентировочно. Нейтрино в моделях считаются безмассовыми; на самом деле масса у них есть, но очень мала.', 'Masses and charges are rounded reference values (PDG). Quark masses depend on the definition and are approximate. Neutrinos are taken as massless in the models; in reality they have a mass but it is very small.'),
 prev=('53-electrostatics-in-detail.html', 'Глава 53 · Электростатика в деталях', 'Chapter 53 · Electrostatics in detail'),
 next=('', 'Блок X пройден — главы 53–54', 'Block X complete — chapters 53–54'),
 js=js)
build(c)
