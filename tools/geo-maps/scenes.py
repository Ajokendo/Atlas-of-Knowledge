# -*- coding: utf-8 -*-
"""Пять переработанных схем глав 3–4 (мягкий стиль: градиенты, плавный рельеф)."""
import math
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

MN='<linearGradient id="mantle" x2="0" y2="1"><stop stop-color="#e5a15a"/><stop offset="1" stop-color="#c9602f"/></linearGradient><linearGradient id="crust" x2="0" y2="1"><stop stop-color="#b0a58f"/><stop offset="1" stop-color="#8b8068"/></linearGradient>'
# ---------- 6. Строение вулкана ----------
cone='M80 600 C200 590 330 520 440 420 C470 394 500 372 520 360 L560 360 C580 372 610 394 640 420 C750 520 880 590 1020 600 L1020 700 L80 700Z'
b=('<rect width="1200" height="760" fill="url(#sky)"/>'+title('Строение вулкана и опасности','Volcano anatomy and hazards')+
   '<path d="M0 600 H1200 V712 H0Z" fill="url(#crust)"/>'+
   '<path d="M0 600 C60 596 100 600 160 598 C400 580 480 420 520 362 L560 362 C600 420 700 580 1000 598 C1070 600 1140 596 1200 600V610H0Z" fill="url(#rock)"/>'+
   '<path d="M0 596 C100 600 300 586 400 540 C470 500 500 400 520 362 L560 362 C590 410 640 500 740 560 C860 596 1100 598 1200 592 L1200 604 L0 604Z" fill="url(#grass)" opacity=".55"/>'+
   '<path d="M520 362 L560 362 C556 380 552 400 553 430 L553 600 C553 640 560 680 545 700 L535 700 C520 680 527 640 527 600 L527 430 C528 400 524 380 520 362Z" fill="#d6552b"/>'+
   '<path d="M527 470 C440 500 400 520 360 560" stroke="#d6552b" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>'+
   '<ellipse cx="540" cy="700" rx="150" ry="36" fill="#d6552b"/><ellipse cx="540" cy="700" rx="150" ry="36" fill="none" stroke="#a63a1b" stroke-width="3"/>'+
   '<path d="M500 360 C470 300 430 250 470 200 C500 160 560 150 600 110 C640 150 700 190 690 240 C680 290 620 330 590 360Z" fill="#8d9296" opacity=".75"/>'+
   '<path d="M520 362 C470 376 440 400 400 450 C380 474 350 500 320 540" fill="none" stroke="#e86a2a" stroke-width="12" stroke-linecap="round"/>'+
   '<path d="M575 372 C640 420 680 470 760 540 L780 560" fill="none" stroke="#7a5a48" stroke-width="22" stroke-linecap="round" opacity=".8"/>'+
   '<path d="M880 598 C940 590 1000 596 1100 590" stroke="#6f94ad" stroke-width="12" fill="none" stroke-linecap="round"/>'+
   tree(160,598,.9)+tree(215,596,.8)+tree(1100,590,.8)+tree(1150,592,.7)+
   ln(540,170,610,230)+lab(790,120,'Пеплопад','Ash fall',190)+ln(690,150,640,200)+
   lab(380,320,'Кратер','Crater',150)+ln(440,366,520,362)+
   lab(900,360,'Жерло','Conduit',150)+ln(830,383,545,500)+
   lab(900,660,'Магматический очаг','Magma reservoir',260)+ln(770,683,690,700)+
   lab(180,430,'Лавовый поток','Lava flow',210)+ln(260,476,340,540)+
   lab(890,460,'Пирокластический поток','Pyroclastic density current',290)+ln(750,483,700,520)+
   lab(1080,500,'Лахар','Lahar',130)+ln(1080,546,1070,592),
   )
