# -*- coding: utf-8 -*-
"""Статичные SVG-схемы для глав 13, 14, 24 (блок «Схемы», вставляется как photos/NN.html). Свои рисунки, CC BY 4.0."""
import math
INK='#1f2a27'; G='#2f6f5d'; GO='#c9a24a'; RED='#b5473a'; BL='#3a6ea5'; MUT='#8a8f8c'; FILL='rgba(47,111,93,0.10)'
def pt(p): return f'{p[0]:.1f},{p[1]:.1f}'
def line(p,q,c=INK,w=2,dash=''): return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+' stroke-linecap="round"/>'
def circ(c,r,stroke=INK,fill='none',w=2): return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'
def dot(p,r=3.6,c=INK): return circ(p,r,c,c,1)
def txt(p,s,dx=0,dy=0,c=INK,sz=14,it=True): return f'<text x="{p[0]+dx:.1f}" y="{p[1]+dy:.1f}" font-size="{sz}" fill="{c}" font-family="Georgia,serif"'+(' font-style="italic"' if it else '')+f' text-anchor="middle">{s}</text>'
def poly(ps,fill=FILL,c=INK,w=2.4): return f'<polygon points="{" ".join(pt(p) for p in ps)}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
def rightmark(v,a,b,s=9):
    ua=((a[0]-v[0]),(a[1]-v[1])); ub=((b[0]-v[0]),(b[1]-v[1])); la=math.hypot(*ua); lb=math.hypot(*ub)
    ua=(ua[0]/la*s,ua[1]/la*s); ub=(ub[0]/lb*s,ub[1]/lb*s)
    p1=(v[0]+ua[0],v[1]+ua[1]); p3=(v[0]+ub[0],v[1]+ub[1]); p2=(p1[0]+ub[0],p1[1]+ub[1])
    return f'<polyline points="{pt(p1)} {pt(p2)} {pt(p3)}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
def svg(body,w=300,h=250,alt=''): return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{alt}" style="display:block;width:100%;height:auto;background:#fbfbf8">{body}</svg>'
def card(body,ru,en,nr,ne,alt):
    return (f'<figure class="sp-card">{svg(body,alt=alt)}<figcaption><b><span data-l="ru">{ru}</span><span data-l="en">{en}</span></b><small>'
            f'<span data-l="ru">{nr} · Схема: автор Атласа, CC BY 4.0</span><span data-l="en">{ne} · Diagram: the Atlas author, CC BY 4.0</span></small></figcaption></figure>')
CSS=('<style>.sp-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}.sp-card{margin:0;background:#fff;border:1px solid #deded9;min-width:0}'
 '.sp-card figcaption{padding:9px 11px 11px;font-size:12.5px;line-height:1.5;color:#57575a}.sp-card small{display:block;margin-top:4px;color:#66666b;font-size:11.5px}</style>')
def section(cards,intro_ru,intro_en):
    return (CSS+'<section class="section" id="schemes"><h2><span data-l="ru">Схемы</span><span data-l="en">Diagrams</span></h2>'
     f'<p><span data-l="ru">{intro_ru}</span><span data-l="en">{intro_en}</span></p><div class="sp-gallery">'+''.join(cards)+'</div></section>')
def write(n,s): open(f'photos/{n}.html','w',encoding='utf-8').write(s)

# ---------- глава 13 ----------
A=(40,190);B=(262,190);C=(120,38)
mid=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2)
def foot(p,q,r):  # основание перпендикуляра из p на qr
    ux,uy=r[0]-q[0],r[1]-q[1]; t=((p[0]-q[0])*ux+(p[1]-q[1])*uy)/(ux*ux+uy*uy); return (q[0]+t*ux,q[1]+t*uy)
