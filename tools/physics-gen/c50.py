# -*- coding: utf-8 -*-
from h5 import *
from JSLIB import JSL

lab1 = model(1, 'ПЕРВОЕ НАЧАЛО: Q = ΔU + A', 'THE FIRST LAW: Q = ΔU + A', 'flSvg', '0 0 600 250',
  slider('fq', 'Тепло, полученное газом Q', 'Heat received by the gas Q', -500, 1000, 10, 600) + slider('fa', 'Работа газа A (минус — над газом работают)', 'Work done by the gas A (negative — work is done on the gas)', -500, 500, 10, 250),
  stats([('fU', 'Изменение внутренней энергии ΔU = Q − A', 'Change of internal energy ΔU = Q − A'), ('fT', 'Для 1 моль одноатомного газа: ΔT = ΔU / (1,5·R)', 'For 1 mol of a monatomic gas: ΔT = ΔU / (1.5·R)')]),
  'flFb', 'Схема условная: Q — тепло, полученное газом; A — работа газа; R = 8,314 Дж/(моль·К).',
  'A schematic drawing: Q is the heat received by the gas; A is the work done by the gas; R = 8.314 J/(mol·K).')
s1 = section('first', 'Первое начало термодинамики', 'The first law of thermodynamics',
 bd('<p>Энергия не берётся из ниоткуда и не исчезает. Тепло <em>Q</em>, полученное газом, идёт на увеличение его внутренней энергии <em>ΔU</em> и на работу <em>A</em>, которую газ совершает над внешними телами. Если газ сжимают, работа газа отрицательна: внешняя сила добавляет ему энергию. Если газ отдаёт тепло, Q отрицательно.</p>',
    '<p>Energy is not created and does not vanish. The heat <em>Q</em> received by a gas goes to raise its internal energy <em>ΔU</em> and to the work <em>A</em> that the gas does on outside bodies. If the gas is compressed, the work of the gas is negative: an outside force adds energy to it. If the gas gives off heat, Q is negative.</p>')
 + formula('Q = ΔU + A,   ΔU = (3/2)·n·R·ΔT (одноатомный газ)', 'изотермически (T = const): ΔU = 0, значит Q = A; адиабатно (Q = 0): A = −ΔU', 'isothermally (T = const): ΔU = 0 so Q = A; adiabatically (Q = 0): A = −ΔU'),
 lab1)

lab2 = model(2, 'ТЕПЛОВАЯ МАШИНА И ПРЕДЕЛ КАРНО', 'A HEAT ENGINE AND THE CARNOT LIMIT', 'caSvg', '0 0 600 250',
  slider('ch', 'Температура нагревателя', 'Temperature of the heater', 350, 1200, 10, 600) + slider('cc', 'Температура холодильника', 'Temperature of the cooler', 250, 340, 5, 300),
  stats([('cE', 'Предельный КПД η = 1 − T₂/T₁', 'The limiting efficiency η = 1 − T₂/T₁'), ('cW', 'Работа из каждых 100 Дж тепла', 'Work from every 100 J of heat'), ('cL', 'Сбрасывается холодильнику', 'Rejected to the cooler')]),
  'caFb', 'Схема условная: идеальная машина Карно; температуры в кельвинах (T = t + 273); толщина стрелок пропорциональна энергии.',
  'A schematic drawing: an ideal Carnot engine; temperatures in kelvins (T = t + 273); the thickness of the arrows is proportional to the energy.')
s2 = section('carnot', 'Почему КПД не может быть 100%', 'Why the efficiency cannot be 100%',
 bd('<p>Тепловая машина берёт тепло <em>Q₁</em> у нагревателя, часть превращает в работу <em>A</em>, а остаток <em>Q₂</em> обязана отдать холодильнику. Французский инженер Сади Карно показал в 1824 году, что лучшая возможная машина работает при двух температурах и имеет КПД, зависящий только от них. Ни улучшением материалов, ни смазкой этот предел не перешагнуть.</p>',
    '<p>A heat engine takes heat <em>Q₁</em> from a heater, turns a part into work <em>A</em>, and must give the rest <em>Q₂</em> to a cooler. In 1824 the French engineer Sadi Carnot showed that the best possible engine works between two temperatures and its efficiency depends on them alone. No better materials or lubrication will cross this limit.</p>')
 + formula('η = A / Q₁ = 1 − Q₂ / Q₁ ≤ 1 − T₂ / T₁', 'T — в кельвинах; чем больше разность температур, тем выше предел', 'T is in kelvins; the larger the temperature difference, the higher the limit'),
 lab2)

