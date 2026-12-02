# -*- coding: utf-8 -*-
from gen2 import *

GRID = r'''const X=x=>300+20*x,Y=y=>128-20*y;let g="";for(let i=-14;i<=14;i++)g+=L(X(i),Y(-6),X(i),Y(6),i==0?COL.ink:COL.line,i==0?1.8:0.6);for(let j=-6;j<=6;j++)g+=L(X(-14),Y(j),X(14),Y(j),j==0?COL.ink:COL.line,j==0?1.8:0.6);
 for(let i=-12;i<=12;i+=4)if(i)g+=TX(X(i),Y(0)+13,i,COL.mut,10,"middle",400);for(let j=-4;j<=4;j+=2)if(j)g+=TX(X(0)-5,Y(j)+4,j,COL.mut,10,"end",400);g+=TX(X(14)-4,Y(0)-6,"x",COL.ink,12,"end",700)+TX(X(0)+6,Y(6)+10,"y",COL.ink,12,"start",700);'''

m1 = M(('Расстояние и середина отрезка', 'Distance and midpoint'),
 [('r', 'ax', 'A: x', 'A: x', -12, 12, 1, -8), ('r', 'ay', 'A: y', 'A: y', -5, 5, 1, -3), ('r', 'bx', 'B: x', 'B: x', -12, 12, 1, 4), ('r', 'by', 'B: y', 'B: y', -5, 5, 1, 2)],
 [('Длина AB', 'Length AB'), ('Середина M', 'Midpoint M'), ('Наклон', 'Slope')],
 'Две координаты задают точку на плоскости. Длину отрезка находят по теореме Пифагора: катеты — разности координат. Середина — среднее арифметическое координат концов.', 'Two coordinates fix a point in the plane. The length of a segment follows from the Pythagorean theorem: the legs are the coordinate differences. The midpoint is the average of the endpoints’ coordinates.', ('Отрезок AB на координатной плоскости', 'The segment AB in the coordinate plane'),
 GRID + r'''const dx=v.bx-v.ax,dy=v.by-v.ay,len=Math.hypot(dx,dy),mx=(v.ax+v.bx)/2,my=(v.ay+v.by)/2;
 g+=L(X(v.ax),Y(v.ay),X(v.bx),Y(v.ay),COL.mut,1.6)+L(X(v.bx),Y(v.ay),X(v.bx),Y(v.by),COL.mut,1.6)+L(X(v.ax),Y(v.ay),X(v.bx),Y(v.by),COL.a,3)+C(X(v.ax),Y(v.ay),5,COL.b,COL.ink,1.2)+C(X(v.bx),Y(v.by),5,COL.b,COL.ink,1.2)+C(X(mx),Y(my),5,COL.d,COL.ink,1.5);
 g+=TX(X(v.ax),Y(v.ay)-9,"A",COL.ink,13,"middle",700)+TX(X(v.bx),Y(v.by)-9,"B",COL.ink,13,"middle",700)+TX(X(mx)+8,Y(my)-8,"M",COL.ink,13,"start",700);
 return {svg:g,st:[fnum(len,2),"("+fnum(mx,1)+"; "+fnum(my,1)+")",dx==0?U("вертикаль","vertical"):fnum(dy/dx,2)],fb:U("AB² = "+dx+"² + "+dy+"² = "+(dx*dx+dy*dy)+", значит AB = "+fnum(len,2)+".","AB² = "+dx+"² + "+dy+"² = "+(dx*dx+dy*dy)+", so AB = "+fnum(len,2)+".")}''', '0 0 600 256')

