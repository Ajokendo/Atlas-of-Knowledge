# -*- coding: utf-8 -*-
"""Замена рисованных зверей в схемах местообитаний (fauna-*-habitats.svg) на настоящие фото.
Запускать на ИСХОДНЫХ версиях файлов (git show HEAD~N:...), поэтому правим копию из git."""
import re, subprocess, sys
from photo_lib import *
GEN = 'biology/images/generated/'
REPO = '/home/claude/atlas-of-knowledge/'
SP, GE = 'images/species/', '../geography/assets/photos/'
SRC = open(REPO + 'biology/IMAGE_SOURCES.md', encoding='utf-8').read()

def credit(rel):
    if rel.startswith(GE): return 'Snow Leopard Trust, CC BY 3.0'
    m = re.search(r'\| `biology/%s` \|[^|]*\| ([^|]*) \| ([^|]*) \|' % re.escape(rel), SRC)
    return '%s, %s' % (m.group(1).strip(), m.group(2).strip().replace(' (NC)', '')) if m else '?'

def orig(name):
    """исходный (рисованный) файл из первого коммита, где он ещё содержал зверей"""
    p = REPO + GEN + name + '.svg'
    s = open(p, encoding='utf-8').read()
    if '<image ' in s:   # уже патчили — берём версию из git
        s = subprocess.check_output(['git', 'show', 'a2b0a3c8:' + GEN + name + '.svg'], cwd=REPO).decode() if False else subprocess.check_output(['git', 'show', ORIG + ':' + GEN + name + '.svg'], cwd=REPO).decode()
    return s
ORIG = subprocess.check_output(['git', 'log', '--format=%H', '-n', '1', '--', GEN + 'zoology-anatomy.svg'], cwd=REPO).decode().split()[0]

def group_end(lines, i):
    d = 0
    for j in range(i, len(lines)):
        d += len(re.findall(r'<g[ >]', lines[j])) - lines[j].count('</g>')
        if d <= 0: return j
    raise ValueError(i)

