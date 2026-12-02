#!/usr/bin/env python3
"""Физика: замена иностранных фото кыргызстанскими и добавление новых (02.12.2026)."""
import os, re, html
from PIL import Image
from urllib.parse import quote
ROOT='/home/claude/atlas-of-knowledge/physics/'
E_=lambda s: html.escape(s, quote=False)
# (src, mode, chapter, old_slug|None, slug, ru, en, nr, ne, author, lic, commons file)
D=[
('ph2_0','replace',30,'mirror-lake','kyrgyz-lake-reflection','Озеро-зеркало в Кыргызстане','A mirror-like lake in Kyrgyzstan','Гладкая вода даёт чёткое отражение: угол падения равен углу отражения','Calm water gives a sharp reflection: the angle of incidence equals the angle of reflection','Peretz Partensky','CC BY-SA 2.0','Bizarre Colors and Reflections (3968054461).jpg'),
('ph2_3','replace',47,'substation','karakol-substation','Трансформаторная подстанция в Караколе','A transformer substation in Karakol','Трансформаторы меняют напряжение переменного тока','Transformers change the voltage of alternating current','Nikolai Bulykin','CC BY-SA 4.0','Каракол, улица Гагарина, подстанция.jpg'),
('ph2_2','add',40,None,'mailuu-suu-tailings','Хвостохранилища в Майлуу-Суу','Uranium tailings at Mailuu-Suu','Наследие добычи урана: радиоактивные отвалы контролируют и укрепляют','A legacy of uranium mining: radioactive tailings are monitored and secured','IAEA Imagebank','CC BY-SA 2.0','Uranium Tailing Sites (04710132) (4770415439).jpg'),
('ph2_4','add',24,None,'kurpsai-dam','Курпсайская ГЭС','Kurpsai Hydropower Station','Плотина ниже Токтогульского водохранилища: падающая вода вращает турбины генераторов','The dam below the Toktogul Reservoir: falling water spins the generator turbines','Firespeaker','CC BY-SA 3.0','Kurpsai Dam GES.jpg'),
('ph3_0','add',43,None,'milky-way-son-kol','Млечный Путь над Сон-Колем','The Milky Way above Song-Kul','Тёмное небо высокогорья: невооружённым глазом видна наша Галактика','The dark high-mountain sky: our Galaxy is visible to the naked eye','Benjamin Goetzinger','CC BY-SA 4.0','Milky way, Lake Son Kol, Kyrgyzstan.jpg'),
('ph3_1','add',11,None,'inylchek-merzbacher','Ледник Иныльчек и озеро Мерцбахера','Inylchek Glacier and Lake Merzbacher','Лёд тает и вновь замерзает: фазовые переходы воды в горах; озеро периодически прорывается','Ice melts and refreezes: phase changes of water in the mountains; the lake bursts out periodically','Julia Neelmeijer','CC BY-SA 3.0 DE','Merzbacher Lake after Outburst.jpg'),
]
reg=[]
for src,mode,ch,old,slug,ru,en,nr,ne,au,lic,fn in D:
    im=Image.open(f'/mnt/user-data/uploads/Downloads/atlas_{src}.img').convert('RGB'); im.thumbnail((1400,1400))
    out=ROOT+f'images/photos/{slug}.jpg'
    for q in (82,76,70,64,58):
        im.save(out,quality=q,optimize=True,progressive=True)
        if os.path.getsize(out)<=320000: break
    w,h=im.size
    url='https://commons.wikimedia.org/wiki/'+quote('File:'+fn.replace(' ','_'),safe=":_(),.-!'")
    c=(f'<figure class="sp-card"><img src="../images/photos/{slug}.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E_(ru)} / {E_(en)}"><figcaption>'
       f'<b><span data-l="ru">{E_(ru)}</span><span data-l="en">{E_(en)}</span></b><small>'
       f'<span data-l="ru">{E_(nr)} · Фото: {E_(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span>'
       f'<span data-l="en">{E_(ne)} · Photo: {E_(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span></small></figcaption></figure>')
    import glob
    p=glob.glob(ROOT+f'chapters/{ch:02d}-*.html')[0]; t=open(p,encoding='utf-8').read()
    if slug in t: print('уже',slug); continue
    if mode=='replace':
        t2,n=re.subn(r'<figure class="sp-card"><img src="\.\./images/photos/'+old+r'\.jpg".*?</figure>',lambda m:c,t,count=1,flags=re.S)
        assert n==1,(ch,old); 
        os.remove(ROOT+f'images/photos/{old}.jpg')
    else:
        k=t.index('class="sp-gallery"'); e=t.index('</div></section>',k)
        t2=t[:e]+c+t[e:]
    open(p,'w',encoding='utf-8').write(t2)
    reg.append((old,f'| {ch} | `physics/images/photos/{slug}.jpg` | {en} | {au} | {lic} | {url} |'))
r=open(ROOT+'IMAGE_SOURCES.md',encoding='utf-8').read().split('\n')
for old,_ in reg:
    if old: r=[l for l in r if f'/{old}.jpg`' not in l]
open(ROOT+'IMAGE_SOURCES.md','w',encoding='utf-8').write('\n'.join(r).rstrip('\n')+'\n\n## Кыргызстанские фото физики (02.12.2026)\nЗамены иностранных кадров (озеро-зеркало, подстанция) и добавления. Все лицензии проверены через API Commons.\n\n| Глава | Файл | Что | Автор | Лицензия | Источник |\n|---|---|---|---|---|---|\n'+'\n'.join(x for _,x in reg)+'\n')
print(len(reg))