lab3 = model(3, 'ЭНТРОПИЯ: ТЕПЛО ИДЁТ ОТ ГОРЯЧЕГО К ХОЛОДНОМУ', 'ENTROPY: HEAT FLOWS FROM HOT TO COLD', 'enSvg', '0 0 600 250',
  select('ed', 'Направление теплопередачи', 'Direction of heat transfer') + slider('eh', 'Температура горячего тела', 'Temperature of the hot body', 310, 600, 10, 400) + slider('ec', 'Температура холодного тела', 'Temperature of the cold body', 250, 300, 5, 300) + slider('eq', 'Передано тепла', 'Heat transferred', 100, 2000, 100, 1200),
  stats([('eH', 'Горячее тело ΔS = −Q / T₁', 'Hot body ΔS = −Q / T₁'), ('eC', 'Холодное тело ΔS = +Q / T₂', 'Cold body ΔS = +Q / T₂'), ('eS', 'Сумма ΔS', 'Total ΔS')]),
  'enFb', 'Схема условная: тела большие, их температуры при передаче почти не меняются; ΔS = Q/T в Дж/К.',
  'A schematic drawing: the bodies are large so their temperatures hardly change during the transfer; ΔS = Q/T in J/K.')
s3 = section('entropy', 'Второе начало и энтропия', 'The second law and entropy',
 bd('<p>Тепло само переходит только от горячего тела к холодному — обратно оно «само» не идёт. Для этого вводят величину <strong>энтропию</strong> <em>S</em>: при получении тепла Q при температуре T энтропия тела растёт на <em>Q/T</em>. В замкнутой системе суммарная энтропия не убывает. Горячее тело теряет энтропию Q/T₁, холодное получает Q/T₂ — а так как T₂ < T₁, прибыль больше убыли.</p>',
    '<p>Heat passes of its own accord only from a hot body to a cold one — it does not go back “by itself”. To describe this one introduces the <strong>entropy</strong> <em>S</em>: when a body receives heat Q at temperature T its entropy grows by <em>Q/T</em>. In a closed system the total entropy never decreases. The hot body loses entropy Q/T₁, the cold one gains Q/T₂ — and since T₂ < T₁ the gain exceeds the loss.</p>')
 + formula('ΔS = Q / T,   ΔS (замкнутая система) ≥ 0', 'в обратном направлении сумма вышла бы отрицательной — так не бывает', 'in the opposite direction the total would be negative — this never happens'),
 lab3)