GLOBAL={
 'fauna-naryn-highland-habitats':[('Снежный барс / Snow leopard · ','Архар / Argali · '),('Panthera uncia','Ovis ammon'),('высокогорные скалы со снежным барсом','высокогорные скалы с архаром'),('high rocky mountains and snow leopard','high rocky mountains and argali')],
 'fauna-osh-southern-habitats':[('>Снежный барс<','>Архар<'),('>Snow leopard<','>Argali<')],
 'fauna-talas-besh-tash':[('высокогорные скалы со снежным барсом и сибирским горным козлом','высокогорные скалы с сибирским горным козлом'),('alpine cliffs with snow leopard and Siberian ibex','alpine cliffs with Siberian ibex'),('Скалы · снежный барс · горный козёл','Скалы · горный козёл'),('Cliffs · snow leopard · Siberian ibex','Cliffs · Siberian ibex'),('с условным силуэтом рыбы','с фото форели'),('with a generic fish silhouette','with a trout photo'),('не единая фотография или карта','не карта'),('not one photograph or a distribution map','not a distribution map')],
 'fauna-mammals-habitat-reconstruction':[('Снежный барс показан на отдельном высокогорном скальном выступе','Сурок показан на лугу'),('A snow leopard on a separate high rocky ledge','A marmot on a meadow')],
 'fauna-issyk-habitats':[('Рыба озера · фото','Берег озера · фото'),('Lake fish · photo','Lake shore · photo')],
}
def patch(name, ops, labels=(), textfix=(), extra=0):
    s = subprocess.check_output(['git', 'show', ORIG + ':' + GEN + name + '.svg'], cwd=REPO).decode() if False else None
    s = subprocess.check_output(['git', 'show', 'HEAD:' + GEN + name + '.svg'], cwd=REPO).decode()
    if '<image ' in s: raise SystemExit(name + ': уже с фото')
    lines = s.split('\n'); used = []
    for kind, ln, rel, snip in sorted(ops, key=lambda o: -o[1]):
        i = ln - 1
        e = group_end(lines, i) if kind == 'group' else i
        lines[i:e + 1] = [snip]
        used.append(rel)
    s = '\n'.join(lines)
    for a, b in textfix:
        assert a in s, (name, a); s = s.replace(a, b)
    for a,b in GLOBAL.get(name,[]):
        assert a in s,(name,a); s=s.replace(a,b)
    m = re.search(r'viewBox="0 0 (\d+) (\d+)"', s); W, H = int(m.group(1)), int(m.group(2))
    s = s.replace(m.group(0), 'viewBox="0 0 %d %d"' % (W, H + 34), 1)
    s = re.sub(r'(<rect width="%d" height=")%d(")' % (W, H), r'\g<1>%d\2' % (H + 34), s, 1)
    cr = 'Фото: ' + '; '.join('%s — %s' % (lab, credit(rel)) for lab, rel in labels)
    # перенос на 2 строки
    parts = cr.split('; '); half = (len(parts) + 1) // 2
    l1, l2 = '; '.join(parts[:half]), '; '.join(parts[half:])
    t = '<text x="%d" y="%d" text-anchor="middle" font-family="Arial,sans-serif" font-size="11" fill="#45584f">%s</text>'
    add = t % (W // 2, H + 14, l1) + ('\n' + t % (W // 2, H + 28, l2) if l2 else '')
    s = s.replace('</svg>', add + '\n</svg>')
    open(REPO + GEN + name + '.svg', 'w', encoding='utf-8').write(s)
    print(name, 'ok', len(s) // 1024, 'KB')

def P(rel, x, y, w, h, focus=(0.5, 0.5), rx=14): return photo(rel, x, y, w, h, rx, focus)
def lab(cx, y, ru, en):
    w = 250
    return ('<rect x="%g" y="%g" width="%g" height="44" rx="10" fill="#fffdf3" opacity=".94"/>' % (cx - w / 2, y, w)
            + '<text x="%g" y="%g" text-anchor="middle" font-family="Arial,sans-serif" font-size="16" font-weight="700" fill="#233a32">%s</text>' % (cx, y + 19, ru)
            + '<text x="%g" y="%g" text-anchor="middle" font-family="Arial,sans-serif" font-size="13" fill="#455b55">%s</text>' % (cx, y + 37, en))

LEO, ARG, IBX, BEAR = GE + '21-snow-leopard-kg.jpg', SP + 'ovis-ammon.jpg', SP + 'capra-sibirica.jpg', SP + 'ursus-arctos-isabellinus.jpg'
MAR, MENZ, MARAL = SP + 'marmota-caudata.jpg', SP + 'marmota-menzbieri.jpg', SP + 'cervus-canadensis.jpg'
GOOSE, SHEL, GREBE, SNOW, EAGLE = SP + 'anser-indicus.jpg', SP + 'tadorna-ferruginea.jpg', SP + 'podiceps-cristatus.jpg', SP + 'tetraogallus-himalayensis.jpg', SP + 'aquila-chrysaetos.jpg'
WHITE, OSMAN, TROUT, SHORE = SP + 'coregonus-lavaretus.jpg', SP + 'schizothorax-intermedius.jpg', SP + 'salmo-trutta.jpg', 'images/photos/ecology-issyk-kul.jpg'
TOAD, AGAMA = SP + 'bufotes-viridis.jpg', 'images/photos/zoology-agama.jpg'

# Батken
patch('fauna-batken-dry-highland-habitats', [('group', 18, MAR, P(MAR, 14, 72, 340, 310))], [('сурок', MAR)])
# Джалал-Абад
patch('fauna-jalalabad-western-tien-shan', [('group', 34, MENZ, P(MENZ, 12, 10, 376, 405))], [('сурок Мензбира', MENZ)])
# Нарын
patch('fauna-naryn-highland-habitats', [('group', 23, MARAL, P(MARAL, 12, 12, 331, 415)), ('group', 32, ARG, P(ARG, 12, 12, 331, 415)), ('group', 40, GOOSE, P(GOOSE, 12, 12, 331, 415))],
      [('марал', MARAL), ('архар', ARG), ('водоплавающая птица (индийский гусь)', GOOSE)])
# Ош
patch('fauna-osh-southern-habitats', [('group', 17, BEAR, P(BEAR, 14, 52, 340, 395)), ('group', 30, ARG, P(ARG, 14, 52, 340, 395)), ('group', 42, IBX, P(IBX, 14, 52, 340, 395))],
      [('бурый медведь (Таджикистан)', BEAR), ('архар', ARG), ('горный козёл', IBX)])
# Талас
patch('fauna-talas-besh-tash', [('group', 50, OSMAN, P(TROUT, 14, 100, 340, 400)), ('group', 35, MARAL, P(MARAL, 14, 100, 340, 400)),
        ('group', 21, IBX, ''), ('group', 17, IBX, P(IBX, 14, 100, 340, 400))],
      [('горный козёл', IBX), ('марал', MARAL), ('форель (США)', TROUT)],
      [('Рыба показана условно, без видовой подписи', 'Фото форели (США); снято не в Беш-Таше'), ('Generic fish silhouette; no species label', 'Trout photo (USA); not taken in Besh-Tash')])
# Реконструкция млекопитающих
patch('fauna-mammals-habitat-reconstruction', [
    ('group', 50, IBX, circle_photo(IBX, 1010, 390, 105) + lab(1010, 505, 'Сибирский горный козёл', 'Siberian ibex')),
    ('group', 33, ARG, circle_photo(ARG, 640, 470, 105) + lab(640, 585, 'Архар', 'Argali')),
    ('group', 19, LEO, circle_photo(MAR, 235, 470, 105) + lab(235, 585, 'Сурок', 'Marmot'))],
    [('сурок', MAR), ('архар', ARG), ('горный козёл', IBX)])
# Земноводные и пресмыкающиеся
patch('fauna-herps-habitats', [('group', 40, AGAMA, P(AGAMA, 30, 110, 540, 500)), ('group', 29, TOAD, P(TOAD, 30, 110, 540, 500))] if False else
      [('lines', 40, AGAMA, P(AGAMA, 30, 110, 540, 500)), ('lines', 29, TOAD, P(TOAD, 30, 110, 540, 500))],
      [('зелёная жаба', TOAD), ('степная агама', AGAMA)])
# Иссык-Куль (3 панели)
patch('fauna-issyk-habitats', [('group', 20, SHORE, P(SHORE, 10, 10, 280, 405, (0.5,0.5))), ('group', 13, GREBE, P(GREBE, 10, 10, 580, 405))],
      [('чомга', GREBE), ('берег Иссык-Куля', SHORE)],
      [('условные силуэты', 'фото'), ('generic silhouettes', 'photo'), ('Условные силуэты рыб', 'Рыба озера · фото'), ('Generic fish · no taxa', 'Lake fish · photo')])
# Внутренние воды
patch('fauna-freshwater-habitats', [('lines', 30, SHORE, P(SHORE, 90, 380, 420, 250)), ('lines', 31, WHITE, ''), ('lines', 32, WHITE, ''),
        ('lines', 50, TROUT, P(TROUT, 90, 380, 420, 250)), ('lines', 51, OSMAN, '')],
      [('берег Иссык-Куля', SHORE), ('форель (США)', TROUT)])
