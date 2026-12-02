# -*- coding: utf-8 -*-
from gen2 import *

m1 = M(('Правильный многоугольник', 'A regular polygon'),
 [('r', 'n', 'Число сторон n', 'Number of sides n', 3, 12, 1, 6)],
 [('Угол многоугольника', 'Interior angle'), ('Сумма углов', 'Sum of angles'), ('Диагоналей', 'Diagonals')],
 'У правильного n-угольника все стороны и все углы равны. Внутренний угол равен (n − 2)·180° : n, а центральный угол между соседними вершинами — 360° : n.', 'In a regular n-gon all sides and all angles are equal. The interior angle is (n − 2)·180° / n, and the central angle between neighbouring vertices is 360° / n.', ('Правильный n-угольник', 'A regular n-gon'),
 r'''const n=v.n,R=105,cx=300,cy=128,P=[];for(let i=0;i<n;i++){const a=-Math.PI/2+i*2*Math.PI/n;P.push([cx+R*Math.cos(a),cy+R*Math.sin(a)])}
 let g=poly(P,"rgba(47,111,93,0.12)",COL.c,3);
 for(let i=0;i<n;i++)g+=L(cx,cy,P[i][0],P[i][1],COL.line,1);
 g+=poly([[cx,cy],[P[0][0],P[0][1]],[P[1][0],P[1][1]]],"rgba(182,83,63,0.2)",COL.a,2)+C(cx,cy,3.5,COL.ink);
 for(let i=0;i<n;i++)g+=C(P[i][0],P[i][1],3.5,COL.c);
 const ia=(n-2)*180/n,ca=360/n;
 g+=TX(cx+34*Math.cos(-Math.PI/2+Math.PI/n),cy+34*Math.sin(-Math.PI/2+Math.PI/n)+4,fnum(ca,1)+"°",COL.a,12,"middle",700)+TX(P[0][0],P[0][1]-12,fnum(ia,1)+"°",COL.c,13,"middle",700);
 return {svg:g,st:[fnum(ia,2)+"°",(n-2)*180+"°",n*(n-3)/2],fb:U("Центральный угол "+fnum(ca,1)+"°, внутренний "+fnum(ia,1)+"°: в сумме 180°, ведь в равнобедренном треугольнике «центр + две соседние вершины» углы при основании равны половинам внутреннего угла.","The central angle is "+fnum(ca,1)+"°, the interior angle "+fnum(ia,1)+"°: they sum to 180°, because in the isosceles triangle “centre + two neighbouring vertices” the base angles are each half of the interior angle.")}''', '0 0 600 256')

m2 = M(('Что происходит в одной вершине', 'What happens at one vertex'),
 [('s', 'k', 'Фигура', 'Shape', ['треугольник', 'квадрат', 'пятиугольник', 'шестиугольник', 'восьмиугольник', 'двенадцатиугольник'], ['triangle', 'square', 'pentagon', 'hexagon', 'octagon', '12-gon'], 1)],
 [('Угол фигуры', 'Interior angle'), ('Вокруг вершины', 'Around a vertex'), ('Замостить', 'Tile the plane')],
 'Чтобы заполнить плоскость одинаковыми правильными многоугольниками, вокруг каждой вершины их углы должны дать ровно 360°. Если остаётся щель — не получится.', 'To fill the plane with identical regular polygons, their angles around each vertex must add up to exactly 360°. If a gap remains, it will not work.', ('Многоугольники вокруг общей вершины', 'Polygons around a common vertex'),
 r'''const ns=[3,4,5,6,8,12],n=ns[v.k],th=(n-2)*180/n,kk=Math.floor(360/th+1e-9),gap=360-kk*th,s=n>8?30:n>5?34:40,O=[300,128],cols=["rgba(182,83,63,0.22)","rgba(63,95,143,0.22)","rgba(47,111,93,0.22)","rgba(201,162,74,0.3)","rgba(102,102,107,0.2)","rgba(182,83,63,0.12)"];
 let g="";
 for(let i=0;i<kk;i++){let ph=deg(i*th),x=O[0],y=O[1],pts=[[x,y]];for(let j=0;j<n-1;j++){x+=s*Math.cos(ph);y-=s*Math.sin(ph);pts.push([x,y]);ph+=deg(360/n)}g+=poly(pts,cols[i%6],COL.ink,2)}
 if(gap>0.01){g+=arcA(O[0],O[1],24,deg(kk*th),deg(360),COL.a,6)}
 g+=C(O[0],O[1],4.5,COL.ink);
 const ok=Math.abs(360/th-Math.round(360/th))<1e-9;
 return {svg:g,st:[fnum(th,1)+"°",kk+" × "+fnum(th,1)+"° = "+fnum(kk*th,1)+"°",ok?U("можно","possible"):U("нельзя: щель "+fnum(gap,1)+"°","impossible: gap "+fnum(gap,1)+"°")],fb:ok?U("360° : "+fnum(th,1)+"° = "+Math.round(360/th)+" — целое число, фигуры сойдутся без щелей.","360° / "+fnum(th,1)+"° = "+Math.round(360/th)+" — a whole number, the shapes meet with no gap."):U("360° : "+fnum(th,1)+"° не целое: красная дуга — щель, которую нечем закрыть.","360° / "+fnum(th,1)+"° is not a whole number: the red arc is a gap that cannot be filled.")}''', '0 0 600 256')