tasks = [
 task(1, 'Первое начало', 'The first law', 'Газ получил 600 Дж тепла и совершил работу 250 Дж. Как изменилась его внутренняя энергия?', 'A gas received 600 J of heat and did 250 J of work. How did its internal energy change?',
  'Q = 600 Дж, A = 250 Дж', 'Q = 600 J, A = 250 J', 'ΔU = Q − A = 600 − 250 = 350 Дж.', 'ΔU = Q − A = 600 − 250 = 350 J.', 'выросла на 350 Дж.', 'it rose by 350 J.', True),
 task(2, 'Сжатие с охлаждением', 'Compression with cooling', 'Над газом совершили работу 400 Дж, а он отдал окружающему воздуху 150 Дж тепла. Что с внутренней энергией?', 'Work of 400 J was done on a gas and it gave 150 J of heat to the surrounding air. What happens to its internal energy?',
  'Q = −150 Дж, A = −400 Дж', 'Q = −150 J, A = −400 J', 'ΔU = Q − A = −150 − (−400) = +250 Дж.', 'ΔU = Q − A = −150 − (−400) = +250 J.', 'выросла на 250 Дж — газ нагрелся.', 'it rose by 250 J — the gas warmed up.'),
 task(3, 'Предел Карно', 'The Carnot limit', 'Нагреватель 500 К, холодильник 300 К. Каков наибольший возможный КПД?', 'The heater is at 500 K and the cooler at 300 K. What is the greatest possible efficiency?',
  'T₁ = 500 К, T₂ = 300 К', 'T₁ = 500 K, T₂ = 300 K', 'η = 1 − T₂/T₁ = 1 − 300/500 = 1 − 0,6 = 0,4.', 'η = 1 − T₂/T₁ = 1 − 300/500 = 1 − 0.6 = 0.4.', '40%.', '40%.'),
 task(4, 'КПД двигателя', 'Engine efficiency', 'За цикл двигатель получает от нагревателя 5000 Дж и совершает работу 1500 Дж. Найдите КПД и тепло, отданное холодильнику.', 'In one cycle an engine receives 5,000 J from the heater and does 1,500 J of work. Find the efficiency and the heat given to the cooler.',
  'Q₁ = 5000 Дж, A = 1500 Дж', 'Q₁ = 5,000 J, A = 1,500 J', 'η = A / Q₁ = 1500 / 5000 = 0,3.<br>Q₂ = Q₁ − A = 5000 − 1500 = 3500 Дж.', 'η = A / Q₁ = 1,500 / 5,000 = 0.3.<br>Q₂ = Q₁ − A = 5,000 − 1,500 = 3,500 J.', '30%; холодильнику уходит 3500 Дж.', '30%; 3,500 J goes to the cooler.'),
 task(5, 'Какой нужен нагреватель', 'What heater is needed', 'Холодильник 300 К. Какая температура нагревателя нужна, чтобы предельный КПД был 50%?', 'The cooler is at 300 K. What temperature of the heater is needed for the limiting efficiency to be 50%?',
  'T₂ = 300 К, η = 0,5', 'T₂ = 300 K, η = 0.5', '1 − T₂/T₁ = 0,5, значит T₂/T₁ = 0,5 и T₁ = 300 / 0,5 = 600 К.', '1 − T₂/T₁ = 0.5 so T₂/T₁ = 0.5 and T₁ = 300 / 0.5 = 600 K.', '600 К (327 °C).', '600 K (327 °C).'),
 task(6, 'Изменение энтропии', 'Change of entropy', 'От тела при 400 К к телу при 300 К перешло 1200 Дж тепла. Найдите изменение энтропии каждого тела и суммарное.', 'A heat of 1,200 J passed from a body at 400 K to a body at 300 K. Find the change of entropy of each body and the total.',
  'Q = 1200 Дж, T₁ = 400 К, T₂ = 300 К', 'Q = 1,200 J, T₁ = 400 K, T₂ = 300 K', 'Горячее: −1200/400 = −3 Дж/К.<br>Холодное: +1200/300 = +4 Дж/К.<br>Сумма: +1 Дж/К.', 'Hot: −1,200/400 = −3 J/K.<br>Cold: +1,200/300 = +4 J/K.<br>Total: +1 J/K.', 'суммарная энтропия выросла на 1 Дж/К — процесс возможен.', 'the total entropy rose by 1 J/K — the process is possible.'),
]