m2 = M(('Прямая y = kx + b', 'The line y = kx + b'),
 [('r', 'k', 'Наклон k', 'Slope k', -3, 3, 0.5, 1), ('r', 'b', 'Сдвиг b', 'Intercept b', -4, 4, 1, 1)],
 [('Уравнение', 'Equation'), ('Пересечение с Ox', 'Crosses Ox at'), ('Угол с осью Ox', 'Angle with Ox')],
 'Коэффициент k показывает, на сколько растёт y при росте x на 1, а b — где прямая пересекает ось y. При k > 0 прямая поднимается, при k < 0 опускается, при k = 0 горизонтальна.', 'The coefficient k tells how much y grows when x grows by 1, and b is where the line crosses the y-axis. For k > 0 the line rises, for k < 0 it falls, for k = 0 it is horizontal.', ('График линейной функции', 'The graph of a linear function'),
 GRID + r'''let x1=-14,x2=14;if(v.k!=0){const a1=(-6-v.b)/v.k,a2=(6-v.b)/v.k;x1=Math.max(x1,Math.min(a1,a2));x2=Math.min(x2,Math.max(a1,a2))}
 g+=L(X(x1),Y(v.k*x1+v.b),X(x2),Y(v.k*x2+v.b),COL.a,3)+C(X(0),Y(v.b),5,COL.d,COL.ink,1.5);if(v.k!=0&&Math.abs(v.b/v.k)<=14)g+=C(X(-v.b/v.k),Y(0),5,COL.b,COL.ink,1.5);
 g+=L(X(0),Y(v.b),X(1),Y(v.b),COL.mut,1.4)+L(X(1),Y(v.b),X(1),Y(v.b+v.k),COL.mut,1.4);
 const eq="y = "+(v.k==0?"":(v.k==1?"x":v.k==-1?"−x":fnum(v.k,1)+"x"))+(v.b==0?(v.k==0?"0":""):(v.k==0?"":(v.b>0?" + ":" − "))+(v.k==0?fnum(v.b,0):fnum(Math.abs(v.b),0)));
 return {svg:g,st:[eq,v.k==0?U("не пересекает","never"):"x = "+fnum(-v.b/v.k,2),fnum(Math.atan(v.k)*180/Math.PI,1)+"°"],fb:U("На каждый шаг вправо прямая "+(v.k>0?"поднимается":v.k<0?"опускается":"не меняет высоты")+" на "+fnum(Math.abs(v.k),1)+".","For each step right the line "+(v.k>0?"rises":v.k<0?"falls":"stays level")+" by "+fnum(Math.abs(v.k),1)+".")}''', '0 0 600 256')

m3 = M(('Окружность на плоскости', 'A circle in the plane'),
 [('r', 'a', 'Центр: a', 'Centre: a', -6, 6, 1, -2), ('r', 'b', 'Центр: b', 'Centre: b', -3, 3, 1, 1), ('r', 'R', 'Радиус R', 'Radius R', 1, 5, 1, 3), ('r', 'px', 'Точка P: x', 'Point P: x', -10, 10, 1, 2), ('r', 'py', 'Точка P: y', 'Point P: y', -5, 5, 1, 3)],
 [('Уравнение', 'Equation'), ('Расстояние OP', 'Distance OP'), ('Точка P', 'The point P')],
 'Окружность — все точки на расстоянии R от центра. Расстояние выражается через координаты, поэтому уравнение (x − a)² + (y − b)² = R². Подставив в него координаты точки, узнаём, лежит ли она на окружности.', 'A circle is all points at distance R from the centre. The distance is expressed through coordinates, hence the equation (x − a)² + (y − b)² = R². Substituting a point’s coordinates tells whether it lies on the circle.', ('Окружность и точка', 'A circle and a point'),
 GRID + r'''const d=Math.hypot(v.px-v.a,v.py-v.b),pos=Math.abs(d-v.R)<1e-9?U("на окружности","on the circle"):d<v.R?U("внутри","inside"):U("вне","outside");
 g+=C(X(v.a),Y(v.b),v.R*20,"rgba(47,111,93,0.10)",COL.c,2.5)+L(X(v.a),Y(v.b),X(v.px),Y(v.py),COL.mut,1.4)+C(X(v.a),Y(v.b),4,COL.ink)+C(X(v.px),Y(v.py),5.5,d==v.R?COL.d:COL.a,COL.ink,1.4)+TX(X(v.px)+8,Y(v.py)-8,"P",COL.ink,13,"start",700)+TX(X(v.a)-8,Y(v.b)+16,"O",COL.ink,13,"end",700);
 const sg=(t,n)=>n==0?"x²":"(x "+(t>0?"− ":"+ ")+Math.abs(t)+")²",sy=(t)=>t==0?"y²":"(y "+(t>0?"− ":"+ ")+Math.abs(t)+")²";
 return {svg:g,st:[(v.a==0?"x²":"(x "+(v.a>0?"− ":"+ ")+Math.abs(v.a)+")²")+" + "+sy(v.b)+" = "+v.R*v.R,fnum(d,2),pos],fb:U("(P): ("+(v.px-v.a)+")² + ("+(v.py-v.b)+")² = "+((v.px-v.a)**2+(v.py-v.b)**2)+" и R² = "+v.R*v.R+".","For P: ("+(v.px-v.a)+")² + ("+(v.py-v.b)+")² = "+((v.px-v.a)**2+(v.py-v.b)**2)+" and R² = "+v.R*v.R+".")}''', '0 0 600 256')