m3 = M(('Паркеты', 'Tilings'),
 [('s', 'k', 'Паркет', 'Tiling', ['треугольники', 'квадраты', 'шестиугольники', 'восьмиугольники и квадраты'], ['triangles', 'squares', 'hexagons', 'octagons and squares'], 2)],
 [('Фигуры', 'Shapes'), ('Углы вокруг вершины', 'Angles around a vertex'), ('Сумма', 'Sum')],
 'Из правильных многоугольников можно собрать паркет только если углы в каждой вершине дают 360°. Это возможно для треугольников, квадратов, шестиугольников и ещё нескольких сочетаний, например восьмиугольник с квадратом.', 'A tiling of regular polygons is possible only if the angles at every vertex add up to 360°. This works for triangles, squares, hexagons and a few combinations, such as an octagon with a square.', ('Паркет из правильных многоугольников', 'A tiling of regular polygons'),
 r'''const k=v.k,col=["rgba(182,83,63,0.28)","rgba(63,95,143,0.28)","rgba(47,111,93,0.28)","rgba(201,162,74,0.35)"];let g="";
 const reg=(cx,cy,r,n,rot,f)=>{const p=[];for(let i=0;i<n;i++){const a=rot+i*2*Math.PI/n;p.push([cx+r*Math.cos(a),cy+r*Math.sin(a)])}return poly(p,f,COL.ink,1.6)};
 if(k===0){const s=34,h=s*Math.sqrt(3)/2;for(let j=-1;j<8;j++)for(let i=-2;i<40;i++){const x=i*s/2+(j%2?s/2:0)*0,y=j*h;const up=(i+j)%2===0;const X=x,Y=y;g+=poly(up?[[X,Y+h],[X+s/2,Y],[X+s,Y+h]]:[[X,Y],[X+s,Y],[X+s/2,Y+h]],col[(i+j+40)%2===0?0:1],COL.ink,1.4)}}
 else if(k===1){const s=36;for(let j=0;j<8;j++)for(let i=0;i<17;i++)g+=R(i*s,j*s,s,s,col[(i+j)%2],COL.ink,1.4)}
 else if(k===2){const s=26,r=s;for(let i=-1;i<16;i++)for(let j=-1;j<7;j++){const cx=i*1.5*s+20,cy=j*Math.sqrt(3)*s+(i%2?Math.sqrt(3)*s/2:0)+10;g+=reg(cx,cy,r,6,0,col[(i%3+3+(j%2?1:0))%3])}}
 else{const s=30,d=s*(1+Math.SQRT2),r=s/(2*Math.sin(Math.PI/8));for(let i=-1;i<10;i++)for(let j=-1;j<5;j++){g+=reg(i*d+40,j*d+40,r,8,Math.PI/8,col[1]);g+=reg((i+0.5)*d+40,(j+0.5)*d+40,s/Math.SQRT2,4,0,col[0])}}
 const st=[["6 × 60°"],["4 × 90°"],["3 × 120°"],["135° + 135° + 90°"]],sums=["360°","360°","360°","360°"];
 return {svg:g,st:[[U("правильные треугольники","regular triangles"),U("квадраты","squares"),U("правильные шестиугольники","regular hexagons"),U("восьмиугольник и квадрат","octagon and square")][k],st[k][0],sums[k]],fb:U("В каждой вершине углы дают полный оборот 360° — поэтому нет ни щелей, ни наложений.","At every vertex the angles make a full turn of 360° — so there are no gaps and no overlaps.")}''', '0 0 600 256')

