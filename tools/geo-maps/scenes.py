# -*- coding: utf-8 -*-
"""Пять переработанных схем глав 3–4 (мягкий стиль: градиенты, плавный рельеф)."""
OUT='/home/claude/atlas-of-knowledge/geography/assets/'
F='font-family="Arial,Helvetica,sans-serif"'
def esc(s): return s.replace('&','&amp;')
def svg(name,title,desc,body,defs='',note=None):
    note=note or ('Схема условная, не в масштабе. / Conceptual diagram, not to scale.')
    s=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 760" role="img" aria-labelledby="title desc">'
       '<title id="title">%s</title><desc id="desc">%s</desc><defs>%s</defs>'
       '<rect width="1200" height="760" fill="#f4f2ec"/>%s'
       '<text x="600" y="742" text-anchor="middle" font-size="14" fill="#5d675f" %s>%s</text></svg>')%(esc(title),esc(desc),defs,body,F,esc(note))
    open(OUT+name,'w',encoding='utf-8').write(s); print(name,len(s)//1024,'KB')
def T(x,y,s,size=18,fill='#23332c',bold=False,anchor='middle'):
    return '<text x="%g" y="%g" text-anchor="%s" font-size="%g" fill="%s"%s %s>%s</text>'%(x,y,anchor,size,fill,' font-weight="700"' if bold else '',F,esc(s))
def title(ru,en): return T(600,50,ru+' / '+en,28,'#1f3b31',True)
def lab(x,y,ru,en,w=250):
    return ('<rect x="%g" y="%g" width="%g" height="46" rx="10" fill="#fffdf6" stroke="#9fb3a5"/>'%(x-w/2,y,w)+T(x,y+20,ru,16,'#1f3b31',True)+T(x,y+38,en,13,'#52625a'))
def ln(x1,y1,x2,y2): return '<path d="M%g %gL%g %g" stroke="#3b4b43" stroke-width="2" fill="none"/><circle cx="%g" cy="%g" r="4" fill="#3b4b43"/>'%(x1,y1,x2,y2,x2,y2)
SKY='<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#cfe6ef"/><stop offset="1" stop-color="#f4f2ec"/></linearGradient>'
GR='<linearGradient id="grass" x2="0" y2="1"><stop stop-color="#8fb56f"/><stop offset="1" stop-color="#6f9a5a"/></linearGradient>'
RK='<linearGradient id="rock" x2="0" y2="1"><stop stop-color="#b9ab94"/><stop offset="1" stop-color="#8c7f6c"/></linearGradient>'
SD='<linearGradient id="sand" x2="0" y2="1"><stop stop-color="#ecd9a8"/><stop offset="1" stop-color="#d3bd86"/></linearGradient>'
WT='<linearGradient id="water" x2="0" y2="1"><stop stop-color="#9fd0dc"/><stop offset="1" stop-color="#2f6f8a"/></linearGradient>'
def tree(x,y,s=1): return '<g transform="translate(%g %g) scale(%g)"><rect x="-3" y="-10" width="6" height="14" fill="#6b4e32"/><path d="M0 -62L20 -20H-20Z" fill="#2f6b49"/><path d="M0 -42L24 -4H-24Z" fill="#3a7b55"/></g>'%(x,y,s)

# ---------- 1. Равнины и плато ----------
terr=('M0 640 L0 600 C70 596 130 604 200 600 C260 596 330 560 400 548 C450 540 480 546 520 540 '
      'L560 470 C600 466 700 462 760 466 L800 520 C840 560 880 556 920 520 L960 440 L1000 360 L1040 420 L1075 310 L1110 400 L1150 330 L1200 380 L1200 640 Z')
b=('<rect width="1200" height="760" fill="url(#sky)"/>'+title('Равнины, низменности и плато','Plains, lowlands and plateaus')+
   '<path d="%s" fill="url(#grass)"/>'%terr+
   '<path d="M860 640 L880 600 L930 560 L1000 600 L1040 640Z" fill="#6e8f58" opacity=".4"/>'+
   '<path d="M920 520 L960 440 L1000 360 L1040 420 L1075 310 L1110 400 L1150 330 L1200 380 L1200 640 L920 640Z" fill="url(#rock)" opacity=".9"/>'+
   '<path d="M1075 310 L1090 330 L1060 332Z M1150 330 L1165 350 L1135 352Z" fill="#fff"/>'+
   '<path d="M0 640H1200" stroke="#2f6f8a" stroke-width="4"/>'+T(60,664,'уровень моря / sea level',13,'#2f6f8a',False,'start')+
   '<path d="M0 600H1200" stroke="#7a8a80" stroke-width="1.5" stroke-dasharray="7 6"/>'+T(1190,592,'≈200 м',13,'#52625a',False,'end')+
   '<path d="M0 540H1200" stroke="#7a8a80" stroke-width="1.5" stroke-dasharray="7 6"/>'+T(1190,532,'≈500 м',13,'#52625a',False,'end')+
   tree(90,600,.8)+tree(150,602,.7)+tree(430,548,.7)+tree(470,546,.6)+
   ln(120,390,120,590)+lab(120,344,'Низменность','Lowland',230)+
   ln(330,300,330,565)+lab(330,254,'Равнина','Plain',230)+
   ln(520,230,500,545)+lab(520,184,'Возвышенность','Upland',230)+
   ln(660,380,660,466)+lab(660,334,'Плато (плоская вершина)','Plateau',260)+
   ln(1060,200,1075,312)+lab(1060,154,'Нагорье','Highland',230))
svg('04-5-A-plains-plateaus-bilingual.svg','РАВНИНЫ, НИЗМЕННОСТИ И ПЛАТО / PLAINS, LOWLANDS AND PLATEAUS','Сравнительный профиль низменности, равнины, возвышенности, плато и нагорья; высоты условные. / Comparative profile of lowland, plain, upland, plateau and highland; elevations are illustrative.',b,SKY+GR+RK)

# ---------- 2. Берег и дно океана ----------
prof=('M380 372 C440 392 520 400 590 404 C650 410 690 480 730 540 C760 590 790 612 840 616 L960 618 C990 640 1010 690 1030 724 C1050 690 1070 640 1100 618 C1120 590 1135 560 1150 562 C1170 566 1180 600 1200 612')
b=('<rect width="1200" height="760" fill="url(#sky)"/>'+title('Побережье и рельеф дна океана','Coastal and ocean-floor relief')+
   '<rect x="360" y="372" width="840" height="388" fill="url(#water)"/>'+
   '<path d="M360 372H1200" stroke="#e8f6f8" stroke-width="5"/>'+
   '<path d="%s L1200 760 L380 760Z" fill="url(#rock)"/>'%prof+
   '<path d="%s" fill="none" stroke="#6f6454" stroke-width="3"/>'%prof+
   '<path d="M0 300 L0 330 L250 330 C300 332 340 350 380 372 L380 760 L0 760Z" fill="url(#rock)"/>'+
   '<path d="M0 300 L0 330 L250 330 C300 332 340 350 380 372 L380 392 C330 380 280 352 230 350 L0 350Z" fill="url(#grass)"/>'+
   '<path d="M250 330 C300 330 345 350 384 380" fill="none" stroke="#ecd9a8" stroke-width="12" stroke-linecap="round"/>'+
   '<path d="M384 376 C440 366 500 362 560 368 C510 380 450 384 392 386Z" fill="#ecd9a8" stroke="#c8b274"/>'+
   '<ellipse cx="790" cy="366" rx="44" ry="14" fill="#8c7f6c"/><path d="M590 372 C650 364 730 364 760 366 C730 378 650 380 590 378Z" fill="#ecd9a8"/>'+
   '<ellipse cx="960" cy="372" rx="90" ry="9" fill="#ecd9a8" stroke="#c8b274"/><path d="M885 372 Q960 346 1035 372Z" fill="#ecd9a8"/>'+tree(960,362,.45)+
   tree(80,330,.9)+tree(150,332,.8)+tree(210,332,.7)+
   ln(300,240,300,332)+lab(300,194,'Берег','Shore',180)+
   ln(470,250,470,368)+lab(470,204,'Коса','Spit',170)+
   ln(690,250,690,368)+lab(690,204,'Томболо','Tombolo',180)+
   ln(960,250,960,345)+lab(960,204,'Барьерный остров','Barrier island',250)+
   ln(500,470,500,398)+lab(500,474,'Шельф','Shelf',170)+
   ln(690,520,690,480)+lab(520,560,'Материковый склон','Continental slope',250)+
   ln(520,562,700,500)+
   ln(880,660,880,618)+lab(880,660,'Абиссальная равнина','Abyssal plain',260)+
   ln(1100,470,1150,562)+lab(1100,424,'Хребет','Ridge',150)+
   ln(1030,640,1030,722)+lab(1030,470,'Желоб','Trench',150)+ln(1030,516,1030,640))
svg('04-10-A-coastal-ocean-floor-bilingual.svg','ПОБЕРЕЖЬЕ И РЕЛЬЕФ ДНА ОКЕАНА / COASTAL AND OCEAN-FLOOR RELIEF','Профиль берега и океанического дна: коса, томболо, барьерный остров, шельф, материковый склон, абиссальная равнина, хребет и желоб. / Coastal and seafloor profile: spit, tombolo, barrier island, shelf, continental slope, abyssal plain, ridge and trench.',b,SKY+SD+WT+GR+RK)

# ---------- 3. Склоновые процессы ----------
def panel(i,ru,en,inner):
    x=40+(i%3)*380; y=90+(i//3)*320
    return ('<g transform="translate(%d %d)"><rect width="360" height="300" rx="16" fill="#fffdf6" stroke="#b9c7bc"/>'
            '<clipPath id="pc%d"><rect width="360" height="300" rx="16"/></clipPath><g clip-path="url(#pc%d)"><rect width="360" height="300" fill="url(#sky)"/>%s</g>'
            '%s</g>')%(x,y,i,i,inner,T(180,250,ru,18,'#1f3b31',True)+T(180,272,en,14,'#52625a'))
def rocks(pts,fill='#8c7f6c'): return ''.join('<circle cx="%g" cy="%g" r="%g" fill="%s"/>'%(x,y,r,fill) for x,y,r in pts)
hill='<path d="M0 200 L130 120 L360 190 L360 230 L0 230Z" fill="url(#grass)"/>'
inner=[
 # fall: вертикальный обрыв
 '<path d="M0 230 L0 70 L150 70 L150 230Z" fill="url(#rock)"/><path d="M150 230 L150 70" stroke="#6f6454" stroke-width="3"/><path d="M150 230H360V200H260L190 230Z" fill="url(#grass)"/>'+rocks([(165,100,9),(180,150,8),(200,205,10),(228,208,8)],'#7a6d5a')+'<path d="M160 90 L168 140 M176 120 L182 170" stroke="#444" stroke-dasharray="4 5"/>',
 # topple: блок наклоняется
 '<path d="M0 230 L0 120 L120 120 L120 230Z" fill="url(#rock)"/><g transform="rotate(18 150 120)"><rect x="110" y="40" width="70" height="80" fill="#a99a82" stroke="#6f6454" stroke-width="2"/></g><path d="M200 70 A60 60 0 0 1 225 130" stroke="#b9503f" stroke-width="3" fill="none" marker-end="url(#ah)"/>'+rocks([(180,214,10),(210,220,8)],'#7a6d5a')+'<path d="M120 230H360V210H200Z" fill="url(#grass)"/>',
 # slide: оползень по дуге
 hill+'<path d="M110 130 C150 200 250 200 310 175" fill="none" stroke="#b9503f" stroke-width="3" stroke-dasharray="6 5"/><path d="M130 142 C170 180 240 184 290 172 L310 190 L150 190Z" fill="#a98a62" stroke="#6f6454"/>'+tree(190,172,.5)+tree(235,176,.5),
 # debris flow: сель по руслу
 '<path d="M0 230 L0 40 L120 80 L200 150 L360 200 L360 230Z" fill="url(#rock)"/><path d="M90 70 C150 120 190 170 360 205 L360 230 L200 230 C170 190 140 140 90 70Z" fill="#a7865a"/>'+rocks([(150,125,6),(190,165,7),(240,190,6),(300,203,8)],'#6b5a45'),
 # talus: конус осыпи
 '<path d="M0 230 L0 40 L110 40 L110 100 L250 230Z" fill="url(#rock)"/><path d="M110 100 L250 230 L40 230Z" fill="#b9ab94"/>'+rocks([(120,130,5),(150,170,6),(190,200,6),(100,185,5),(210,222,5),(80,215,6),(140,222,6)],'#7a6d5a')+'<path d="M250 230H360V212H280Z" fill="url(#grass)"/>',
 # creep: наклонённые стволы
 hill+tree(80,168,.55)+'<g transform="rotate(10 160 160)">'+tree(160,172,.55)+'</g><g transform="rotate(16 230 170)">'+tree(230,184,.55)+'</g><path d="M150 126 L260 162" stroke="#c9d6cc" stroke-width="2"/><path d="M110 120 Q150 150 190 140 T300 175" fill="none" stroke="#b9503f" stroke-width="3" marker-end="url(#ah)"/>',
]
names=[('Падение','Fall'),('Опрокидывание','Topple'),('Оползень','Slide'),('Сель','Debris flow'),('Осыпное отложение','Talus deposit'),('Ползучесть','Creep')]
AH='<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#b9503f"/></marker>'
b=title('Процессы на склонах','Slope processes')+''.join(panel(i,names[i][0],names[i][1],inner[i]) for i in range(6))
svg('04-11-A-slope-processes-bilingual.svg','ПРОЦЕССЫ НА СКЛОНАХ / SLOPE PROCESSES','Схема падения, опрокидывания, оползня, селя, осыпного отложения и медленного ползучего движения. / Diagram of fall, topple, slide, debris flow, talus deposit and slow creep.',b,SKY+GR+RK+AH)

# ---------- 4. Выветривание ----------
def wpanel(i,ru,sub_ru,en,sub_en,inner):
    x=40+i*387
    return ('<g transform="translate(%d 90)"><rect width="373" height="600" rx="16" fill="#fffdf6" stroke="#b9c7bc"/>'
            '<clipPath id="wp%d"><rect width="373" height="400" rx="16"/></clipPath><g clip-path="url(#wp%d)"><rect width="373" height="400" fill="url(#sky)"/>%s</g>%s%s%s%s</g>')%(
        x,i,i,inner,T(186,440,ru,22,'#1f3b31',True),T(186,466,en,15,'#52625a'),T(186,508,sub_ru,16,'#23332c'),T(186,532,sub_en,13,'#52625a'))
phys=('<path d="M0 400 L0 250 C60 230 120 240 180 235 C240 230 300 245 373 235 L373 400Z" fill="url(#rock)"/>'
      '<path d="M186 235 L176 285 L196 320 L180 380" stroke="#4f4538" stroke-width="5" fill="none"/>'
      '<path d="M176 285 L196 320 L186 300Z" fill="#9fd0dc"/>'+rocks([(90,225,12),(135,222,9),(250,222,13),(300,226,10),(60,240,8)],'#7a6d5a')+
      '<path d="M120 150 l14 -14 l14 14 M120 150 v30 M134 136 v44 M148 150 v30" stroke="#2f6f8a" stroke-width="3" fill="none"/>'+T(134,128,'лёд',14,'#2f6f8a',True)+T(134,198,'замерзание в трещине',12,'#2f6f8a'))
chem=('<path d="M0 400 L0 240 C80 225 160 232 230 228 C300 224 340 240 373 232 L373 400Z" fill="url(#rock)"/>'
      '<path d="M50 240 Q70 262 90 248 T140 250 T200 246 T260 244" fill="none" stroke="#e7e0d0" stroke-width="10" opacity=".7"/>'
      +''.join('<path d="M%d 80 q-7 14 0 20 q7 -6 0 -20z" fill="#7fc0d8"/><path d="M%d 80 v-40" stroke="#c7e3ee" stroke-width="2" opacity=".6"/>'%(x,x) for x in (80,140,200,260,320))+
      T(186,138,'дождь + CO₂ → слабая кислота',14,'#2f6f8a',True)+T(186,158,'rain + CO₂ → weak acid',12,'#2f6f8a')+
      '<path d="M150 300 C190 330 230 320 260 350" stroke="#8fd0c8" stroke-width="5" fill="none"/><circle cx="170" cy="318" r="4" fill="#fff"/><circle cx="210" cy="328" r="5" fill="#fff"/>')
bio=('<path d="M0 400 L0 250 C70 240 140 246 190 240 C260 232 320 244 373 236 L373 400Z" fill="url(#rock)"/>'
     '<path d="M186 240 C180 270 170 300 150 340 M186 240 C190 280 200 310 215 350 M186 240 C165 262 140 270 110 290" stroke="#6b4e32" stroke-width="5" fill="none" stroke-linecap="round"/>'
     '<path d="M186 242 L186 200" stroke="#6b4e32" stroke-width="12"/>'+tree(186,205,1.6)+
     '<path d="M60 246 q10 -14 22 -4 q12 -10 20 4Z M270 244 q10 -14 22 -4 q12 -10 20 4Z" fill="#b6c96a"/>'+T(80,232,'лишайник',12,'#5d6e1f',True,'middle'))
b=title('Выветривание','Weathering')+wpanel(0,'Физическое','Разрушение без изменения состава','Physical','Breakdown without chemical change',phys)+wpanel(1,'Химическое','Минералы изменяются реакциями','Chemical','Minerals altered by reactions',chem)+wpanel(2,'Биологическое','Корни и организмы воздействуют на породу','Biological','Roots and organisms affect rock',bio)
svg('04-12-A-weathering-processes-bilingual.svg','ВЫВЕТРИВАНИЕ / WEATHERING PROCESSES','Сравнение физического, химического и биологического выветривания. / Comparison of physical, chemical and biological weathering.',b,SKY+GR+RK)

# ---------- 5. Карст ----------
b=('<rect width="1200" height="760" fill="url(#sky)"/>'+title('Карстовая система','Karst system')+
   '<path d="M120 250 L980 250 L1100 330 L1100 690 L240 690 L120 610Z" fill="#cdbfa8"/>'+  # блок
   '<path d="M120 250 L980 250 L1100 330 L240 330Z" fill="url(#grass)"/>'+
   '<path d="M120 250 L240 330 L240 690 L120 610Z" fill="#a89a82"/><path d="M240 330 L1100 330 L1100 690 L240 690Z" fill="url(#rock)"/>'+
   # воронка
   '<path d="M470 330 L520 372 L580 372 L630 330Z" fill="#6f9a5a" stroke="#4f7a3e" stroke-width="2"/>'+
   # ручей на поверхности и понор
   '<path d="M240 345 C320 352 360 360 400 372 C420 380 430 378 436 372" fill="none" stroke="#5fb0cf" stroke-width="9"/><circle cx="440" cy="372" r="16" fill="#2f3d46"/>'+
   # подземный поток и пещера
   '<path d="M440 380 C440 440 470 500 560 540 C700 590 800 580 900 600 C980 612 1050 640 1100 650" fill="none" stroke="#5fb0cf" stroke-width="10" stroke-linecap="round"/>'+
   '<path d="M540 470 C560 440 700 430 760 470 C800 500 780 560 700 580 C600 600 520 560 540 470Z" fill="#3b3a38"/>'+
   '<path d="M600 465 l10 38 l10 -38 M660 458 l9 30 l9 -30 M720 462 l8 28 l8 -28" fill="#d9cdb8" stroke="#bcae95"/>'+
   '<path d="M590 568 l10 -34 l10 34 M690 575 l9 -28 l9 28" fill="#d9cdb8" stroke="#bcae95"/>'+
   '<path d="M1100 650 C1110 660 1120 664 1160 668" stroke="#5fb0cf" stroke-width="10" fill="none"/><circle cx="1100" cy="650" r="9" fill="#2f3d46"/>'+
   tree(300,345,.9)+tree(340,350,.8)+tree(900,330,.8)+tree(960,335,.7)+
   ln(550,230,550,372)+lab(550,184,'Воронка','Sinkhole',190)+
   ln(300,232,440,366)+lab(260,186,'Понор','Swallow hole',190)+
   ln(820,306,740,480)+lab(850,260,'Пещера','Cave',170)+
   lab(1000,200,'Подземный поток','Underground stream',270)+ln(1000,246,860,598)+
   ln(1000,692,1096,654)+lab(920,692,'Источник','Spring',150)+
   T(610,420,'Сталактит — свисает сверху',13,'#fff',False,'middle')+T(645,640,'Сталагмит — растёт снизу',13,'#23332c',False,'middle')+
   T(645,656,'Stalactite hangs down · Stalagmite grows up',12,'#52625a',False,'middle'))
svg('04-9-A-karst-system-bilingual.svg','КАРСТОВАЯ СИСТЕМА / KARST SYSTEM','Блок-диаграмма карстового массива с воронкой, понором, пещерой, подземным потоком, источником, сталактитами и сталагмитами. / Block diagram of a karst massif with sinkhole, swallow hole, cave, underground flow, spring, stalactites and stalagmites.',b,SKY+GR+RK)
