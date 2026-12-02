# -*- coding: utf-8 -*-
"""Схема «Покровы тела и дыхание позвоночных» (biology/images/generated/zoology-anatomy.svg).
Чистые условные значки без рисунков животных: узор покрова + значок органа дыхания."""
import math
OUT = '/home/claude/atlas-of-knowledge/biology/images/generated/zoology-anatomy.svg'
W, H = 1200, 1040
CW, CH = 360, 410
INK, MUT, GRN, LN = '#202923', '#657267', '#557c58', '#405747'

def scales_fish(x, y, w, h):
    s = ''
    for r in range(5):
        for c in range(-1, 12):
            cx = x + c * 30 + (15 if r % 2 else 0); cy = y + 16 + r * 14
            s += '<path d="M%g %g a15 15 0 0 1 30 0 Z" fill="#d7e8eb" stroke="#557b82" stroke-width="1.6"/>' % (cx - 15, cy)
    return s
def skin_amph(x, y, w, h):
    s = '<rect x="%g" y="%g" width="%g" height="%g" fill="#dce8da"/>' % (x, y, w, h)
    for i in range(26):
        cx = x + 14 + (i * 37) % (w - 28); cy = y + 12 + (i * 23) % (h - 24)
        s += '<ellipse cx="%g" cy="%g" rx="4" ry="5" fill="#f4faf3" stroke="#557c58" stroke-width="1.2"/>' % (cx, cy)
    return s
def scales_rept(x, y, w, h):
    s = ''
    for r in range(-1, 6):
        for c in range(-1, 12):
            cx = x + c * 32 + (16 if r % 2 else 0); cy = y + r * 14
            s += '<polygon points="%g,%g %g,%g %g,%g %g,%g" fill="#ead9b8" stroke="#8d7752" stroke-width="1.6"/>' % (cx, cy - 15, cx + 16, cy, cx, cy + 15, cx - 16, cy)
    return s
def feathers(x, y, w, h):
    s = ''
    for r in range(3):
        for c in range(-1, 9):
            cx = x + c * 42 + (21 if r % 2 else 0); cy = y + 14 + r * 26
            s += '<g transform="translate(%g %g) rotate(-18)"><ellipse rx="9" ry="22" fill="#dce8da" stroke="#557c58" stroke-width="1.6"/><line y1="-22" y2="22" stroke="#405747" stroke-width="1.4"/></g>' % (cx, cy)
    return s
def hair(x, y, w, h):
    s = ''
    for i in range(0, int(w), 14):
        for r in range(3):
            xx = x + i + (4 if r % 2 else 0); yy = y + 10 + r * 22
            s += '<path d="M%g %g q4 -8 1 -18 M%g %g q4 6 2 14" fill="none" stroke="#8d6a43" stroke-width="2" stroke-linecap="round"/>' % (xx, yy + 8, xx + 3, yy + 8)
    return s

def lungs(cx, cy, alv=False, sacs=False):
    s = '<path d="M%g %g V%g M%g %g L%g %g M%g %g L%g %g" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (cx, cy - 26, cy - 8, cx, cy - 8, cx - 14, cy, cx, cy - 8, cx + 14, cy, LN)
    for d in (-16, 16):
        s += '<ellipse cx="%g" cy="%g" rx="11" ry="19" fill="#f6d9d4" stroke="#b6533f" stroke-width="2"/>' % (cx + d, cy + 6)
        if alv:
            for k in range(5):
                a = k * 1.3
                s += '<circle cx="%g" cy="%g" r="2.6" fill="#fff" stroke="#b6533f" stroke-width="1"/>' % (cx + d + 5 * math.cos(a), cy + 6 + 10 * math.sin(a) * (1 if k % 2 else -1) * 0.8)
    if sacs:
        for dx, dy in ((-24, 28), (0, 34), (24, 28)):
            s += '<circle cx="%g" cy="%g" r="7" fill="#d7e8eb" stroke="#557b82" stroke-width="1.6"/>' % (cx + dx, cy + dy)
    return s
def gills(cx, cy):
    s = ''
    for i in range(4):
        x = cx - 18 + i * 12
        s += '<path d="M%g %g q-9 16 0 36" fill="none" stroke="#b6533f" stroke-width="3.5" stroke-linecap="round"/>' % (x, cy - 18)
        for k in range(3):
            s += '<path d="M%g %g l-6 2" stroke="#b6533f" stroke-width="1.6"/>' % (x - 3, cy - 8 + k * 11)
    return s
def amph_resp(cx, cy):
    s = '<ellipse cx="%g" cy="%g" rx="9" ry="13" fill="#f6d9d4" stroke="#b6533f" stroke-width="2"/><ellipse cx="%g" cy="%g" rx="9" ry="13" fill="#f6d9d4" stroke="#b6533f" stroke-width="2"/>' % (cx - 13, cy - 6, cx + 13, cy - 6)
    s += '<path d="M%g %g H%g" stroke="#557c58" stroke-width="3" stroke-dasharray="3 4" stroke-linecap="round"/>' % (cx - 28, cy + 20, cx + 28)
    return s