def labels(): return txt(A,'A',-12,6)+txt(B,'B',12,6)+txt(C,'C',0,-9)
Ma,Mb,Mc=mid(B,C),mid(C,A),mid(A,B)
Gp=((A[0]+B[0]+C[0])/3,(A[1]+B[1]+C[1])/3)
b1=poly([A,B,C])+line(A,Ma,G,2)+line(B,Mb,GO,2)+line(C,Mc,BL,2)+''.join(dot(m,3,MUT) for m in (Ma,Mb,Mc))+dot(Gp,5,RED)+labels()+txt(Gp,'G',13,-6,RED)+txt((205,242),'AG : GM = 2 : 1',0,0,INK,13,False)
a_=math.dist(B,C);b_=math.dist(C,A);c_=math.dist(A,B);P=(a_+b_+c_)/2
I=((a_*A[0]+b_*B[0]+c_*C[0])/(2*P),(a_*A[1]+b_*B[1]+c_*C[1])/(2*P)); S=abs((B[0]-A[0])*(C[1]-A[1])-(C[0]-A[0])*(B[1]-A[1]))/2; r=S/P
b2=poly([A,B,C])+circ(I,r,GO,'rgba(201,162,74,0.15)',2.4)+line(A,I,G,1.8)+line(B,I,G,1.8)+line(C,I,G,1.8)+line(I,foot(I,A,B),MUT,1.4,'4 3')+dot(I,4.5)+labels()+txt(I,'I',-4,-8)+txt((150,242),'r = S : p',0,0,INK,13,False)
D=2*(A[0]*(B[1]-C[1])+B[0]*(C[1]-A[1])+C[0]*(A[1]-B[1])); sq=lambda p:p[0]**2+p[1]**2
Ux=(sq(A)*(B[1]-C[1])+sq(B)*(C[1]-A[1])+sq(C)*(A[1]-B[1]))/D; Uy=(sq(A)*(C[0]-B[0])+sq(B)*(A[0]-C[0])+sq(C)*(B[0]-A[0]))/D; O=(Ux,Uy); R=math.dist(O,A)
def perp(p,q,k=60):
    m=mid(p,q); dx,dy=-(q[1]-p[1]),q[0]-p[0]; l=math.hypot(dx,dy); return line((m[0]-dx/l*k,m[1]-dy/l*k),(m[0]+dx/l*k,m[1]+dy/l*k),G,1.8)
b3=f'<svg x="0" y="0" width="300" height="230" viewBox="-30 -10 360 260" overflow="visible">'
b3='<g transform="translate(42 30) scale(.72)">'+poly([A,B,C])+circ(O,R,GO,'none',2.6)+perp(A,B)+perp(B,C)+perp(C,A)+dot(O,5.5,RED)+labels()+txt(O,'O',14,-8,RED,16)+'</g>'+txt((150,242),'R = abc : 4S',0,0,INK,13,False)
Hh=None
fA=foot(A,B,C);fB=foot(B,C,A);fC=foot(C,A,B)
# ортоцентр: пересечение высот из A и B
def inter(p1,p2,p3,p4):
    x1,y1=p1;x2,y2=p2;x3,y3=p3;x4,y4=p4; d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4); t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d; return (x1+t*(x2-x1),y1+t*(y2-y1))
Hh=inter(A,fA,B,fB)
b4=poly([A,B,C])+line(A,fA,G,1.8)+line(B,fB,GO,1.8)+line(C,fC,BL,1.8)+rightmark(fC,A,C)+dot(Hh,4.5,RED)+labels()+txt(Hh,'H',12,-6,RED)+txt((150,242),'AH · BH · CH',0,0,INK,13,False)
c13=[card(b1,'Медианы → центр тяжести','Medians → the centroid','Три медианы сходятся в одной точке G, она делит каждую как 2 : 1','Three medians meet at one point G, dividing each in the ratio 2 : 1','Медианы'),
 card(b2,'Биссектрисы → вписанная окружность','Bisectors → the incircle','Центр I одинаково удалён от всех сторон; r = S : p','The centre I is equally far from all sides; r = S : p','Вписанная окружность'),
 card(b3,'Серединные перпендикуляры → описанная окружность','Perpendicular bisectors → the circumcircle','Центр O одинаково удалён от всех вершин','The centre O is equally far from all vertices','Описанная окружность'),
 card(b4,'Высоты → ортоцентр','Altitudes → the orthocentre','Три высоты (или их продолжения) пересекаются в точке H','The three altitudes (or their extensions) meet at H','Высоты')]
write('13',section(c13,'Те же четыре тройки линий — на одной странице, для печати и повторения.','The same four triples of lines on one page, for printing and revision.'))