quiz = [
 qz('Что выражает первое начало термодинамики?', 'Закон сохранения энергии для тепловых процессов', 'Что тепло не бывает отрицательным', 'Что КПД всегда равен 1', 'Q = ΔU + A.',
    'What does the first law of thermodynamics express?', 'Conservation of energy for thermal processes', 'That heat is never negative', 'That efficiency always equals 1', 'Q = ΔU + A.'),
 qz('Чему равна ΔU газа при изотермическом процессе (идеальный газ)?', 'Нулю', 'Q', 'A', 'Температура не меняется, а ΔU идеального газа зависит только от T.',
    'What is ΔU of an ideal gas in an isothermal process?', 'Zero', 'Q', 'A', 'The temperature does not change and ΔU of an ideal gas depends on T only.'),
 qz('Газ расширяется адиабатно (Q = 0). Что с его температурой?', 'Падает', 'Растёт', 'Не меняется', 'A = −ΔU: газ совершает работу за счёт внутренней энергии.',
    'A gas expands adiabatically (Q = 0). What happens to its temperature?', 'It falls', 'It rises', 'It does not change', 'A = −ΔU: the gas does work at the expense of its internal energy.'),
 qz('От чего зависит предельный КПД тепловой машины?', 'Только от температур нагревателя и холодильника', 'От рабочего вещества', 'От размера машины', 'η = 1 − T₂/T₁.',
    'What does the limiting efficiency of a heat engine depend on?', 'Only on the temperatures of the heater and cooler', 'The working substance', 'The size of the engine', 'η = 1 − T₂/T₁.'),
 qz('Может ли КПД тепловой машины быть равным 100%?', 'Нет: часть тепла обязательно уходит холодильнику', 'Да, при хорошей смазке', 'Да, при высоком давлении', 'Это следует из второго начала.',
    'Can the efficiency of a heat engine be 100%?', 'No: part of the heat must go to the cooler', 'Yes, with good lubrication', 'Yes, at high pressure', 'This follows from the second law.'),
 qz('Как идёт тепло само по себе?', 'От горячего тела к холодному', 'От холодного к горячему', 'В любую сторону', 'Обратный процесс уменьшил бы суммарную энтропию.',
    'How does heat flow by itself?', 'From a hot body to a cold one', 'From a cold body to a hot one', 'In either direction', 'The reverse process would decrease the total entropy.'),
 qz('Что происходит с суммарной энтропией замкнутой системы?', 'Не убывает', 'Всегда убывает', 'Всегда равна нулю', 'ΔS ≥ 0.',
    'What happens to the total entropy of a closed system?', 'It does not decrease', 'It always decreases', 'It is always zero', 'ΔS ≥ 0.'),
 qz('Почему нельзя ехать на «остывании» озера Иссык-Куль?', 'Нужен ещё и более холодный приёмник тепла', 'Вода слишком солёная', 'В озере мало энергии', 'Без перепада температур машина работать не может: η = 0 при T₂ = T₁.',
    'Why can a car not run on the “cooling” of Lake Issyk-Kul?', 'A colder sink for the heat is needed as well', 'The water is too salty', 'The lake has little energy', 'Without a temperature difference an engine cannot work: η = 0 at T₂ = T₁.'),
]