svg('03-7-A-volcano-anatomy-bilingual.svg','СТРОЕНИЕ ВУЛКАНА И ОПАСНОСТИ / VOLCANO ANATOMY AND HAZARDS','Разрез вулкана с магматическим очагом, жерлом, кратером, пеплопадом, лавовым и пирокластическим потоками и лахаром. / Volcano cross-section with magma reservoir, conduit, crater, ash fall, lava and pyroclastic flows, and a lahar.',b,SKY+GR+RK+MN,note='Лахары — водонасыщенные потоки вулканического материала; показанные зоны условны. / Lahars are water-rich flows of volcanic material; hazard zones are schematic.')

# ---------- 7. DEM / DSM / DTM ----------
def terrain(x,y,w,h,objs=''):
    return ('<clipPath id="t%d"><rect x="%d" y="%d" width="%d" height="%d" rx="14"/></clipPath><g clip-path="url(#t%d)"><rect x="%d" y="%d" width="%d" height="%d" fill="url(#sky)"/>'
            '<path d="M%d %d C%d %d %d %d %d %d S%d %d %d %d L%d %d L%d %d Z" fill="url(#grass)"/>'%(x,x,y,w,h,x,x,y,w,h,
              x,y+h-120,x+70,y+h-170,x+150,y+h-150,x+210,y+h-190,x+320,y+h-190,x+w,y+h-110,x+w,y+h,x,y+h)+objs+'</g>'
            '<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="none" stroke="#9fb3a5" stroke-width="2"/>'%(x,y,w,h))
def house(x,y): return '<rect x="%d" y="%d" width="46" height="34" fill="#c98f6b"/><path d="M%d %d l23 -20 l23 20z" fill="#a9573c"/>'%(x,y-34,x-4,y-34)
def contour(x,y,w,h,col='#2f5a8a'): 
    return '<path d="M%d %d C%d %d %d %d %d %d S%d %d %d %d" fill="none" stroke="%s" stroke-width="5" stroke-dasharray="1 0"/>'%(x,y+h-120,x+70,y+h-170,x+150,y+h-150,x+210,y+h-190,x+320,y+h-190,x+w,y+h-110,col)
cols=[40,420,800]; W=360; H=440; Y=100
names=[('DEM','Цифровая модель высот','Digital elevation model'),('DSM','Поверхность с объектами','Surface incl. buildings and vegetation'),('DTM','Голый рельеф','Bare-earth terrain')]
objs=['', tree(150+420,0,0)+'','']
def panel_obj(i):
    x=cols[i]; 
    if i==0: return contour(x,Y,W,H)
    if i==1: return contour(x,Y,W,H,'#b9503f')+house(x+70,Y+H-134+14)+house(x+260,Y+H-96)+tree(x+170,Y+H-168,1.1)+tree(x+225,Y+H-182,1.0)+tree(x+120,Y+H-170,.9)
    return contour(x,Y,W,H,'#2f5a8a')
b=title('DEM, DSM и DTM','DEM, DSM and DTM')
for i in range(3):
    b+=terrain(cols[i],Y,W,H)+panel_obj(i)+T(cols[i]+W/2,Y+H+32,names[i][0],24,'#1f3b31',True)+T(cols[i]+W/2,Y+H+56,names[i][1],16,'#23332c')+T(cols[i]+W/2,Y+H+76,names[i][2],13,'#52625a')
b+=T(600,682,'Термины DEM/DTM различаются между организациями; всегда проверяйте определение, разрешение, точность, дату и вертикальную систему отсчёта.',13,'#52625a')+T(600,700,'DEM/DTM terminology varies by provider; check definition, resolution, accuracy, date and vertical datum.',13,'#52625a')
svg('04-14-B-dem-dsm-dtm-bilingual.svg','DEM, DSM И DTM / DEM, DSM AND DTM','Сравнение цифровой модели высот, модели поверхности с объектами и модели рельефа без зданий и растительности. / Comparison of an elevation model, a surface model including objects, and a bare-earth terrain model with buildings and vegetation removed.',b,SKY+GR+RK,note='Учебная схема, не реальные данные высот / Teaching schematic, not actual elevation data')

