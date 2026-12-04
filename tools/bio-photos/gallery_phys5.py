#!/usr/bin/env python3
"""Фотогалереи в главах физики (02.12.2026). Вход: /mnt/user-data/uploads/Downloads/atlas_ph_<k>.img (Commons)."""
import os, glob, html
from PIL import Image
from urllib.parse import quote
ROOT = '/home/claude/atlas-of-knowledge/physics/'
# k, глава, slug, ru, en, подпись ru, подпись en, автор, лицензия, файл на Commons
SRC = '/mnt/user-data/uploads/Downloads/atlas_ph5_%d.img'
D = [
(1,53,'car-lightning-faraday','Разряд молнии в автомобиль','A discharge hitting a car','Демонстрация клетки Фарадея: разряд высокого напряжения течёт по кузову, а человек внутри остаётся невредим','A Faraday-cage demonstration: a high-voltage discharge runs along the body while the person inside is unharmed','Sunzi safari','CC BY-SA 3.0','Lightning to a car.jpg'),
(3,54,'gargamelle-event','Трек частиц в пузырьковой камере Гаргамель','Particle tracks in the Gargamelle bubble chamber','Настоящие следы частиц: нейтрино, налетев на электрон, оставило один трек — первое подтверждение нейтральных токов слабого взаимодействия','Real particle tracks: a neutrino hit an electron leaving a single track — the first confirmation of weak neutral currents','CERN','CC BY 4.0','Leptonic event in Gargamelle bubble chamber.jpg'),
(4,54,'lhc-atlas-tunnel','Туннель Большого адронного коллайдера','A tunnel of the Large Hadron Collider','Ускоритель лежит в кольцевом туннеле длиной 27 км под границей Франции и Швейцарии; в нём протоны разгоняются до энергии 6,8 ТэВ','The accelerator sits in a 27 km ring tunnel beneath the French–Swiss border; protons there are accelerated to 6.8 TeV','SimonWaldherr','CC BY-SA 4.0','CERN LHC ATLAS Tunnel.jpg'),
]
CSS = ('<style>.sp-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}'
       '.sp-card{margin:0;background:#fff;border:1px solid #deded9;min-width:0}.sp-card img{display:block;width:100%;height:170px;object-fit:cover}'
       '.sp-card figcaption{padding:9px 11px 11px;font-size:12.5px;line-height:1.5;color:#57575a}.sp-card small{display:block;margin-top:4px;color:#66666b;font-size:11.5px}'
       '.sp-card a{color:#2f6f5d}</style>')
E_ = lambda s: html.escape(s, quote=False)
cards = {}; reg = []
os.makedirs(ROOT + 'images/photos', exist_ok=True)
for k, ch, slug, ru, en, nr, ne, au, lic, fn in D:
    p = SRC % k
    if not os.path.exists(p):
        print('нет файла', k, slug); continue
    im = Image.open(p).convert('RGB'); im.thumbnail((1400, 1400))
    out = ROOT + f'images/photos/{slug}.jpg'
    for q in (82, 76, 70, 64, 58):
        im.save(out, quality=q, optimize=True, progressive=True)
        if os.path.getsize(out) <= 320000: break
    w, h = im.size
    url = 'https://commons.wikimedia.org/wiki/' + quote('File:' + fn.replace(' ', '_'), safe=":_(),.-!'")
    c = (f'<figure class="sp-card"><img src="../images/photos/{slug}.jpg" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{E_(ru)} / {E_(en)}"><figcaption>'
         f'<b><span data-l="ru">{E_(ru)}</span><span data-l="en">{E_(en)}</span></b><small>'
         f'<span data-l="ru">{E_(nr)} · Фото: {E_(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span>'
         f'<span data-l="en">{E_(ne)} · Photo: {E_(au)}, {lic}, <a href="{url}" target="_blank" rel="noopener">Wikimedia Commons</a></span></small></figcaption></figure>')
    cards.setdefault(ch, []).append(c)
    reg.append(f'| {ch} | `physics/images/photos/{slug}.jpg` | {en} | {au} | {lic} | {url} |')
for ch, L in sorted(cards.items()):
    p = glob.glob(ROOT + f'chapters/{ch:02d}-*.html')[0]
    t = open(p, encoding='utf-8').read()
    if 'sp-gallery' in t: print('уже есть', ch); continue
    k = t.index('<section class="section" id="sources"')
    sec = (f'{CSS}<section class="section" id="photos"><h2><span data-l="ru">Фото</span><span data-l="en">Photos</span></h2>'
           f'<p><span data-l="ru">Настоящие фотографии из Wikimedia Commons: подпись называет автора и лицензию.</span><span data-l="en">Real photographs from Wikimedia Commons; each caption names the author and the licence.</span></p>'
           f'<div class="sp-gallery">{"".join(L)}</div></section>\n')
    open(p, 'w', encoding='utf-8').write(t[:k] + sec + t[k:]); print('галерея', ch, len(L))
if reg:
    open(ROOT + 'IMAGE_SOURCES.md', 'a', encoding='utf-8').write(
        '\n\n## Фото глав 53–54 физики (04.12.2026)\nWikimedia Commons, свободные лицензии; сжаты до ≤1400 px. Главы 53–54: иллюстрации явлений, кыргызстанских кадров с нужными свойствами не найдено.\n\n| Глава | Файл | Что | Автор | Лицензия | Источник |\n|---|---|---|---|---|---|\n' + '\n'.join(reg) + '\n')