js = JSL + r'''
const T={ru:{
 flLabel:"Тепло, работа и внутренняя энергия",caLabel:"Тепловая машина между двумя температурами",enLabel:"Энтропия при передаче тепла",
 dirs:["От горячего к холодному","От холодного к горячему"],
 flFb:"",caFb:"",enFb:""},
 en:{
 flLabel:"Heat, work and internal energy",caLabel:"A heat engine between two temperatures",enLabel:"Entropy during heat transfer",
 dirs:["From hot to cold","From cold to hot"],
 flFb:"",caFb:"",enFb:""}};
function bar(y,v,col,txt){const w=v*0.2;return '<rect x="'+(w>=0?300:300+w)+'" y="'+(y-14)+'" width="'+Math.abs(w)+'" height="28" fill="'+col+'"/>'+svgText(w>=0?300+w+8:300+w-8,y+5,txt,"#18181a",w>=0?"start":"end",12)}
function drawFl(){const t=tt(),q=+$("fq").value,a=+$("fa").value,u=q-a;
 let g='<line x1="300" y1="25" x2="300" y2="225" stroke="#18181a" stroke-width="1.5"/>'+bar(60,q,"#b6533f","Q = "+q+" "+U("Дж","J"))+bar(120,a,"#3f5f8f","A = "+a+" "+U("Дж","J"))+bar(180,u,"#2f6f5d","ΔU = "+u+" "+U("Дж","J"));
 $("flSvg").innerHTML=g;$("fqOut").textContent=q+" "+U("Дж","J");$("faOut").textContent=a+" "+U("Дж","J");
 $("fU").textContent=(u>0?"+":"")+u+" "+U("Дж","J");$("fT").textContent=(u>0?"+":"")+fmt(u/12.471,1)+" "+U("К","K");
 $("flFb").textContent=u>0?U("Внутренняя энергия растёт — газ нагревается.","The internal energy rises — the gas warms up."):u<0?U("Внутренняя энергия падает — газ остывает.","The internal energy falls — the gas cools."):U("Температура не меняется (изотермический случай).","The temperature does not change (the isothermal case).")}
["fq","fa"].forEach(id=>$(id).addEventListener("input",drawFl));
function drawCa(){const t=tt(),th=+$("ch").value,tc=Math.min(+$("cc").value,th-10),e=1-tc/th,w=100*e,l=100-w;
 let g='<rect x="200" y="12" width="200" height="34" fill="#f3d9d0" stroke="#b6533f"/>'+svgText(300,34,U("Нагреватель ","Heater ")+th+" "+U("К","K"),"#18181a","middle",12)
  +'<rect x="200" y="204" width="200" height="34" fill="#d6e4f2" stroke="#3f5f8f"/>'+svgText(300,226,U("Холодильник ","Cooler ")+tc+" "+U("К","K"),"#18181a","middle",12)
  +'<rect x="235" y="95" width="130" height="60" rx="8" fill="#fff" stroke="#18181a" stroke-width="2"/>'+svgText(300,130,U("Машина","Engine"),"#18181a","middle",13)
  +arrow(300,46,300,95,"#b6533f",Math.max(2,12))+arrow(300,155,300,204,"#3f5f8f",Math.max(1,12*l/100))+arrow(365,125,500,125,"#2f6f5d",Math.max(1,12*w/100))
  +svgText(312,75,"100","#b6533f","start",11)+svgText(312,185,fmt(l,0),"#3f5f8f","start",11)+svgText(430,115,fmt(w,0),"#2f6f5d","middle",11);
 $("caSvg").innerHTML=g;$("chOut").textContent=th+" "+U("К","K")+" ("+(th-273)+" °C)";$("ccOut").textContent=tc+" "+U("К","K")+" ("+(tc-273)+" °C)";
 $("cE").textContent=fmt(e*100,1)+"%";$("cW").textContent=fmt(w,1)+" "+U("Дж","J");$("cL").textContent=fmt(l,1)+" "+U("Дж","J");
 $("caFb").textContent=U("Даже идеальная машина отдаёт холодильнику долю T₂/T₁ всего тепла.","Even an ideal engine gives the cooler the fraction T₂/T₁ of all the heat.")}
["ch","cc"].forEach(id=>$(id).addEventListener("input",drawCa));
function drawEn(){const t=tt(),d=+$("ed").value,th=+$("eh").value,tc=+$("ec").value,Q=+$("eq").value;
 const sh=d===0?-Q/th:Q/th,sc=d===0?Q/tc:-Q/tc,s=sh+sc;
 let g='<rect x="60" y="70" width="140" height="110" fill="#f3d9d0" stroke="#b6533f"/>'+svgText(130,125,th+" "+U("К","K"),"#18181a","middle",16)+'<rect x="400" y="70" width="140" height="110" fill="#d6e4f2" stroke="#3f5f8f"/>'+svgText(470,125,tc+" "+U("К","K"),"#18181a","middle",16)
  +(d===0?arrow(205,125,395,125,"#2f6f5d",8):arrow(395,125,205,125,"#8a2f2f",8))+svgText(300,110,Q+" "+U("Дж","J"),"#18181a","middle",12);
 $("enSvg").innerHTML=g;$("edOut")&&0;$("ehOut").textContent=th+" "+U("К","K");$("ecOut").textContent=tc+" "+U("К","K");$("eqOut").textContent=Q+" "+U("Дж","J");
 $("eH").textContent=(sh>0?"+":"")+fmt(sh,2)+" "+U("Дж/К","J/K");$("eC").textContent=(sc>0?"+":"")+fmt(sc,2)+" "+U("Дж/К","J/K");$("eS").textContent=(s>0?"+":"")+fmt(s,2)+" "+U("Дж/К","J/K");
 $("enFb").textContent=s>0?U("Сумма положительна — процесс идёт сам.","The total is positive — the process goes on by itself."):U("Сумма отрицательна — само по себе так не бывает (холодильник работает за счёт внешней энергии).","The total is negative — this never happens by itself (a refrigerator needs outside energy).")}
["eh","ec","eq"].forEach(id=>$(id).addEventListener("input",drawEn));$("ed").addEventListener("change",drawEn);
const LAB={ru:{flSvg:T.ru.flLabel,caSvg:T.ru.caLabel,enSvg:T.ru.enLabel},en:{flSvg:T.en.flLabel,caSvg:T.en.caLabel,enSvg:T.en.enLabel}};
function drawAll(){fillSel("ed",T[lang].dirs,0);drawFl();drawCa();drawEn()}
'''

