# -*- coding: utf-8 -*-
"""Ещё фото в главы 9, 10, 14 географии (02.12.2026). Источник: /mnt/user-data/uploads/Downloads/atlas_gx_<k>.img. Идемпотентно."""
import os,re,glob
from PIL import Image
from urllib.parse import quote
ROOT='/home/claude/atlas-of-knowledge/geography/';OUT=ROOT+'assets/photos/'
SRC='/mnt/user-data/uploads/Downloads/atlas_gx_%d.img'
# k, имя, глава, заголовок, ru, en, автор, лицензия, файл Commons
D=[
(1,'people-of-bishkek','09','## 9.2. ','Жители Бишкека на улице: численность и состав населения города меняются из-за притока людей из сёл.','People on a street in Bishkek: the size and make-up of the city’s population change as people move in from villages.','Davide Mauro','CC BY-SA 4.0','People of Bishkek 03.jpg'),
(2,'kyrgyz-family-sary-mogol','09','## 9.3. ','Кыргызская семья в селе Сары-Могол: в сельских семьях детей традиционно больше, чем в городских.','A Kyrgyz family in the village of Sary-Mogol: rural families traditionally have more children than urban ones.','Betta27','CC BY 3.0','Kyrgyz family Sary-Mogol.jpg'),
(0,'bishkek-monument','10','## 10.7. ','Бишкек — столица Кыргызстана: памятник и здания администрации в центре города.','Bishkek, the capital of Kyrgyzstan: a monument and government buildings in the city centre.','Ninara','CC BY 2.0','Bishkek, Kyrgyzstan (44662092801).jpg'),
(3,'jogorku-kenesh','10','## 10.2. ','Встреча с заместителем председателя Жогорку Кенеша (парламента Кыргызстана) — орган власти государства.','A meeting with the Deputy Speaker of the Jogorku Kenesh, Kyrgyzstan’s parliament — a state body of power.','OSCE Parliamentary Assembly','CC BY-SA 2.0','OSCE - Pia Kauma meeting with Deputy Speaker of the Jogorku Kenesh (Supreme Council) Zhamilya Isaeva and members of Parliament, Bishkek, 21 April 2022.jpg'),
(4,'gps-receiver','14','## 14.6. ','GPS-приёмник: определяет координаты по сигналам спутников — один из источников данных для ГИС.','A GPS receiver: it finds coordinates from satellite signals — one of the data sources for GIS.','David Monniaux','CC BY-SA 3.0','GPS P1150832.JPG'),
(5,'drone-survey','14','## 14.6. ','Беспилотник для аэросъёмки: снимки с воздуха дают данные для карт и моделей местности.','A survey drone: aerial images supply data for maps and terrain models.','Bureau of Land Management Oregon and Washington','Public domain','USGS Team Flies Drones for Oregon BLM Forestry Research (14757976186).jpg'),
(6,'total-station','14','## 14.6. ','Геодезист с тахеометром: прибор измеряет углы и расстояния для точного плана участка.','A surveyor with a total station: the instrument measures angles and distances for an accurate plan.','Indrajit Das','CC BY-SA 4.0','Surveying with total station 03.jpg'),
]
os.makedirs(OUT,exist_ok=True);reg=[]
for k,name,ch,head,ru,en,au,lic,fn in D:
    f=f'{ch}-{name}.jpg';dst=OUT+f
    if not os.path.exists(SRC%k) and not os.path.exists(dst): print('нет',k);continue
    if not os.path.exists(dst):
        im=Image.open(SRC%k).convert('RGB');im.thumbnail((1600,1200));q=82
        while True:
            im.save(dst,'JPEG',quality=q,optimize=True,progressive=True)
            if os.path.getsize(dst)<=380000 or q<=60:break
            q-=4
    page='https://commons.wikimedia.org/wiki/'+quote('File:'+fn.replace(' ','_'),safe=":_,.-!'").replace('(','%28').replace(')','%29')
    link=f'[Wikimedia Commons]({page})'
    cap=f'*{ru} Фото: {au}, {lic}, {link} / {en} Photo: {au}, {lic}, {link}.*'
    alt=f'{ru.split(":")[0].split(" — ")[0]} / {en.split(":")[0].split(" — ")[0]}'
    p=glob.glob(ROOT+f'chapters/{ch}-*.md')[0];lines=open(p,encoding='utf-8').read().split('\n')
    if any(f'photos/{f}' in l for l in lines):continue
    i=[i for i,l in enumerate(lines) if l.startswith(head)][0]
    lines[i+1:i+1]=['',f'![{alt}](../assets/photos/{f})','',cap]
    open(p,'w',encoding='utf-8').write('\n'.join(lines));reg.append(f'| `assets/photos/{f}` | [{fn}]({page}) | {au} | {lic} | — |')
if reg:
    open(ROOT+'IMAGE_SOURCES.md','a',encoding='utf-8').write('\n\n## Фото глав 9, 10, 14 (02.12.2026)\n\nWikimedia Commons, лицензия и автор — с карточки файла.\n\n| Файл в репозитории | Страница файла на Commons | Автор | Лицензия | Дата съёмки |\n|---|---|---|---|---|\n'+'\n'.join(reg)+'\n')
print(len(reg),'добавлено')