chapter('17', '17-coordinate-method.html', 'IV', ('Метод координат', 'The coordinate method'),
 ('Точки — парами чисел, фигуры — уравнениями: как алгебра помогает решать задачи геометрии.', 'Points as pairs of numbers, figures as equations: how algebra helps solve geometry problems.'),
 ('Землемер отметил на карте участка юрту в точке (2; 1), а колодец в точке (8; 9); одна клетка — 10 м.\n\nКак узнать расстояние от юрты до колодца, не измеряя его на местности?', 'A surveyor marked a yurt at the point (2, 1) and a well at (8, 9) on a plot map; one square is 10 m.\n\nHow can we find the distance from the yurt to the well without measuring it on the ground?'),
 ('Разгадка: по теореме Пифагора', 'The answer: by the Pythagorean theorem'),
 ('Разности координат — это катеты прямоугольного треугольника: 8 − 2 = 6 клеток по горизонтали и 9 − 1 = 8 по вертикали. Гипотенуза √(36 + 64) = 10 клеток, то есть 100 м. Ту же формулу для любых двух точек вывел Декарт, соединив алгебру и геометрию.', 'The coordinate differences are the legs of a right triangle: 8 − 2 = 6 squares across and 9 − 1 = 8 up. The hypotenuse is √(36 + 64) = 10 squares, i.e. 100 m. The same formula works for any two points; Descartes derived it by joining algebra and geometry.'),
 [S('dist', 'Расстояние и середина', 'Distance and midpoint', ('Положение точки задают две <strong>координаты</strong> (x; y). Расстояние между A(x₁; y₁) и B(x₂; y₂) равно √((x₂ − x₁)² + (y₂ − y₁)²). <strong>Середина</strong> отрезка имеет координаты ((x₁ + x₂)/2; (y₁ + y₂)/2).', 'A point’s position is given by two <strong>coordinates</strong> (x, y). The distance between A(x₁, y₁) and B(x₂, y₂) is √((x₂ − x₁)² + (y₂ − y₁)²). The <strong>midpoint</strong> has coordinates ((x₁ + x₂)/2, (y₁ + y₂)/2).'),
    ('AB = √((x₂−x₁)² + (y₂−y₁)²)', 'Расстояние между двумя точками', 'The distance between two points'), m1),
  S('line', 'Уравнение прямой', 'The equation of a line', ('Любая невертикальная прямая задаётся уравнением <strong>y = kx + b</strong>. Число k — <strong>угловой коэффициент</strong> (наклон): k = (y₂ − y₁)/(x₂ − x₁). Параллельные прямые имеют равные k, а перпендикулярные — такие, что k₁ · k₂ = −1.', 'Any non-vertical line is given by the equation <strong>y = kx + b</strong>. The number k is the <strong>slope</strong>: k = (y₂ − y₁)/(x₂ − x₁). Parallel lines have equal k, and perpendicular ones satisfy k₁ · k₂ = −1.'),
    ('y = kx + b', 'Уравнение прямой с угловым коэффициентом', 'The slope–intercept equation of a line'), m2),
  S('circle', 'Уравнение окружности', 'The equation of a circle', ('Точка (x; y) лежит на окружности с центром (a; b) и радиусом R, если её расстояние до центра равно R. Возведя в квадрат, получаем <strong>(x − a)² + (y − b)² = R²</strong>. Если левая часть меньше R², точка внутри круга, если больше — снаружи.', 'A point (x, y) lies on the circle with centre (a, b) and radius R if its distance to the centre equals R. Squaring gives <strong>(x − a)² + (y − b)² = R²</strong>. If the left side is less than R² the point is inside the disc, if greater, outside.'),
    ('(x−a)² + (y−b)² = R²', 'Уравнение окружности', 'The equation of a circle'), m3)],
 [TK(('Расстояние', 'Distance'), ('Найдите расстояние между A(1; 2) и B(7; 10).', 'Find the distance between A(1, 2) and B(7, 10).'), 'Катеты 6 и 8', '√(36 + 64) = 10.', '10.'),
  TK(('Середина', 'Midpoint'), ('Найдите середину отрезка с концами (−3; 4) и (5; −2).', 'Find the midpoint of the segment with endpoints (−3, 4) and (5, −2).'), 'Среднее координат', '((−3 + 5)/2; (4 − 2)/2) = (1; 1).', '(1; 1).'),
  TK(('Прямая', 'A line'), ('Составьте уравнение прямой через (0; 1) и (2; 5).', 'Write the equation of the line through (0, 1) and (2, 5).'), 'k = (5 − 1)/(2 − 0)', 'k = 2, b = 1: y = 2x + 1.', 'y = 2x + 1.'),
  TK(('Окружность', 'A circle'), ('Составьте уравнение окружности с центром (3; −1) и радиусом 4.', 'Write the equation of the circle with centre (3, −1) and radius 4.'), '(x − a)² + (y − b)² = R²', '(x − 3)² + (y + 1)² = 16.', '(x − 3)² + (y + 1)² = 16.'),
  TK(('Принадлежность', 'Membership'), ('Лежит ли точка (6; 2) на окружности (x − 3)² + (y + 1)² = 16?', 'Does the point (6, 2) lie on the circle (x − 3)² + (y + 1)² = 16?'), 'Подставьте координаты', '9 + 9 = 18 ≠ 16: точка вне окружности (18 > 16).', ('Нет, она вне окружности.', 'No, it lies outside.'))],
 [Q('Расстояние между (0; 0) и (3; 4)', 'The distance between (0, 0) and (3, 4)', '5', '7', '12', ('√(9 + 16).', '√(9 + 16).')),
  Q('Середина отрезка с концами (2; 6) и (4; 0)', 'The midpoint of the segment with endpoints (2, 6) and (4, 0)', '(3; 3)', '(6; 6)', '(2; 3)', ('Среднее координат.', 'Average of coordinates.')),
  Q('В уравнении y = kx + b число b —', 'In y = kx + b the number b is', ('где прямая пересекает ось y', 'where the line crosses the y-axis'), ('наклон', 'the slope'), ('длина', 'the length'), ('При x = 0 получаем y = b.', 'At x = 0 we get y = b.')),
  Q('Параллельные прямые имеют', 'Parallel lines have', ('равные k', 'equal k'), ('k₁ · k₂ = −1', 'k₁ · k₂ = −1'), ('равные b', 'equal b'), ('Одинаковый наклон.', 'The same slope.')),
  Q('Прямая y = −2x + 3', 'The line y = −2x + 3', ('опускается', 'falls'), ('поднимается', 'rises'), ('горизонтальна', 'is horizontal'), ('k < 0.', 'k < 0.')),
  Q('Окружность x² + y² = 25 имеет радиус', 'The circle x² + y² = 25 has radius', '5', '25', '√5', ('R² = 25.', 'R² = 25.')),
  Q('Центр окружности (x − 2)² + (y + 5)² = 9', 'The centre of the circle (x − 2)² + (y + 5)² = 9', '(2; −5)', '(−2; 5)', '(2; 5)', ('Знаки меняются.', 'The signs flip.')),
  Q('Точка (1; 1) и окружность x² + y² = 4: точка', 'The point (1, 1) and the circle x² + y² = 4: the point lies', ('внутри', 'inside'), ('на окружности', 'on the circle'), ('вне', 'outside'), ('1 + 1 = 2 < 4.', '1 + 1 = 2 < 4.'))],
 src=[('Wikipedia: Cartesian coordinate system', 'https://en.wikipedia.org/wiki/Cartesian_coordinate_system'), ('Wikipedia: Linear equation', 'https://en.wikipedia.org/wiki/Linear_equation'), ('Wikipedia: Circle', 'https://en.wikipedia.org/wiki/Circle')],
 note=('Участок, юрта и колодец в загадке — условный пример.', 'The plot, yurt and well in the puzzle are an illustrative example.'))