# ---------- глава 14 ----------
O1=(150,115); R1=70
def onc(deg,c=O1,r=R1): a=math.radians(deg); return (c[0]+r*math.cos(a),c[1]-r*math.sin(a))
T=onc(40); tx,ty=-(T[1]-O1[1]),T[0]-O1[0]; l=math.hypot(tx,ty); u=(tx/l,ty/l)
d1=circ(O1,R1,G,FILL,2.4)+line((T[0]-u[0]*95,T[1]-u[1]*95),(T[0]+u[0]*95,T[1]+u[1]*95),RED,2.2)+line(O1,T,INK,2)+dot(O1)+dot(T,4,RED)+rightmark(T,O1,(T[0]+u[0]*30,T[1]+u[1]*30),10)+txt(O1,'O',-11,5)+txt(T,'T',10,-8,RED)+txt((150,242),'OT ⟂ касательная',0,0,INK,13,False).replace('касательная','касательной')
Pp=(270,115); dpo=Pp[0]-O1[0]; ang=math.degrees(math.acos(R1/dpo)); T1=onc(ang); T2=onc(-ang)
d2=circ(O1,R1,G,FILL,2.4)+line(Pp,T1,RED,2.2)+line(Pp,T2,RED,2.2)+line(O1,T1,INK,1.6,'4 3')+line(O1,T2,INK,1.6,'4 3')+line(O1,Pp,MUT,1.2,'2 3')+dot(O1)+dot(Pp,4,INK)+dot(T1,3.6,RED)+dot(T2,3.6,RED)+txt(O1,'O',-11,5)+txt(Pp,'P',10,-8)+txt(T1,'A',-4,-9,RED)+txt(T2,'B',-4,19,RED)+txt((150,242),'PA = PB',0,0,INK,13,False)
# вписанный четырёхугольник/треугольник касание: отрезки от вершины
# внешняя общая касательная двух окружностей
c1=(85,120);r1=55;c2=(215,120);r2=30
# внешняя касательная: угол
dd=c2[0]-c1[0]; s=(r1-r2)/dd; phi=math.asin(s)
def tp(c,r,sgn): a=math.pi/2-phi if sgn>0 else -(math.pi/2-phi); return (c[0]+r*math.cos(a),c[1]-r*math.sin(a))
pA=tp(c1,r1,1);pB=tp(c2,r2,1)
ex=(pB[0]-pA[0],pB[1]-pA[1]); le=math.hypot(*ex); ex=(ex[0]/le,ex[1]/le)
d3=circ(c1,r1,G,FILL,2.4)+circ(c2,r2,BL,'rgba(58,110,165,0.10)',2.4)+line((pA[0]-ex[0]*25,pA[1]-ex[1]*25),(pB[0]+ex[0]*25,pB[1]+ex[1]*25),RED,2.2)+line(c1,pA,INK,1.6,'4 3')+line(c2,pB,INK,1.6,'4 3')+dot(c1)+dot(c2)+dot(pA,3.6,RED)+dot(pB,3.6,RED)+txt((150,242),'O₁A ∥ O₂B, ⟂ касательной',0,0,INK,13,False).replace('касательной','касательной')
c14=[card(d1,'Касательная ⟂ радиус','Tangent ⟂ radius','Радиус, проведённый в точку касания, перпендикулярен касательной','The radius drawn to the point of tangency is perpendicular to the tangent','Касательная и радиус'),
 card(d2,'Две касательные из точки','Two tangents from a point','Отрезки касательных от точки P до точек касания равны','The tangent segments from P to the points of tangency are equal','Две касательные'),
 card(d3,'Общая касательная двух окружностей','A common tangent of two circles','Радиусы в точки касания параллельны: оба перпендикулярны одной прямой','The radii to the points of tangency are parallel: both are perpendicular to one line','Общая касательная')]
write('14',section(c14,'Три картинки, которые нужно запомнить в этой главе.','Three pictures to remember in this chapter.'))

# ---------- глава 24 ----------
# конус сбоку (слева) + настоящая форма кривой (справа)
def cone_side(plane):
    apex=(95,20)
    return (poly([apex,(25,185),(165,185)],'rgba(47,111,93,0.08)',G,2.2)+f'<ellipse cx="95" cy="185" rx="70" ry="11" fill="rgba(47,111,93,0.12)" stroke="{G}" stroke-width="1.6"/>'+plane)
def inset(shape,cap):
    return f'<rect x="192" y="60" width="98" height="100" rx="6" fill="#fff" stroke="{MUT}" stroke-width="1"/>'+shape+txt((241,176),cap,0,0,MUT,11,False)
def sec_circle():
    return cone_side(line((12,120),(178,120),RED,2.4))+inset(circ((241,110),30,RED,'rgba(181,71,58,0.15)',2.2),'вид сверху / top view')
def sec_ellipse():
    return cone_side(line((20,150),(170,95),RED,2.4))+inset(f'<ellipse cx="241" cy="110" rx="40" ry="24" fill="rgba(181,71,58,0.15)" stroke="{RED}" stroke-width="2.2"/>','вид сверху / top view')
def sec_parabola():
    return cone_side(line((15,150),(125,55),RED,2.4))+inset(f'<path d="M 212 82 Q 241 150 270 82" fill="none" stroke="{RED}" stroke-width="2.4"/>','вид сверху / top view')