CARDS = [
 ('Рыбы', 'Fish', scales_fish, ['Чешуя и слизь у многих видов'], ['Scales and mucus in many species'], gills, ['Обычно жабры'], ['Usually gills']),
 ('Земноводные', 'Amphibians', skin_amph, ['Тонкая влажная кожа'], ['Thin, moist skin'], amph_resp, ['Кожа и лёгкие у взрослых;', 'у личинок часто жабры'], ['Skin and lungs in adults;', 'many larvae have gills']),
 ('Пресмыкающиеся', 'Reptiles', scales_rept, ['Сухая кожа с роговыми чешуями'], ['Dry skin with keratinised scales'], lambda cx, cy: lungs(cx, cy), ['Лёгкие'], ['Lungs']),
 ('Птицы', 'Birds', feathers, ['Перья'], ['Feathers'], lambda cx, cy: lungs(cx, cy - 6, sacs=True), ['Лёгкие и воздушные', 'мешки'], ['Lungs and air sacs']),
 ('Млекопитающие', 'Mammals', hair, ['Волосы или шерсть у большинства'], ['Hair or fur in most'], lambda cx, cy: lungs(cx, cy, alv=True), ['Лёгкие с альвеолами'], ['Lungs with alveoli']),
]
POS = [(30, 130), (420, 130), (810, 130), (225, 565), (615, 565)]

o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-labelledby="title desc">' % (W, H),
 '<title id="title">Покровы тела и дыхание позвоночных / Vertebrate body coverings and respiration</title>',
 '<desc id="desc">Пять обобщённых сравнительных панелей: рыбы, земноводные, пресмыкающиеся, птицы и млекопитающие. Показаны типичные покровы и основные органы дыхания с оговорками об исключениях. Five generalized comparison panels for fish, amphibians, reptiles, birds and mammals, showing typical coverings and main respiratory organs with exceptions noted.</desc>',
 '<defs><style>.ink{fill:%s;font-family:Arial,sans-serif}.muted{fill:%s;font-family:Arial,sans-serif}</style>' % (INK, MUT)]
for i in range(5):
    o.append('<clipPath id="sw%d"><rect x="20" y="122" width="320" height="76" rx="10"/></clipPath>' % i)
o.append('</defs><rect width="%d" height="%d" fill="#f2f2ef"/>' % (W, H))
o.append('<text class="ink" x="600" y="52" text-anchor="middle" font-size="31" font-weight="bold">ПОКРОВЫ ТЕЛА И ДЫХАНИЕ ПОЗВОНОЧНЫХ</text>')
o.append('<text class="muted" x="600" y="84" text-anchor="middle" font-size="20">BODY COVERINGS AND RESPIRATION IN VERTEBRATES</text>')
o.append('<text class="muted" x="600" y="114" text-anchor="middle" font-size="17">Типичные признаки групп, а не универсальные правила / Typical group patterns, not universal rules</text>')
for i, ((ru, en, pat, cru, cen, icon, rru, ren), (px, py)) in enumerate(zip(CARDS, POS)):
    o.append('<g transform="translate(%d %d)">' % (px, py))
    o.append('<rect width="%d" height="%d" rx="18" fill="#fbfbfa" stroke="#d9ddd5" stroke-width="2"/>' % (CW, CH))
    o.append('<text class="ink" x="20" y="44" font-size="25" font-weight="bold">%s</text><text class="muted" x="20" y="68" font-size="17">%s</text>' % (ru, en))
    o.append('<text class="ink" x="20" y="108" font-size="17" font-weight="bold">Покров / Covering</text>')
    o.append('<g clip-path="url(#sw%d)">%s</g><rect x="20" y="122" width="320" height="76" rx="10" fill="none" stroke="%s" stroke-width="2"/>' % (i, pat(20, 122, 320, 76), GRN))
    for k, t in enumerate(cru): o.append('<text class="ink" x="20" y="%d" font-size="15">%s</text>' % (224 + 0, t))
    o.append('<text class="muted" x="20" y="244" font-size="14">%s</text>' % cen[0])
    o.append('<text class="ink" x="20" y="286" font-size="17" font-weight="bold">Дыхание / Respiration</text>')
    o.append(icon(62, 336))
    y0 = 322
    for t in rru: o.append('<text class="ink" x="118" y="%d" font-size="15">%s</text>' % (y0, t)); y0 += 18
    y0 += 6
    for t in ren: o.append('<text class="muted" x="118" y="%d" font-size="14">%s</text>' % (y0, t)); y0 += 18
    o.append('</g>')
o.append('<text class="muted" x="600" y="1016" text-anchor="middle" font-size="14">Внутри каждой группы есть исключения; схемы условны и не в масштабе. / Each group has exceptions; diagrams are simplified and not to scale.</text>')
o.append('</svg>')
open(OUT, 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('ok')
