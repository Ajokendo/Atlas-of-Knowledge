# -*- coding: utf-8 -*-
"""Обложка биологии, птицы, панорама фауны и пищевая сеть — на настоящих фото."""
import re
from photo_lib import *
REPO='/home/claude/atlas-of-knowledge/'
SRC=open(REPO+'biology/IMAGE_SOURCES.md',encoding='utf-8').read()
SP,PH='images/species/','images/photos/'
def cr(rel):
    m=re.search(r'\| `biology/%s` \|[^|]*\| ([^|]*) \| ([^|]*) \|'%re.escape(rel),SRC)
    return '%s, %s'%(m.group(1).strip().split(' / ')[0].split(' (')[0],m.group(2).strip().replace(' (NC)','')) if m else '?'
OUT=REPO+'biology/images/generated/'
def finish(name,W,H,title,desc,parts,credits,extra=''):
    lines=head(W,H+44,title,desc,extra)+parts
    n=len(credits); half=(n+1)//2
    for i,c in enumerate([credits[:half],credits[half:]]):
        if c: lines.append(T(W/2,H+17+i*16,'Фото: '+'; '.join(c),11,'muted',anchor='middle'))
    lines.append('</svg>'); open(OUT+name,'w',encoding='utf-8').write('\n'.join(lines)); print(name,sum(map(len,lines))//1024,'KB')
def label(x,y,w,ru,en,fs=17):
    return ('<rect x="%g" y="%g" width="%g" height="46" rx="9" fill="#fffdf6" opacity=".93"/>'%(x,y,w)
            +T(x+w/2,y+20,ru,fs,'ink',True,'middle')+T(x+w/2,y+38,en,fs-4,'muted',False,'middle'))
def tile(rel,x,y,w,h,ru,en,focus=(.5,.5),fs=17):
    return photo(rel,x,y,w,h,14,focus)+label(x+10,y+h-56,w-20,ru,en,fs)

# 1. Обложка
W,H=1600,900
p=[T(40,62,'От молекулы до биосферы',40,'ink',True),T(42,92,'From molecule to biosphere · Кыргызстан',20,'muted')]
c1,c2,c3=(40,120,740,340),(800,120,370,340),(1190,120,370,340)
p+=[tile(PH+'ecology-issyk-kul.jpg',40,110,740,350,'Озеро и берег · экосистема','Lake and shore · ecosystem'),
    tile(SP+'tulipa-kolpakowskiana.jpg',800,110,360,350,'Растение','Plant',(.5,.4)),
    tile(SP+'marmota-caudata.jpg',1180,110,380,350,'Животное','Animal',(.5,.35)),
    tile(PH+'cell-onion-cells.jpg',40,480,360,380,'Клетки','Cells'),
    tile(PH+'genetics-karyotype.jpg',420,480,360,380,'Хромосомы · ДНК','Chromosomes · DNA'),
    tile(SP+'picea-schrenkiana.jpg',800,480,360,380,'Горный лес','Mountain forest',(.5,.5)),
    tile(SP+'capra-sibirica.jpg',1180,480,380,380,'Сибирский горный козёл','Siberian ibex',(.5,.4))]
finish('biology-cover.svg',W,H,'От молекулы до биосферы / From molecule to biosphere',
 'Фотомозаика: озеро Иссык-Куль, тюльпан, сурок, клетки лука, хромосомы человека, еловый лес и сибирский горный козёл — от клетки до экосистемы. / Photo mosaic from cells and chromosomes to a lake, forest and wild animals of Kyrgyzstan.',p,
 [x for x in ['озеро — '+cr(PH+'ecology-issyk-kul.jpg'),'тюльпан — '+cr(SP+'tulipa-kolpakowskiana.jpg'),'сурок — '+cr(SP+'marmota-caudata.jpg'),'клетки — '+cr(PH+'cell-onion-cells.jpg'),'хромосомы — '+cr(PH+'genetics-karyotype.jpg'),'ель — '+cr(SP+'picea-schrenkiana.jpg'),'козёл — '+cr(SP+'capra-sibirica.jpg')]])

# 2. Птицы
W,H=1200,640
cards=[(SP+'aquila-chrysaetos.jpg','Беркут · скалы','Golden eagle · cliffs',(.5,.4),'беркут'),
       (SP+'tetraogallus-himalayensis.jpg','Улар · высокогорье','Himalayan snowcock · alpine',(.5,.5),'улар'),
       (SP+'tadorna-ferruginea.jpg','Огарь · озеро','Ruddy shelduck · lake shore',(.5,.5),'огарь')]
p=[T(40,48,'Птицы трёх местообитаний',28,'ink',True),T(42,74,'Three bird habitats · три разных места, не одна территория / three separate places',16,'muted')]
for i,(rel,ru,en,f,_) in enumerate(cards): p.append(tile(rel,40+i*380,100,360,480,ru,en,f,17))
finish('fauna-birds-habitats.svg',W,H,'Птицы Кыргызстана: горные, высокогорные и озёрные местообитания / Birds of Kyrgyzstan: mountain, alpine and lake habitats',
 'Три фото: беркут у скал, гималайский улар на высокогорном склоне и огарь на озере. Это три разных местообитания. / Three photos: golden eagle, Himalayan snowcock and ruddy shelduck — three distinct habitats.',p,[c[4]+' — '+cr(c[0]) for c in cards])

# 3. Панорама высотных поясов фауны
W,H=1200,640
cards=[(SP+'tadorna-ferruginea.jpg','Долины и поймы','Valleys and floodplains',(.5,.5),'огарь'),
       (SP+'cervus-canadensis.jpg','Лесные склоны','Forested slopes',(.5,.5),'марал'),
       (SP+'marmota-caudata.jpg','Горные луга','Mountain meadows',(.5,.35),'сурок'),
       (SP+'capra-sibirica.jpg','Скалы и осыпи','Cliffs and scree',(.5,.4),'горный козёл')]
p=[T(40,48,'Местообитания Кыргызстана: от долин к скалам',28,'ink',True),T(42,74,'Habitats of Kyrgyzstan · altitudinal belts · примеры, не ареалы и не перепись / examples, not ranges or a census',15,'muted')]
for i,(rel,ru,en,f,_) in enumerate(cards): p.append(tile(rel,40+i*285,100,270,480,ru,en,f,16))
finish('fauna-habitats.svg',W,H,'Высотные местообитания и фауна Кыргызстана / Altitudinal habitats and fauna of Kyrgyzstan',
 'Четыре фото-примера по высоте: огарь у воды в долине, марал на лесном склоне, сурок на горном лугу и сибирский горный козёл на скалах. Это примеры, а не ареалы видов или перепись. / Four example photos by altitude: ruddy shelduck, maral, marmot and Siberian ibex; examples only, not ranges or a census.',p,[c[4]+' — '+cr(c[0]) for c in cards])

# 4. Пищевая сеть
W,H=1200,745
def node(x,y,rel,ru,en,focus=(.5,.5)):
    return ('<rect x="%g" y="%g" width="250" height="150" rx="14" fill="#fffdf6" stroke="%s" stroke-width="2"/>'%(x,y,GRN)
            +circle_photo(rel,x+62,y+75,48,focus)+T(x+124,y+68,ru,18,'ink',True)+T(x+124,y+90,en,13,'muted'))
pos={'plant':(60,80),'insect':(470,56),'bird':(900,56),'herb':(60,330),'pred':(900,330),'fungi':(470,520)}
def arrow(x1,y1,x2,y2,dash=False):
    return '<path d="M%g %gL%g %g" stroke="#557c58" stroke-width="4" fill="none" %s marker-end="url(#ah)"/>'%(x1,y1,x2,y2,'stroke-dasharray="9 7"' if dash else '')
p=['<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L10 5L0 10z" fill="#557c58"/></marker></defs>',
   T(40,34,'Пищевая сеть горного луга · Mountain meadow food web',24,'ink',True),
   arrow(310,140,468,126),arrow(185,230,185,328),arrow(720,131,898,131),arrow(1025,206,1025,328),
   arrow(720,186,920,328),arrow(310,405,898,405),arrow(185,480,468,560,True),arrow(1025,480,722,560,True),
   '<path d="M470 640Q15 650 38 160" stroke="#557c58" stroke-width="4" fill="none" stroke-dasharray="9 7" marker-end="url(#ah)"/>',
   node(*pos['plant'],SP+'clematis-songorica.jpg','Растения','Producers'),
   node(*pos['insect'],PH+'zoology-honeybee.jpg','Насекомые','Herbivorous insects'),
   node(*pos['bird'],SP+'tadorna-ferruginea.jpg','Птицы','Birds (example)'),
   node(*pos['herb'],SP+'capra-sibirica.jpg','Травоядные','Grazing animals',(.5,.4)),
   node(*pos['pred'],SP+'aquila-chrysaetos.jpg','Хищники','Predators (example)',(.5,.4)),
   node(*pos['fungi'],PH+'systematics-amanita.jpg','Грибы и бактерии','Decomposers'),
   T(40,722,'Стрелки идут от пищи к тому, кто её съедает. Пунктир — разложение и возвращение веществ. Показаны основные типы связей, а не полный список видов.',14,'muted'),
   T(40,738,'Arrows point from food to consumer. Dashed arrows: decomposition and recycling of nutrients. Main types of links, not a complete species list.',14,'muted')]
finish('ecology-web.svg',W,H+17,'Mountain meadow food web / Пищевая сеть горного луга',
 'A generalized food web with photo examples. Green plants feed herbivorous insects and grazing mammals; insects and small herbivores feed birds and predators; dead matter is decomposed by fungi and bacteria and nutrients return to plants. Arrows point from food to consumer. / Обобщённая пищевая сеть с фото-примерами: растения → насекомые и травоядные → птицы и хищники; разложение возвращает вещества растениям.',p,
 [n+' — '+cr(r) for n,r in [('ломонос',SP+'clematis-songorica.jpg'),('пчела',PH+'zoology-honeybee.jpg'),('огарь',SP+'tadorna-ferruginea.jpg'),('козёл',SP+'capra-sibirica.jpg'),('беркут',SP+'aquila-chrysaetos.jpg'),('мухомор',PH+'systematics-amanita.jpg')]])
