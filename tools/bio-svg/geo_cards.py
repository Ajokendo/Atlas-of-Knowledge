# -*- coding: utf-8 -*-
"""Схемы главы 4 географии: фото вместо рисованных значков."""
import photo_lib
photo_lib.ROOT='/home/claude/atlas-of-knowledge/geography/'
from photo_lib import *
def label(x,y,w,ru,en,fs=17):
    return ('<rect x="%g" y="%g" width="%g" height="46" rx="9" fill="#fffdf6" opacity=".93"/>'%(x,y,w)
            +T(x+w/2,y+20,ru,fs,'ink',True,'middle')+T(x+w/2,y+38,en,fs-4,'muted',False,'middle'))
OUT='/home/claude/atlas-of-knowledge/geography/assets/'
P='assets/photos/'
PK='photos/'
CR={'san':'San Andreas, Carrizo Plain — Bureau of Land Management (Commons)','etna':'Этна из космоса — NASA, общественное достояние','lena':'дельта Лены — Landsat, общественное достояние',
    'glen':'Глен-Ко, Шотландия — Brian Gratwicke, CC BY 2.0','sos':'Соссусфлей, Намибия — Winfried Bruenken, CC BY-SA 2.5','gc':'Гранд-Каньон — Mgimelfarb, CC0',
    'iny':'долина ледника, Хан-Тенгри — Maryliflower, CC BY-SA 4.0','merz':'озеро Мерцбахера с МКС — NASA, общественное достояние','nar':'река Нарын — Ninara, CC BY 2.0','hart':'складки, Хартленд — Herby, CC BY 2.5','kum':'рудник Кумтор — Michael Karavanov, CC BY-SA 3.0','terr':'террасы Лунцзи — Kurinurm, CC0','dam':'Токтогульская плотина — heinerbischkek, Copyrighted free use','tal':'река Талас — Thermokarst, общественное достояние','kt':'Хан-Тенгри с базового лагеря — Maryliflower, CC BY-SA 4.0','boom':'река Чу, Боомское ущелье — Vmenkov, CC BY-SA 3.0'}