c = dict(n='50', slug='50-thermodynamics.html', block='IX', level_ru='УГЛУБЛЁННО', level_en='ADVANCED',
 title=('Термодинамика: два начала', 'Thermodynamics: the two laws'),
 desc='Глава 50 Атласа физики: первое начало термодинамики, предел КПД тепловой машины по Карно, второе начало и энтропия.',
 lead=('Почему нельзя ехать на остывании озера. Первое начало, предел Карно и энтропия.',
       'Why a car cannot run on the cooling of a lake. The first law, the Carnot limit and entropy.'),
 toc=[('riddle', 'Загадка', 'Puzzle'), ('first', 'Первое начало', 'First law'), ('carnot', 'Предел Карно', 'Carnot limit'), ('entropy', 'Энтропия', 'Entropy'), ('tasks', 'Задачи', 'Worked problems'), ('quiz', 'Тест', 'Quiz')],
 riddle=('<p>Иссык-Куль зимой не замерзает: в нём огромный запас тепловой энергии. Каждый килограмм воды, остывая на один градус, отдаёт около 4200 Дж. Казалось бы, можно «выжимать» эту энергию в двигатель корабля и плыть без топлива.</p><p>Почему такого двигателя не существует?</p>',
         '<p>Issyk-Kul does not freeze in winter: it holds an enormous store of heat. Each kilogram of water cooling by one degree gives off about 4,200 J. It seems one could “squeeze” this energy into a ship’s engine and sail without fuel.</p><p>Why does no such engine exist?</p>'),
 hint=stdhint('Тепловая машина и предел Карно', 'A heat engine and the Carnot limit'),
 sections=[s1, s2, s3], tasks=tasks, quiz=quiz,
 answer_h=('Разгадка: нужен перепад температур', 'The answer: a temperature difference is needed'),
 answer=('<p>Первое начало не запрещает такой двигатель — энергия сохранялась бы. Запрещает его <strong>второе начало</strong>: машина обязана отдавать часть тепла более холодному телу. Если всё вокруг имеет одну и ту же температуру, T₂ = T₁ и предельный КПД <em>1 − T₂/T₁ = 0</em> (модель 2, поставьте температуры рядом).</p><p>Тепловые электростанции и двигатели используют перепад: горячий пар (сотни градусов) и холодный воздух или речная вода. Поэтому у реальных станций КПД порядка 30–40%, а остальное уходит в атмосферу или воду.</p>',
         '<p>The first law does not forbid such an engine — the energy would be conserved. What forbids it is the <strong>second law</strong>: an engine must give part of the heat to a colder body. If everything around has the same temperature, T₂ = T₁ and the limiting efficiency <em>1 − T₂/T₁ = 0</em> (model 2: set the temperatures close together).</p><p>Power stations and engines use a difference: hot steam (hundreds of degrees) and cold air or river water. So real stations have efficiencies of about 30–40% and the rest goes to the air or the water.</p>'),
 sources=[
  ('Термодинамика, циклы, энтропия —', 'Thermodynamics, cycles, entropy —', LINK('https://openstax.org/books/university-physics-volume-2/pages/3-introduction', 'OpenStax University Physics, Vol. 2, гл. 3–4') + ', ' + LINK('https://en.wikipedia.org/wiki/Carnot%27s_theorem_(thermodynamics)', 'Wikipedia: Carnot’s theorem'))],
 note=stdnote('Числа в задачах придуманы для атласа. Удельная теплоёмкость воды принята 4200 Дж/(кг·К); КПД электростанций 30–40% — порядок величины.', 'The numbers in the problems were made up for the atlas. The specific heat of water is taken as 4,200 J/(kg·K); power-station efficiencies of 30–40% are an order of magnitude.'),
 prev=('49-relativity.html', 'Глава 49 · Относительность', 'Chapter 49 · Relativity'),
 next=('51-wave-optics.html', 'Глава 51 · Волновая оптика', 'Chapter 51 · Wave optics'),
 js=js)
build(c)