def sec_hyper():
    return cone_side(line((78,15),(78,190),RED,2.4))+inset(f'<path d="M 207 82 Q 226 110 207 138" fill="none" stroke="{RED}" stroke-width="2.4"/><path d="M 275 82 Q 256 110 275 138" fill="none" stroke="{RED}" stroke-width="2.4"/>','вид спереди / front view')
# куб с сечением (шестиугольник) -- проекция
def cube_hex():
    o=(70,150); dx=(110,0); dy=(0,-110); dz=(45,-38)
    P=lambda i,j,k:(o[0]+dx[0]*i+dz[0]*k, o[1]+dy[1]*j+dz[1]*k)
    v={(i,j,k):P(i,j,k) for i in (0,1) for j in (0,1) for k in (0,1)}
    edges=[((0,0,0),(1,0,0)),((0,1,0),(1,1,0)),((0,0,1),(1,0,1)),((0,1,1),(1,1,1)),((0,0,0),(0,1,0)),((1,0,0),(1,1,0)),((0,0,1),(0,1,1)),((1,0,1),(1,1,1)),((0,0,0),(0,0,1)),((1,0,0),(1,0,1)),((0,1,0),(0,1,1)),((1,1,0),(1,1,1))]
    hidden={((0,0,1),(1,0,1)),((0,0,1),(0,1,1)),((0,0,0),(0,0,1))}
    g=''.join(line(v[a],v[b],MUT if (a,b) in hidden else INK,1.8,'4 3' if (a,b) in hidden else '') for a,b in edges)
    mids=[P(.5,0,0),P(1,.5,0),P(1,1,.5),P(.5,1,1),P(0,.5,1),P(0,0,.5)]
    g+=poly(mids,'rgba(181,71,58,0.22)',RED,2.2)+''.join(dot(m,3,RED) for m in mids)
    return g
# пирамида с сечением, параллельным основанию
def pyramid_sec():
    ap=(150,22); b=[(55,170),(215,170),(255,140),(95,140)]
    g=''
    g+=poly([b[0],b[1],b[2],b[3]],'rgba(47,111,93,0.06)',MUT,1.4)
    k=0.45
    sec=[(ap[0]+(p[0]-ap[0])*(1-k)*1.0+0, ap[1]+(p[1]-ap[1])*(1-k)) for p in b]
    sec=[(ap[0]+(p[0]-ap[0])*0.55, ap[1]+(p[1]-ap[1])*0.55) for p in b]
    g+=line(ap,b[0],INK,1.8)+line(ap,b[1],INK,1.8)+line(ap,b[2],INK,1.8)+line(ap,b[3],MUT,1.4,'4 3')
    g+=line(b[0],b[1],INK,1.8)+line(b[1],b[2],INK,1.8)+line(b[2],b[3],MUT,1.4,'4 3')+line(b[3],b[0],MUT,1.4,'4 3')
    g+=poly(sec,'rgba(181,71,58,0.22)',RED,2.2)
    return g
c24=[card(sec_circle(),'Плоскость ⟂ оси → круг','A plane ⟂ the axis → a circle','Сечение конуса плоскостью, перпендикулярной оси, — круг','A plane perpendicular to the axis cuts a cone in a circle','Круг'),
 card(sec_ellipse(),'Наклонная плоскость → эллипс','A tilted plane → an ellipse','Плоскость, пересекающая все образующие, даёт эллипс','A plane crossing every generator gives an ellipse','Эллипс'),
 card(sec_parabola(),'Параллельна образующей → парабола','Parallel to a generator → a parabola','Плоскость параллельна одной из образующих — получается парабола','A plane parallel to one generator gives a parabola','Парабола'),
 card(sec_hyper(),'Параллельна оси → гипербола','Parallel to the axis → a hyperbola','Плоскость пересекает обе половины двойного конуса (здесь показана одна)','The plane meets both nappes of a double cone (one is shown)','Гипербола'),
 card(cube_hex(),'Сечение куба: правильный шестиугольник','A cube section: a regular hexagon','Плоскость через середины шести рёбер даёт правильный шестиугольник','A plane through the midpoints of six edges gives a regular hexagon','Сечение куба'),
 card(pyramid_sec(),'Сечение пирамиды, параллельное основанию','A pyramid section parallel to the base','Получается фигура, подобная основанию, с коэффициентом подобия k','The result is similar to the base, with similarity ratio k','Сечение пирамиды')]
write('24',section(c24,'Кривые, которые получаются при сечении конуса, и сечения многогранников. Схемы условные: форма кривых показана приблизительно.','Curves obtained by cutting a cone, and sections of polyhedra. The diagrams are schematic: the curves are drawn approximately.'))
print('ok')