OUTD='/home/claude/atlas-of-knowledge/geography/assets/diagrams/'
def cards(name,title,sub,items,desc,cols=None,h=430):
    n=len(items); cols=cols or n; cw=(1200-80-(cols-1)*20)//cols; rows=(n+cols-1)//cols
    H=100+rows*(h+20)+20
    p=[T(40,46,title,28,'ink',True),T(42,74,sub,15,'muted')]
    for i,(rel,ru,en,f,k) in enumerate(items):
        x=40+(i%cols)*(cw+20); y=96+(i//cols)*(h+20)
        p.append(photo(rel,x,y,cw,h,14,f)+label(x+10,y+h-56,cw-20,ru,en,16))
    lines=head(1200,H+36,title,desc)+p
    cs=[CR[i[4]] for i in items]; half=(len(cs)+1)//2
    for j,c in enumerate([cs[:half],cs[half:]]):
        if c: lines.append(T(600,H+8+j*15,'Фото: '+'; '.join(c),11,'muted',anchor='middle'))
    lines.append('</svg>'); open((OUTD if name.startswith('18-') else OUT)+name,'w',encoding='utf-8').write('\n'.join(lines)); print(name)
cards('04-3-A-landform-classification-bilingual.svg','Формы рельефа по происхождению','Landforms by origin · 5 примеров / 5 examples',
 [(P+'03-san-andreas.jpg','Тектонические','Tectonic · fault',(.5,.5),'san'),(P+'03-etna-iss.jpg','Вулканические','Volcanic · eruption',(.5,.5),'etna'),
  (P+'04-lena-delta.jpg','Речные','Fluvial · delta',(.5,.5),'lena'),(P+'04-u-valley-glencoe.jpg','Ледниковые','Glacial · U-valley',(.5,.5),'glen'),(P+'04-sossusvlei.jpg','Эоловые','Aeolian · dunes',(.5,.5),'sos')],
 'Пять фото-примеров форм рельефа: разлом Сан-Андреас, извержение Этны, дельта Лены, ледниковая долина и песчаные дюны. / Five photo examples: tectonic fault, volcanic eruption, river delta, glacial valley and sand dunes.',h=360,cols=5)
cards('04-2-A-endogenic-exogenic-bilingual.svg','Внутренние и внешние процессы','Endogenic and exogenic processes',
 [(P+'03-etna-iss.jpg','Внутренние: вулканизм, поднятие','Endogenic: volcanism, uplift',(.5,.5),'etna'),(P+'04-grand-canyon.jpg','Внешние: эрозия, перенос, отложение','Exogenic: erosion, transport, deposition',(.5,.5),'gc')],
 'Слева извержение вулкана Этна (внутренний процесс), справа Гранд-Каньон, вырезанный рекой (внешний процесс). / Left: Etna eruption (endogenic). Right: Grand Canyon carved by a river (exogenic).',h=430)
cards('04-6-A-river-landforms-bilingual.svg','Река и её формы рельефа','River landforms',
 [(P+'20-boom-gorge-chu.jpg','Ущелье · река Чу','Gorge · Chu River',(.5,.5),'boom'),(P+'20-naryn-river.jpg','Долина реки Нарын','Naryn River valley',(.5,.5),'nar'),(P+'04-lena-delta.jpg','Дельта с рукавами · Лена','Delta with distributaries · Lena',(.5,.5),'lena')],
 'Три фото: Боомское ущелье реки Чу, долина реки Нарын и дельта Лены со спутника. / Three photos: Chu gorge, Naryn valley and the Lena delta from space.',h=430)
cards('04-7-A-glacial-landforms-bilingual.svg','Ледниковые формы рельефа','Glacial landforms',
 [(P+'04-u-valley-glencoe.jpg','Троговая долина (U-образная)','U-shaped valley, Glen Coe',(.5,.5),'glen'),(P+'18-inylchek-valley.jpg','Долина ледника · Тянь-Шань','Glacier valley · Tien Shan',(.5,.5),'iny'),(P+'20-merzbacher-iss.jpg','Озеро Мерцбахера · с МКС','Lake Merzbacher · from ISS',(.5,.5),'merz')],
 'Три фото: ледниковая долина Глен-Ко, долина ледника в Тянь-Шане и озеро Мерцбахера со спутника. / Three photos: Glen Coe U-valley, a Tien Shan glacier valley and Lake Merzbacher from the ISS.',h=430)

cards('03-8-A-folds-faults-bilingual.svg','Складки и разломы','Folds and faults',
 [(P+'03-folds-hartland.jpg','Складки слоёв','Folded rock layers',(.5,.5),'hart'),(P+'03-san-andreas.jpg','Разлом Сан-Андреас (с воздуха)','San Andreas fault (aerial)',(.5,.5),'san')],
 'Два фото: изогнутые складками слои пород у мыса Хартленд и разлом Сан-Андреас с воздуха. / Two photos: folded rock layers at Hartland Point and the San Andreas fault from the air.',h=430)
cards('03-12-A-geological-hazards-bilingual.svg','Геологические опасности','Geological hazards',
 [(P+'03-san-andreas.jpg','Землетрясения возникают на разломах','Earthquakes occur on faults',(.5,.5),'san'),(P+'03-etna-iss.jpg','Извержение вулкана','Volcanic eruption',(.5,.5),'etna')],
 'Два фото: разлом, на котором возникают землетрясения, и извержение Этны из космоса. / Two photos: a fault where earthquakes occur and the Etna eruption from space.',h=430)
cards('04-8-A-aeolian-landforms-bilingual.svg','Эоловые формы: дюны','Aeolian landforms: dunes',
 [(P+'04-sossusvlei.jpg','Песчаные дюны · Соссусфлей, Намибия','Sand dunes · Sossusvlei, Namibia',(.5,.5),'sos')],
 'Фото песчаных дюн в пустыне Намиб, созданных ветром. / Photo of wind-built sand dunes in the Namib desert.',cols=1,h=520)
cards('04-15-A-human-modification-bilingual.svg','Изменение рельефа человеком','Human modification of relief',
 [(P+'25-kumtor.jpg','Карьер · рудник Кумтор','Open pit · Kumtor mine',(.5,.5),'kum'),(P+'11-rice-terraces.jpg','Террасирование склонов','Terraced slopes',(.5,.5),'terr'),(P+'25-toktogul-dam.jpg','Плотина · Токтогульская ГЭС','Dam · Toktogul HPP',(.5,.5),'dam')],
 'Три фото: карьер рудника Кумтор, террасы на склонах и плотина Токтогульской ГЭС. / Three photos: Kumtor open pit, terraced slopes and the Toktogul dam.',h=430)

cards('18-D-glacial-landforms-bilingual.svg','Ледниковые формы рельефа Тянь-Шаня','Glacial landforms of the Tien Shan',
 [(P+'18-inylchek-valley.jpg','Долина ледника Иныльчек','Inylchek glacier valley',(.5,.5),'iny'),(P+'20-merzbacher-iss.jpg','Озеро Мерцбахера · с МКС','Lake Merzbacher · from ISS',(.5,.5),'merz'),(P+'18-khan-tengri.jpg','Хан-Тенгри над ледником','Khan Tengri above the glacier',(.5,.5),'kt')],
 'Три фото Центрального Тянь-Шаня: долина ледника Иныльчек, озеро Мерцбахера со спутника и пик Хан-Тенгри. / Three photos of the Central Tien Shan: Inylchek glacier valley, Lake Merzbacher from space and Khan Tengri.',h=430)
cards('18-H-river-valley-landforms-bilingual.svg','Речные долины Кыргызстана','River valleys of Kyrgyzstan',
 [(P+'20-naryn-river.jpg','Долина реки Нарын','Naryn River valley',(.5,.5),'nar'),(P+'20-talas-river.jpg','Река Талас','Talas River',(.5,.5),'tal'),(P+'20-boom-gorge-chu.jpg','Боомское ущелье · Чу','Boom gorge · Chu River',(.5,.5),'boom')],
 'Три фото речных долин: Нарын, Талас и Боомское ущелье реки Чу. / Three river valley photos: Naryn, Talas and the Chu Boom gorge.',h=430)