chapter('11', '11-regular-polygons.html', 'II', ('Правильные многоугольники и паркеты', 'Regular polygons and tilings'),
 ('Углы правильных многоугольников и почему пол можно выложить плиткой не любой формы.', 'The angles of regular polygons and why a floor cannot be tiled with just any shape.'),
 ('Пчёлы строят соты из шестиугольных ячеек, а плиточник кладёт на пол квадратные или шестиугольные плитки.\n\nПочему никто не делает паркет из правильных пятиугольников?', 'Bees build their combs from hexagonal cells, and a tiler lays square or hexagonal tiles on a floor.\n\nWhy does nobody make a floor from regular pentagons?'),
 ('Разгадка: щели в вершинах', 'The answer: gaps at the vertices'),
 ('Угол правильного пятиугольника — 108°. В одной вершине помещаются три пятиугольника (324°), а четвёртый уже не войдёт: остаётся щель 36°. У шестиугольника угол 120°, и три фигуры дают ровно 360° — без щелей и наложений. Поэтому плотно уложить можно треугольники, квадраты и шестиугольники, а пятиугольники — нет.', 'The angle of a regular pentagon is 108°. Three pentagons fit at one vertex (324°), but a fourth will not — a 36° gap remains. A hexagon has a 120° angle, and three of them give exactly 360° — with no gaps or overlaps. So triangles, squares and hexagons can be laid tightly, but pentagons cannot.'),
 [S('ang', 'Углы многоугольника', 'Angles of a polygon', ('Сумма внутренних углов выпуклого n-угольника равна <strong>(n − 2)·180°</strong>: его можно разрезать диагоналями из одной вершины на n − 2 треугольника. У правильного многоугольника все углы равны, поэтому один угол — (n − 2)·180° : n. Число диагоналей n(n − 3) : 2: из каждой вершины выходит n − 3 диагонали, и каждую считают дважды.', 'The sum of the interior angles of a convex n-gon is <strong>(n − 2)·180°</strong>: diagonals from one vertex cut it into n − 2 triangles. In a regular polygon all angles are equal, so one angle is (n − 2)·180° / n. The number of diagonals is n(n − 3)/2: each vertex emits n − 3 diagonals and every diagonal is counted twice.'),
    ('угол = (n − 2)·180° : n', 'Внутренний угол правильного n-угольника', 'The interior angle of a regular n-gon'), m1),
  S('vert', 'Вершина паркета', 'The vertex of a tiling', ('Если в вершине сходятся k одинаковых правильных многоугольников с углом θ, то k·θ = 360°. Подбирая n, получаем всего три варианта: треугольники (6 вокруг вершины), квадраты (4) и шестиугольники (3). У остальных правильных многоугольников 360° на угол нацело не делится.', 'If k identical regular polygons with angle θ meet at a vertex, then k·θ = 360°. Trying different n, we get just three possibilities: triangles (6 around a vertex), squares (4) and hexagons (3). For all other regular polygons 360° is not divisible by the angle.'),
    ('k · θ = 360°', 'Условие плотной укладки', 'The condition for a tight fit'), m2),
  S('park', 'Паркеты из разных фигур', 'Tilings from different shapes', ('Можно комбинировать фигуры: в вершине сходятся, например, два восьмиугольника и квадрат (135° + 135° + 90° = 360°). Так выложены многие полы и тротуарные плитки. Такие узоры из правильных многоугольников называют <strong>полуправильными паркетами</strong>; на плоскости их всего восемь видов.', 'We may combine shapes: at a vertex, for example, two octagons and a square meet (135° + 135° + 90° = 360°). Many floors and paving tiles are laid this way. Such patterns of regular polygons are called <strong>semi-regular tilings</strong>; there are eight kinds in the plane.'),
    ('135° + 135° + 90° = 360°', 'Восьмиугольники и квадраты', 'Octagons and squares'), m3)],
 [TK(('Пятиугольник', 'Pentagon'), ('Найдите внутренний угол правильного пятиугольника.', 'Find the interior angle of a regular pentagon.'), '(5 − 2)·180° : 5', '3·180° : 5 = 540° : 5 = 108°.', '108°.'),
  TK(('Сколько сторон?', 'How many sides?'), ('Угол правильного многоугольника равен 140°. Сколько у него сторон?', 'The angle of a regular polygon is 140°. How many sides does it have?'), 'Внешний угол 40°', 'Внешний угол 180° − 140° = 40°, n = 360° : 40° = 9.', ('9.', '9.')),
  TK(('Сумма углов', 'Sum of angles'), ('Найдите сумму внутренних углов восьмиугольника.', 'Find the sum of the interior angles of an octagon.'), '(8 − 2)·180°', '6 · 180° = 1080°.', '1080°.'),
  TK(('Диагонали', 'Diagonals'), ('Сколько диагоналей у шестиугольника?', 'How many diagonals does a hexagon have?'), 'n(n − 3) : 2', '6 · 3 : 2 = 9.', '9.'),
  TK(('Можно ли?', 'Is it possible?'), ('Можно ли замостить плоскость правильными десятиугольниками?', 'Can the plane be tiled with regular decagons?'), 'Угол десятиугольника — 144°', '360° : 144° = 2,5 — не целое, нельзя.', ('Нет.', 'No.'))],
 [Q('Сумма внутренних углов выпуклого n-угольника', 'The sum of the interior angles of a convex n-gon', '(n − 2)·180°', 'n·180°', '(n + 2)·180°', ('Разрезаем на n − 2 треугольника.', 'We cut it into n − 2 triangles.')),
  Q('Угол правильного шестиугольника', 'The angle of a regular hexagon', '120°', '108°', '135°', ('4·180° : 6 = 120°.', '4·180° / 6 = 120°.')),
  Q('Угол правильного треугольника', 'The angle of a regular triangle', '60°', '90°', '45°', ('Сумма 180°, три равных угла.', 'The sum is 180° split in three equal angles.')),
  Q('Паркет из правильных пятиугольников', 'A tiling of regular pentagons', ('невозможен', 'is impossible'), ('возможен', 'is possible'), ('возможен, если уменьшить', 'is possible if they are shrunk'), ('360° : 108° не целое.', '360° / 108° is not an integer.')),
  Q('Сколько шестиугольников сходится в вершине паркета?', 'How many hexagons meet at a vertex of a tiling?', '3', '4', '6', ('3 · 120° = 360°.', '3 · 120° = 360°.')),
  Q('Сколько диагоналей у пятиугольника?', 'How many diagonals does a pentagon have?', '5', '10', '3', ('5 · 2 : 2 = 5.', '5 · 2 / 2 = 5.')),
  Q('Центральный угол правильного восьмиугольника', 'The central angle of a regular octagon', '45°', '60°', '135°', ('360° : 8.', '360° / 8.')),
  Q('Сумма углов вокруг точки', 'The sum of angles around a point', '360°', '180°', '270°', ('Полный оборот.', 'A full turn.'))],
 src=[('Wikipedia: Regular polygon', 'https://en.wikipedia.org/wiki/Regular_polygon'), ('Wikipedia: Euclidean tilings by convex regular polygons', 'https://en.wikipedia.org/wiki/Euclidean_tilings_by_convex_regular_polygons')],
 note=('Пчёлы и плиточник в загадке — образные примеры.', 'The bees and the tiler in the puzzle are illustrative examples.'))