# ---------- 8. Цикл суперконтинента ----------
def sp(i,ru,en,inner):
    x=40+(i%3)*380; y=90+(i//3)*330
    return ('<g transform="translate(%d %d)"><rect width="360" height="300" rx="16" fill="#fffdf6" stroke="#b9c7bc"/><clipPath id="sc%d"><rect width="360" height="230" rx="16"/></clipPath>'
            '<g clip-path="url(#sc%d)"><rect width="360" height="230" fill="url(#sky)"/>%s</g>%s%s</g>')%(x,y,i,i,inner,T(180,256,'%d. %s'%(i+1,ru),18,'#1f3b31',True),T(180,278,en,14,'#52625a'))
mant='<rect y="150" width="360" height="90" fill="url(#mantle)"/>'
def cont(x1,x2,top=110): return '<path d="M%d %d L%d %d L%d 168 L%d 168Z" fill="url(#crust)"/><path d="M%d %d L%d %d L%d %d L%d %d Z" fill="#7aa35f" opacity=".8"/>'%(x1,top,x2,top,x2-10,x1+10,x1,top,x2,top,x2,top+10,x1,top+10)
p0=mant+cont(40,320)+'<path d="M180 110 L168 168 L192 168Z" fill="#d6552b"/><path d="M150 100 l-24 0 M210 100 l24 0" stroke="#b9503f" stroke-width="4" marker-end="url(#ah)"/>'
p1=mant+'<rect y="120" width="360" height="48" fill="url(#water)"/>'+cont(10,130)+cont(230,350)+'<path d="M160 160 L180 130 L200 160Z" fill="#8c7f6c"/>'
p2=mant+'<rect y="120" width="360" height="48" fill="url(#water)"/>'+cont(190,350)+'<path d="M20 160 C100 160 160 168 200 210 L230 240 L20 240Z" fill="url(#crust)" opacity=".95"/>'+'<path d="M200 110 L212 70 L224 110Z" fill="#8c7f6c"/><path d="M212 70 L218 84 L206 84Z" fill="#fff"/><path d="M80 150 L170 190" stroke="#b9503f" stroke-width="4" marker-end="url(#ah)"/>'
p3=mant+cont(10,170)+cont(190,350)+'<path d="M170 110 L178 90 L186 110Z" fill="#8c7f6c"/><path d="M110 100 l40 0 M250 100 l-40 0" stroke="#b9503f" stroke-width="4" marker-end="url(#ah)"/>'
p4=mant+cont(10,350)+'<path d="M90 110 L130 40 L160 80 L190 20 L230 90 L260 50 L290 110Z" fill="#9a8f7a"/><path d="M190 20 L200 38 L180 38Z M130 40 L138 54 L122 54Z" fill="#fff"/>'
b=title('Цикл суперконтинента','Supercontinent cycle')
stg=[('Рифтинг','Rifting',p0),('Океан','Ocean opens',p1),('Субдукция','Subduction',p2),('Столкновение','Collision',p3),('Горообразование','Mountains',p4)]
b+=''.join(sp(i,*stg[i]) for i in range(5))
b+=('<g transform="translate(800 420)"><rect width="360" height="300" rx="16" fill="#eef4ee" stroke="#b9c7bc"/>'+T(180,120,'Цикл может повториться',20,'#1f3b31',True)+T(180,146,'The cycle may begin again',15,'#52625a')+T(180,190,'Сборка суперконтинента',16,'#23332c')+T(180,210,'Supercontinent assembly',13,'#52625a')+'</g>')
svg('03-10-A-supercontinent-cycle-bilingual.svg','ЦИКЛ СУПЕРКОНТИНЕНТА / SUPERCONTINENT CYCLE','Упрощённый цикл: рифтинг, раскрытие океана, субдукция, столкновение континентов и горообразование; после объединения континентов цикл может повториться. / Simplified cycle: rifting, ocean opening, subduction, continental collision and mountain building; after the continents merge the cycle may repeat.',b,SKY+GR+RK+MN+WT+AH,note='Схема концептуальная: суперконтинентальные циклы длятся сотни миллионов лет. / Conceptual diagram: supercontinent cycles last hundreds of millions of years.')

# ---------- 9. Горный ландшафт ----------
mt=('M0 640 L0 600 C80 590 150 560 230 500 C290 455 330 400 380 330 C410 290 440 250 470 230 L500 262 C520 290 545 330 560 332 '
    'C590 336 610 300 640 290 C660 284 690 310 720 360 C780 450 860 560 960 600 C1040 628 1120 600 1200 610 L1200 640Z')
b=('<rect width="1200" height="760" fill="url(#sky)"/>'+title('Анатомия горного ландшафта','Anatomy of a mountain landscape')+
   '<path d="%s" fill="url(#rock)"/>'%mt+
   '<path d="M0 640 L0 600 C80 590 150 560 230 500 C260 560 330 600 420 620 L640 640Z" fill="url(#grass)" opacity=".8"/>'+
   '<path d="M960 600 C1040 628 1120 600 1200 610 L1200 640 L900 640Z" fill="url(#grass)"/>'+
   '<path d="M470 230 L452 264 L470 258 L488 270Z" fill="#fff"/><path d="M640 290 L628 308 L646 302 L656 312Z" fill="#fff" opacity=".9"/>'+
   '<path d="M0 640H1200" stroke="#7a8a80" stroke-width="2" stroke-dasharray="7 6"/>'+
   '<path d="M600 232V640" stroke="#b9503f" stroke-width="3" stroke-dasharray="8 6"/>'+
   tree(130,598,.9)+tree(190,584,.8)+tree(1010,606,.8)+tree(1090,604,.8)+
   ln(470,150,470,230)+lab(470,104,'Вершина','Summit',190)+
   ln(560,230,560,332)+lab(640,184,'Перевал','Pass',160)+ln(640,230,560,330)+
   ln(275,423,340,392)+lab(190,400,'Гребень','Ridge',170)+
   ln(870,403,790,452)+lab(950,380,'Склон','Slope',160)+
   ln(300,662,300,620)+lab(300,662,'Долина','Valley',180)+
   ln(1010,662,990,606)+lab(1040,662,'Подножие','Mountain foot',200)+
   lab(760,520,'Относительное превышение','Local relief',270)+ln(625,543,604,520))
svg('04-4-A-mountain-landscape-bilingual.svg','АНАТОМИЯ ГОРНОГО ЛАНДШАФТА / ANATOMY OF A MOUNTAIN LANDSCAPE','Двуязычный профиль горного ландшафта с вершиной, гребнем, перевалом, склоном, долиной, подножием и относительным превышением. / Bilingual mountain profile showing summit, ridge, pass, slope, valley, mountain foot and local relief.',b,SKY+GR+RK,note='Условный профиль: формы и их взаимное положение схематизированы; высоты не заданы. / Conceptual profile: landforms and their relationships are schematic; no elevations are specified.')

# ---------- 10. Глубинная циркуляция ----------
AH2='<marker id="ah2" markerUnits="userSpaceOnUse" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="30" markerHeight="30" orient="auto"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker>'
OC='<linearGradient id="oc" x2="0" y2="1"><stop stop-color="#bfe3ee"/><stop offset=".5" stop-color="#5fa6c4"/><stop offset="1" stop-color="#1f4f78"/></linearGradient>'
def arr(d,col,w=12): return '<path d="%s" fill="none" stroke="%s" stroke-width="12" stroke-linecap="round" marker-end="url(#ah2)"/>'%(d,col)
b=('<rect width="1200" height="760" fill="url(#sky)"/>'+title('Глубинная океаническая циркуляция','Deep-ocean circulation')+
   '<rect x="60" y="150" width="1080" height="500" rx="22" fill="url(#oc)"/>'+
   '<path d="M60 150 H1140" stroke="#2f7ca0" stroke-width="4"/>'+
   '<path d="M930 150 L960 112 L990 150Z M1000 150 L1040 100 L1085 150Z" fill="#f2f9fc" stroke="#cfe6ee" stroke-width="2"/>'+
   arr('M150 205 C400 175 700 175 930 215','#e0643a',16)+
   arr('M1060 230 C1100 300 1100 380 1060 450','#e8f4fa',14)+
   arr('M1040 520 C800 580 450 590 190 540','#cfe8f4',14)+
   arr('M130 520 C100 440 100 330 140 250','#e8f4fa',14)+
   lab(240,118,'Низкие широты','Lower latitudes',230)+lab(1010,118,'Высокие широты','High latitudes',230)+
   lab(520,118,'Поверхность океана','Ocean surface',230)+
   lab(520,255,'Тёплая поверхностная вода','Warm surface water — transports heat poleward',380)+
   lab(800,118,'Морской лёд','Sea ice',150)+
   lab(820,330,'Соль остаётся в воде при образовании льда','Salt remains in seawater as sea ice forms',380)+
   lab(950,455,'Охлаждение','Cooling',160)+lab(950,540,'Рост плотности','Increasing density',190)+
   lab(260,380,'Апвеллинг и перемешивание','Upwelling and mixing',270)+
   lab(620,630,'Холодная плотная глубинная вода','Cold, dense deep water — spreads and mixes',400))
svg('06-7-A-deep-ocean-circulation-schematic-bilingual.svg','ГЛУБИННАЯ ОКЕАНИЧЕСКАЯ ЦИРКУЛЯЦИЯ / DEEP-OCEAN CIRCULATION','Концептуальная схема: тёплая поверхностная вода идёт к высоким широтам, охлаждается и уплотняется, опускается и возвращается глубинным потоком; апвеллинг замыкает цикл. / Conceptual diagram: warm surface water flows poleward, cools and densifies, sinks and returns as deep flow; upwelling completes the loop.',b,SKY+OC+AH2,note='Упрощение: реальные пути глубинных вод разветвлены. / Simplification: real deep-water pathways branch and mix in different regions.')

# ---------- 11-13. Схемы из diagrams/ (перенос в конце) ----------
import re as _re, shutil as _sh, os as _os
def _old(name):
    t=open('../../geography/assets/diagrams/'+name,encoding='utf-8').read()
    d=_re.search(r'<desc id="desc">([^<]*)',t).group(1)
    return d
def _mv(name): _sh.move('../../geography/assets/'+name,'../../geography/assets/diagrams/'+name)

# Высотные пояса
n='19-C-altitudinal-climate-profile-bilingual.svg'; D=_old(n)
bands=[('Долина','Valley: dry / warm','#efdcb4'),('Горные леса и степи','Montane forest / steppe','#cfe0b9'),('Субальпийский пояс','Subalpine belt','#b9d8c0'),('Альпийский пояс','Alpine belt','#c9dbe6'),('Нивальный','Nival / glacier','#e8eef5')]
mtn='M40 640 C200 600 300 500 420 400 C500 330 560 260 600 220 C640 260 700 330 780 400 C900 500 1000 600 1160 640 L1160 680 L40 680Z'
b='<rect width="1200" height="720" fill="url(#sky)"/>'+title('Высотная климатическая поясность','Altitudinal climate belts')
b+='<path d="%s" fill="url(#rock)"/>'%mtn
b+='<path d="M420 400 C500 330 560 260 600 220 C640 260 700 330 780 400 C700 380 640 330 600 300 C560 330 480 390 420 400Z" fill="url(#grass)" opacity=".7"/>'
b+='<path d="M600 220 C570 260 540 290 520 310 C560 300 590 296 600 290 C612 296 650 300 690 312 C660 290 630 260 600 220Z" fill="#fff"/>'
for i,(ru,en,c) in enumerate(bands):
    x=40+i*232; b+=('<rect x="%d" y="110" width="212" height="64" rx="14" fill="%s" stroke="#9fb3a5"/>'%(x,c)+T(x+106,140,ru,16,'#1f3b31',True)+T(x+106,160,en,13,'#52625a'))
anch=[(140,620),(330,470),(480,355),(600,262),(600,226)]
for i,(ax,ay) in enumerate(anch): b+='<path d="M%d 174 L%d %d" stroke="#6b7c72" stroke-width="2" stroke-dasharray="5 5"/><circle cx="%d" cy="%d" r="5" fill="#2f4f40"/>'%(146+i*232,ax,ay,ax,ay)
b+='<path d="M120 270 C320 300 520 380 760 470 S1000 560 1090 580" fill="none" stroke="#b9503f" stroke-width="5" stroke-dasharray="10 8" stroke-linecap="round"/>'
b+=lab(900,380,'Температура обычно снижается с высотой','Temperature generally decreases with elevation',380)
svg(n,'ВЫСОТНАЯ КЛИМАТИЧЕСКАЯ ПОЯСНОСТЬ / ALTITUDINAL CLIMATE BELTS',D,b,SKY+GR+RK,note='Схема не задаёт фиксированные высотные границы: они меняются по региону, экспозиции и влажности. / No fixed elevation limits are implied; belts vary by region, aspect and moisture.'); _mv(n)

# GLOF
n='20-F-glof-risk-pathway-bilingual.svg'; D=_old(n)
b='<rect width="1200" height="720" fill="url(#sky)"/>'+title('Прорыв ледникового озера: путь риска','Glacial-lake outburst: risk pathway')
for i,(ru,en) in enumerate([('Опасность','Dam failure and flood wave'),('Путь потока','Valley and channel'),('Экспозиция и уязвимость','Exposure and vulnerability')]):
    x=40+i*390; b+=lab(x+185,66,ru,['Hazard: ','Flow path: ',''][i]+en,340)
b+='<path d="M40 640 L40 330 C120 290 200 230 300 200 C360 180 400 190 440 230 C520 300 600 400 700 470 C820 540 960 560 1160 600 L1160 680 L40 680Z" fill="url(#rock)"/>'
b+='<path d="M180 330 C220 280 300 250 380 250 C430 250 450 270 460 290 L400 330 C330 360 230 360 180 330Z" fill="url(#water)" stroke="#2f7ca0" stroke-width="3"/>'
b+='<path d="M440 262 L470 250 L520 300 L496 316Z" fill="#8c7f6c"/>'
b+='<path d="M480 300 C560 360 640 440 760 500 C860 550 960 570 1100 596" fill="none" stroke="#3f8fc0" stroke-width="12" stroke-linecap="round" opacity=".8" stroke-dasharray="2 16"/>'
b+='<path d="M880 590 C940 540 1040 540 1120 590Z" fill="#d9b97a"/>'
b+=house(990,598)+house(1060,604)+tree(900,590,.8)
b+=lab(320,150,'Озеро','Lake',140)+ln(320,196,320,300)+lab(560,220,'Моренная плотина','Moraine dam',230)+ln(540,262,490,294)
b+=lab(800,420,'Возможная волна','Potential flood wave',250)+ln(800,466,760,500)
b+=lab(960,500,'Поселения и дороги ниже по течению','Downstream settlements and roads',380)+ln(1010,546,1020,566)
svg(n,'ПРОРЫВ ЛЕДНИКОВОГО ОЗЕРА: ПУТЬ РИСКА / GLACIAL-LAKE OUTBURST: RISK PATHWAY',D,b,SKY+GR+RK+WT+AH,note='Для оценки конкретного озера нужны обследование плотины, моделирование потока и данные об объектах. / A specific assessment requires dam surveys, flow modelling and asset data.'); _mv(n)

# Водный баланс
n='20-H-catchment-water-balance-bilingual.svg'; D=_old(n)
b='<rect width="1200" height="700" fill="url(#sky)"/>'+title('Водный баланс водосбора','Catchment water balance')
b+='<path d="M60 600 L60 470 C140 400 230 330 300 330 C360 330 400 380 450 380 C520 380 580 290 660 270 C740 250 800 330 880 390 C960 450 1040 470 1140 480 L1140 640 L60 640Z" fill="url(#rock)"/>'
b+='<path d="M60 470 C140 400 230 330 300 330 C360 330 400 380 450 380 C520 380 580 290 660 270 C740 250 800 330 880 390 C960 450 1040 470 1140 480 L1140 640 L60 640Z" fill="url(#grass)" opacity=".5"/>'
b+='<path d="M600 290 C630 270 690 270 720 290 C700 300 640 300 600 290Z" fill="#fff"/>'
b+=arr('M420 200 L430 330','#3b82a0')+arr('M240 360 C220 300 220 250 250 190','#6aa36f')+arr('M820 420 C900 470 1000 500 1120 500','#3f8fc0')+arr('M760 520 C860 560 1000 570 1120 570','#6f94ad')
b+=lab(520,170,'Осадки','Precipitation (P)',220)+lab(250,140,'Эвапотранспирация','Evapotranspiration (ET)',270)
b+=lab(960,440,'Поверхностный сток','Surface runoff',230)+lab(940,625,'Подземный сток','Groundwater runoff',230)
b+=lab(500,500,'Запасы','Snow • glacier • soil • lake',250)+lab(250,660,'P = ET + Q + ΔS','',250)
svg(n,'ВОДНЫЙ БАЛАНС ВОДОСБОРА / CATCHMENT WATER BALANCE',D,b,SKY+GR+RK+WT+AH2,note='Упрощённая модель закрытого бассейна; водозаборы и переброски требуют дополнительных членов. / Simplified closed-catchment model; abstractions need extra terms.'); _mv(n)

# ---------- 14. Парниковый эффект ----------
n='13-A-greenhouse-effect-bilingual.svg'; D=_old(n)
b='<rect width="1200" height="760" fill="url(#sky)"/>'+title('Естественный и усиленный парниковый эффект','Natural and enhanced greenhouse effect')
b+='<rect x="60" y="110" width="1080" height="300" rx="22" fill="#d9ecf5" opacity=".9"/><path d="M60 250 C260 220 400 280 600 250 S940 220 1140 255 L1140 340 C940 310 800 370 600 340 S260 310 60 345Z" fill="#c9d3dd" opacity=".75"/>'
b+='<path d="M60 560 C300 540 520 580 760 556 S1010 540 1140 560 L1140 640 L60 640Z" fill="url(#rock)"/><path d="M60 560 C300 540 520 580 760 556 S1010 540 1140 560 L1140 590 L60 590Z" fill="url(#grass)"/>'
b+='<circle cx="150" cy="160" r="46" fill="#f6c84a"/>'+''.join('<path d="M%d %d l%d %d" stroke="#f6c84a" stroke-width="5" stroke-linecap="round"/>'%(150+int(62*math.cos(a)),160+int(62*math.sin(a)),int(18*math.cos(a)),int(18*math.sin(a))) for a in [i*math.pi/6 for i in range(12)])
b+=arr('M210 200 L420 520','#f2a33a')+arr('M560 540 L560 300','#c0503b')+arr('M600 270 L760 130','#c0503b')+arr('M600 300 C700 340 760 400 800 520','#e08a2f')
b+=lab(150,255,'Солнце','Sun',140)+lab(330,330,'Коротковолновое','Shortwave',230)+lab(600,150,'Атмосфера','Atmosphere',200)
b+=lab(930,130,'Часть уходит в космос','Some escapes to space',280)+lab(686,468,'Длинноволновое тепло вверх','Longwave heat upward',230)+lab(960,360,'Часть переизлучается вниз','Part re-emitted downward',300)
b+=lab(930,235,'Парниковые газы','H₂O, CO₂, CH₄, N₂O …',260)+lab(600,598,'Земная поверхность поглощает энергию','Earth\'s surface absorbs energy',420)
b+=T(600,676,'Рост концентрации парниковых газов меняет энергетический баланс; тепло не «запирается» полностью.',16,'#1f3b31',True)+T(600,698,'Higher greenhouse-gas concentrations alter the energy balance; heat is not completely “trapped”.',14,'#52625a')
svg(n,'ЕСТЕСТВЕННЫЙ И УСИЛЕННЫЙ ПАРНИКОВЫЙ ЭФФЕКТ / NATURAL AND ENHANCED GREENHOUSE EFFECT',D,b,SKY+GR+RK+AH2,note='Парниковые газы распределены в атмосфере, а не образуют отдельный слой. / Greenhouse gases are mixed through the atmosphere, not a separate layer.'); _mv(n)

# ---------- 15. Сезонная циркуляция ----------
n='19-F-seasonal-circulation-central-asia-bilingual.svg'
D=_re.search(r'<desc id="d">([^<]*)',open('../../geography/assets/diagrams/'+n,encoding='utf-8').read()).group(1)
def panel(x,ru,en,sub_ru,sub_en,fl_ru,fl_en,bot_ru,bot_en,cold):
    o=('<g transform="translate(%d 90)"><rect width="560" height="560" rx="20" fill="#fffdf6" stroke="#b9c7bc"/>'%x+
       '<clipPath id="pc%d"><rect x="14" y="120" width="532" height="330" rx="14"/></clipPath><g clip-path="url(#pc%d)">'%(x,x)+
       '<rect x="14" y="120" width="532" height="330" fill="%s"/>'%('#cfe3ee' if cold else '#f4e4c4')+
       '<path d="M14 450 L14 380 C100 370 170 300 240 250 C270 228 290 214 310 200 C340 220 380 280 450 350 C490 388 520 396 546 400 L546 450Z" fill="url(#rock)"/>'+
       ('<path d="M280 222 L310 200 L340 222 C320 232 300 232 280 222Z" fill="#fff"/>' if cold else '')+
       '</g>')
    if cold:
        o+=arr('M40 200 C130 170 200 230 290 190 C360 160 420 180 500 150','#3b82a0')+arr('M40 270 C120 250 190 300 250 270','#6fa6c4')
        o+='<path d="M250 340 C262 300 276 280 290 262" fill="none" stroke="#b9503f" stroke-width="5" stroke-dasharray="1 9" stroke-linecap="round"/>'
    else:
        o+='<circle cx="470" cy="165" r="34" fill="#f6c84a"/>'
        o+=arr('M500 260 C420 290 360 250 300 290','#d9822b')+'<path d="M200 330 C190 290 200 260 230 240 C250 225 240 205 220 200" fill="none" stroke="#c0503b" stroke-width="6" stroke-dasharray="2 10" stroke-linecap="round"/>'
    o+=T(280,48,ru,24,'#1f3b31',True)+T(280,72,en,15,'#52625a')+T(280,102,sub_ru,13,'#23332c')+T(280,118,sub_en,12,'#52625a')
    o+=T(280,478,fl_ru,15,'#1f3b31',True)+T(280,496,fl_en,13,'#52625a')+T(280,524,bot_ru,14,'#1f3b31',True)+T(280,543,bot_en,12,'#52625a')
    return o+'</g>'
b='<rect width="1200" height="760" fill="url(#sky)"/>'+title('Сезонная атмосферная циркуляция','Seasonal atmospheric circulation')
b=b.replace('width="1200"','width="1200"')
b+=panel(20,'Холодный сезон','Cold season','Ноябрь–март: западный перенос и циклоны','Nov–Mar: westerlies and cyclones','Влага с Атлантики и Средиземноморья','Moisture from Atlantic and Mediterranean','Орографический подъём на западных склонах','Orographic uplift on windward slopes',True)
b+=panel(620,'Тёплый сезон','Warm season','Апрель–октябрь: континентальный прогрев','Apr–Oct: continental heating','Антициклональные условия и северные вторжения','Anticyclonic conditions and northerly intrusions','Локальная конвекция зависит от рельефа и влаги','Local convection depends on terrain and moisture',False)
svg(n,'СЕЗОННАЯ АТМОСФЕРНАЯ ЦИРКУЛЯЦИЯ / SEASONAL ATMOSPHERIC CIRCULATION',D,b,SKY+RK+AH2,note='Упрощённая региональная модель: потоки меняются по месяцам, высоте и району; не прогноз. / Simplified regional model: flows vary by month, elevation and locality; not a forecast.'); _mv(n)
