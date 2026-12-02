#!/usr/bin/env python3
"""Замена фото видов на кыргызстанские кадры iNaturalist под CC BY-NC (02.12.2026, правила: SOURCES_AND_IMAGES.md)."""
import re,os,html
from PIL import Image
R='/home/claude/atlas-of-knowledge/biology/'
SRC='/mnt/user-data/uploads/Downloads/atlas_inat7_%s.img'
# key, chapter, старый slug, новый slug, ru, en, latin, место ru, место en, автор, obs, лицензия
D=[
('argali','fauna-kyrgyzstan','ovis-ammon','ovis-ammon','Архар','Argali','Ovis ammon','Джеты-Огуз, Кыргызстан','Jeti-Oguz, Kyrgyzstan','nicehelix',285056546,'CC BY-NC 4.0'),
('snowcock','fauna-kyrgyzstan','tetraogallus-himalayensis','tetraogallus-himalayensis','Гималайский улар','Himalayan snowcock','Tetraogallus himalayensis','Ноокатский район, Кыргызстан','Nookat district, Kyrgyzstan','opisska',74408741,'CC BY 4.0'),
('juniper','flora-kyrgyzstan','juniperus-seravschanica','juniperus-seravschanica','Арча зеравшанская','Zeravshan juniper','Juniperus seravschanica','Калдай, Кыргызстан','Kalday, Kyrgyzstan','kocar',370406521,'CC BY-NC 4.0'),
('lynx','fauna-kyrgyzstan','lynx-lynx','lynx-lynx','Рысь','Eurasian lynx','Lynx lynx','Джеты-Огуз, Кыргызстан (кадр фотоловушки)','Jeti-Oguz, Kyrgyzstan (camera-trap frame)','andrey19780619',263053291,'CC BY-NC 4.0'),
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
    nc_ru=' (только некоммерческое использование)' if 'NC' in lic else '';nc_en=' (non-commercial use only)' if 'NC' in lic else '';w,h=im.size;url=f'https://www.inaturalist.org/observations/{obs}'
    card=(f'<figure class="sp-card"><img src="../images/species/{new}.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E_(ru)} ({lat}) / {E_(en)}"><figcaption><b><span class="ru">{E_(ru)}</span><span class="en">{E_(en)}</span></b> <i class="latin">{lat}</i><small>'
      f'<span class="ru">Снято: {pr} · Фото: {au}, {lic}{nc_ru}, <a href="{url}" target="_blank" rel="noopener">iNaturalist</a></span>'
      f'<span class="en">Photographed in {pe} · Photo: {au}, {lic}{nc_en}, <a href="{url}" target="_blank" rel="noopener">iNaturalist</a></span></small></figcaption></figure>')
    f=R+f'chapters/{ch}.html';t=open(f,encoding='utf-8').read()
    ext='svg' if key=='marmot' else 'jpg'
    pat=re.compile(r'<figure class="sp-card"><img src="\.\./images/species/'+old+r'\.'+ext+r'".*?</figure>',re.S)
    t2,n=pat.subn(lambda m:card,t,count=1)
    if n!=1: print('карточка не найдена',key);continue
    open(f,'w',encoding='utf-8').write(t2)
    reg.append(f'| `biology/images/species/{new}.jpg` | {en}{' (NC)' if 'NC' in lic else ''} | {au} | {lic} | {url} |')
    print('ok',key,os.path.getsize(out)//1024,'КБ')
if reg:
    open(R+'IMAGE_SOURCES.md','a',encoding='utf-8').write('\n\n## Ещё кыргызстанские фото iNaturalist (02.12.2026; CC BY-NC — только некоммерческое использование; убрать, если Атлас станет коммерческим)\n\n| Файл | Что | Автор (iNaturalist) | Лицензия | Источник |\n|---|---|---|---|---|\n'+'\n'.join(reg)+'\n')
