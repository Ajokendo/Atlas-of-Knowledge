#!/usr/bin/env python3
"""Замена фото видов на кыргызстанские кадры iNaturalist под CC BY-NC (02.12.2026, правила: SOURCES_AND_IMAGES.md)."""
import re,os,html
from PIL import Image
R='/home/claude/atlas-of-knowledge/biology/'
SRC='/mnt/user-data/uploads/Downloads/atlas_inat6_%s.img'
# key, chapter, старый slug, новый slug, ru, en, latin, место ru, место en, автор, obs, лицензия
D=[
('marmot','fauna-kyrgyzstan','marmota-menzbieri','marmota-menzbieri','Сурок Мензбира','Menzbier\'s marmot','Marmota menzbieri','Чаткальский хребет, Кыргызстан','Chatkal range, Kyrgyzstan','shakhzod1994 (Shakhzod Dekhkonov)',197297053,'CC BY-NC 4.0'),
('boar','fauna-kyrgyzstan','sus-scrofa','sus-scrofa','Кабан','Wild boar','Sus scrofa','Кемин, Кыргызстан','Kemin, Kyrgyzstan','m_fel',296505155,'CC BY-NC 4.0'),
('demoiselle','fauna-kyrgyzstan','anthropoides-virgo','anthropoides-virgo','Журавль-красавка','Demoiselle crane','Anthropoides virgo','Кыргызстан','Kyrgyzstan','tatiana_menshikova',137847414,'CC BY-NC 4.0'),
('crane','fauna-kyrgyzstan','grus-grus','grus-grus','Серый журавль','Common crane','Grus grus','Кыргызстан','Kyrgyzstan','tatiana_menshikova',137847392,'CC BY-NC 4.0'),
('ibis','fauna-kyrgyzstan','plegadis-falcinellus','plegadis-falcinellus','Каравайка','Glossy ibis','Plegadis falcinellus','Кыргызстан','Kyrgyzstan','tatiana_menshikova',137887511,'CC BY-NC 4.0'),
('toad','fauna-kyrgyzstan','bufotes-viridis','bufotes-viridis','Зелёная жаба','European green toad','Bufotes viridis','Джеты-Огуз, Кыргызстан','Jeti-Oguz, Kyrgyzstan','amarzee',396543229,'CC BY-NC 4.0'),
('vulture','fauna-kyrgyzstan','gyps-himalayensis','gyps-himalayensis','Гималайский гриф','Himalayan griffon','Gyps himalayensis','Кочкор, Кыргызстан','Kochkor, Kyrgyzstan','shukov',194415064,'CC BY-NC 4.0'),
('tulip','flora-kyrgyzstan','tulipa-kolpakowskiana','tulipa-kolpakowskiana','Тюльпан Колпаковского','Kolpakowsky\'s tulip','Tulipa kolpakowskiana','Бишкек, Кыргызстан','Bishkek, Kyrgyzstan','achertok',154120211,'CC BY-NC 4.0'),
('fritillaria','flora-kyrgyzstan','fritillaria-eduardii','fritillaria-eduardii','Рябчик Эдуарда','Eduard\'s fritillary','Fritillaria eduardii','Баткенский район, Кыргызстан','Batken district, Kyrgyzstan','rachel_v_murray',198077908,'CC BY-NC 4.0'),
('fir','flora-kyrgyzstan','abies-sibirica','abies-sibirica-semenovii','Пихта Семёнова','Semenov\'s fir','Abies sibirica subsp. semenovii','Таласский район, Кыргызстан','Talas district, Kyrgyzstan','padraicflood',135090408,'CC BY-NC-SA 4.0'),
]
E_=lambda s:html.escape(s,quote=False)
reg=[]
for key,ch,old,new,ru,en,lat,pr,pe,au,obs,lic in D:
    p=SRC%key
    if not os.path.exists(p): print('нет',key);continue
    im=Image.open(p).convert('RGB');im.thumbnail((1400,1400));out=R+f'images/species/{new}.jpg'
    for q in (82,76,70,64,58):
        im.save(out,quality=q,optimize=True,progressive=True)
        if os.path.getsize(out)<=320000:break
    w,h=im.size;url=f'https://www.inaturalist.org/observations/{obs}'
    card=(f'<figure class="sp-card"><img src="../images/species/{new}.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E_(ru)} ({lat}) / {E_(en)}"><figcaption><b><span class="ru">{E_(ru)}</span><span class="en">{E_(en)}</span></b> <i class="latin">{lat}</i><small>'
      f'<span class="ru">Снято: {pr} · Фото: {au}, {lic} (только некоммерческое использование), <a href="{url}" target="_blank" rel="noopener">iNaturalist</a></span>'
      f'<span class="en">Photographed in {pe} · Photo: {au}, {lic} (non-commercial use only), <a href="{url}" target="_blank" rel="noopener">iNaturalist</a></span></small></figcaption></figure>')
    f=R+f'chapters/{ch}.html';t=open(f,encoding='utf-8').read()
    ext='svg' if key=='marmot' else 'jpg'
    pat=re.compile(r'<figure class="sp-card"><img src="\.\./images/species/'+old+r'\.'+ext+r'".*?</figure>',re.S)
    t2,n=pat.subn(lambda m:card,t,count=1)
    if n!=1: print('карточка не найдена',key);continue
    open(f,'w',encoding='utf-8').write(t2)
    reg.append(f'| `biology/images/species/{new}.jpg` | {en} (NC) | {au} | {lic} | {url} |')
    print('ok',key,os.path.getsize(out)//1024,'КБ')
if reg:
    open(R+'IMAGE_SOURCES.md','a',encoding='utf-8').write('\n\n## Кыргызстанские фото под CC BY-NC (02.12.2026, только некоммерческое использование; убрать, если Атлас станет коммерческим)\n\n| Файл | Что | Автор (iNaturalist) | Лицензия | Источник |\n|---|---|---|---|---|\n'+'\n'.join(reg)+'\n')
