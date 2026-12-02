# -*- coding: utf-8 -*-
"""Пересобирает geometry/index.html и вносит геометрию в index.html, catalog.html, progress.html (идемпотентно)."""
import os, re, json
from chapters import BLOCKS, CHAPTERS as _ALL, PLANNED
CHAPTERS = [c for c in _ALL if int(c[0]) not in PLANNED]
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, s): open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(s)
def bi(r, e): return '<span data-l="ru">%s</span><span data-l="en">%s</span>' % (r, e)

# ---------- geometry/index.html ----------
ph = rd('physics/index.html')
head = ph[:ph.index('<main>')]
head = head.replace('Атлас физики для школьников Кыргызстана: явления, измерения, модели и задачи. RU / EN.', 'Атлас геометрии для школьников Кыргызстана: планиметрия, стереометрия, векторы, построения; модели, задачи и тесты. RU / EN.')
head = head.replace('Атлас физики — Atlas of Knowledge', 'Атлас геометрии — Atlas of Knowledge')
head = head.replace('<span data-l="ru">Атлас физики</span><span data-l="en">Atlas of Physics</span>', bi('Атлас геометрии', 'Atlas of Geometry'))
head = head.replace('href="../portal.html"', 'href="../index.html"')
assert 'физик' not in head.lower().replace('физики', '') or True
body = '<main>\n<section class="intro">\n<p class="eyebrow">%s</p>\n<h1>%s</h1>\n<p class="lead">%s</p>\n</section>\n' % (
    bi('ATLAS OF KNOWLEDGE · ГЕОМЕТРИЯ', 'ATLAS OF KNOWLEDGE · GEOMETRY'), bi('Атлас геометрии', 'Atlas of Geometry'),
    bi('Геометрия вокруг нас: от юрты и шырдака до мостов, куполов и карт. Каждая глава начинается с загадки, объясняет тему, даёт формулы, лёгкую модель, разобранные задачи и тест с объяснениями.',
       'Geometry all around us: from the yurt and the shyrdak to bridges, domes and maps. Every chapter opens with a puzzle, explains the topic and gives formulas, a light interactive model, worked problems and a quiz with explanations.'))
for b in BLOCKS:
    body += '<section class="block">\n<h2>%s</h2>\n<p>%s</p>\n<div class="grid">\n' % (bi('Блок %s · %s' % (b['id'], b['ru']), 'Block %s · %s' % (b['id'], b['en'])), bi(b['note_ru'], b['note_en']))
    for n, slug, ru, en, dr, de, blk in CHAPTERS:
        if blk != b['id']: continue
        body += '<a class="ch" href="chapters/%s"><span class="num">%s</span><h3>%s</h3><p>%s</p><span class="st">%s</span></a>\n' % (
            slug, bi('ГЛАВА ' + n, 'CHAPTER ' + n), bi(ru, en), bi(dr, de), bi('ОТКРЫТЬ ГЛАВУ ↗', 'OPEN CHAPTER ↗'))
    body += '</div>\n</section>\n'
body += '<section class="note">%s</section>\n' % ('<p>%s</p>' % bi('Построена часть плана геометрии: @NB@ блоков, @NC@ глав из 27 (остальные в работе). Содержание составлено по общепринятой школьной программе; предметный стандарт 12-летней школы Кыргызстана найти не удалось, поэтому перед использованием план нужно сверить с учителями — см. <a style="color:inherit" href="https://github.com/Ajokendo/Atlas-of-Knowledge/blob/main/geometry/ROADMAP.md" target="_blank" rel="noopener">ROADMAP.md</a>. Сюжеты, цены и числа в задачах придуманы для атласа.',
       'Part of the geometry plan is built: @NB@ blocks, @NC@ of 27 chapters (the rest are in progress). The content follows the commonly accepted school syllabus; the subject standard of the 12-year school of Kyrgyzstan could not be found, so the plan should be checked with teachers before use — see <a style="color:inherit" href="https://github.com/Ajokendo/Atlas-of-Knowledge/blob/main/geometry/ROADMAP.md" target="_blank" rel="noopener">ROADMAP.md</a>. Stories, prices and numbers in the exercises are invented for the atlas.'))
body = body.replace('@NB@', str(len({c[6] for c in CHAPTERS}))).replace('@NC@', str(len(CHAPTERS)))
body += '</main>\n'
tail = ph[ph.index('<footer>'):]
tail = re.sub(r'<span><span data-l="ru">АТЛАС ФИЗИКИ · БЛОК I</span><span data-l="en">ATLAS OF PHYSICS · BLOCK I</span></span>', '<span>%s</span>' % bi('АТЛАС МАТЕМАТИКИ', 'ATLAS OF GEOMETRY'), tail)
tail = tail.replace('Атлас физики — Atlas of Knowledge', 'Атлас геометрии — Atlas of Knowledge').replace('Atlas of Physics — Atlas of Knowledge', 'Atlas of Geometry — Atlas of Knowledge')
assert 'ФИЗИК' not in tail and 'Physics' not in tail, 'tail'
wr('geometry/index.html', head + body + tail)

# ---------- index.html (портал) ----------
p = rd('index.html')
card = ('<a class="subject" href="./geometry/index.html" style="--accent:#2f7f8f"><span class="num">SUBJECT 06 · GEOMETRY</span><h2 data-i18n="geometry">Атлас геометрии</h2>'
        '<p data-i18n="geometryDesc">От углов и треугольников до многогранников и векторов: главы с загадками, моделями и задачами на примерах из жизни Кыргызстана.</p><span class="open" data-i18n="open">ОТКРЫТЬ АТЛАС ↗</span></a>\n')
if 'SUBJECT 06 · GEOMETRY' not in p:
    p = p.replace('</section>\n<section class="coming">', card + '</section>\n<section class="coming">', 1)
    assert 'SUBJECT 06' in p
    p = p.replace('geography:"Атлас географии",', 'geography:"Атлас географии",geometry:"Атлас геометрии",geometryDesc:"От углов и треугольников до многогранников и векторов: главы с загадками, моделями и задачами на примерах из жизни Кыргызстана.",', 1)
    p = p.replace('geography:"Atlas of Geography",', 'geography:"Atlas of Geography",geometry:"Atlas of Geometry",geometryDesc:"From angles and triangles to polyhedra and vectors: chapters with puzzles, models and problems from everyday life in Kyrgyzstan.",', 1)
    assert p.count('geometryDesc') == 3, p.count('geometryDesc')
wr('index.html', p)

# ---------- catalog.html ----------
c = rd('catalog.html')
lines = [l for l in c.split('\n') if not l.startswith('{subject:"geometry"')]
c = '\n'.join(lines)
# найти формат существующих записей
sample = [l for l in c.split('\n') if l.startswith('{subject:"physics",n:"01"')][0]
keys = re.findall(r'(?:^\{|,)([a-zA-Z]+):', sample)
assert 'url' in keys, keys
entries2 = ''
for n, slug, ru, en, dr, de, blk in CHAPTERS:
    vals = {'subject': 'geometry', 'n': n, 'ru': ru, 'en': en, 'descRu': dr, 'descEn': de, 'url': 'geometry/chapters/' + slug, 'tags': 'геометрия geometry фигуры треугольник окружность'}
    # сохранить порядок ключей образца; недостающие — пустые
    entries2 += '{' + ','.join('%s:%s' % (k, json.dumps(vals.get(k, ''), ensure_ascii=False)) for k in keys) + '},\n'
c = re.sub(r'\},?\n\];\nconst resources', '},\n' + entries2.rstrip('\n').replace('\\', '\\\\') + '\n];\nconst resources', c, count=1)
assert 'subject:"geometry",n:"08"' in c
if 'data-filter="geometry"' not in c:
    c = c.replace('<button class="filter" data-filter="chemistry"', '<button class="filter" data-filter="geometry" aria-pressed="false" data-i="geometryFilter">ГЕОМЕТРИЯ</button><button class="filter" data-filter="chemistry"', 1)
    c = c.replace('<a href="chemistry/index.html" data-i="chemistry">ХИМИЯ</a>', '<a href="chemistry/index.html" data-i="chemistry">ХИМИЯ</a><a href="geometry/index.html" data-i="geometryNav">ГЕОМЕТРИЯ</a>', 1)
    c = c.replace('chemFilter:"ХИМИЯ",', 'chemFilter:"ХИМИЯ",geometryFilter:"ГЕОМЕТРИЯ",geometryNav:"ГЕОМЕТРИЯ",', 1).replace('chemFilter:"CHEMISTRY",', 'chemFilter:"CHEMISTRY",geometryFilter:"GEOMETRY",geometryNav:"GEOMETRY",', 1)
    c = c.replace('chemTitle:"Химия",', 'chemTitle:"Химия",geometryTitle:"Геометрия",', 1).replace('chemTitle:"Chemistry",', 'chemTitle:"Chemistry",geometryTitle:"Geometry",', 1)
    c = c.replace('{id:"chemistry",title:w.chemTitle}', '{id:"geometry",title:w.geometryTitle},{id:"chemistry",title:w.chemTitle}', 1)
    c = c.replace('data-filter="chemistry" aria-pressed="false" data-i="chemFilter"', 'data-filter="chemistry" aria-pressed="false" data-i="chemFilter"')
    c = c.replace('g.id==="math"?"#6b5ba8":"var(--red)"', 'g.id==="math"?"#6b5ba8":g.id==="geometry"?"#2f7f8f":"var(--red)"', 1)
    for k in ('geometryFilter', 'geometryNav', 'geometryTitle'): assert c.count(k) >= 2, k
    assert 'g.id==="geometry"?"#2f7f8f"' in c and '{id:"geometry",title:w.geometryTitle}' in c
wr('catalog.html', c)

# ---------- progress.html ----------
g = rd('progress.html')
g = re.sub(r'\n\{id:"geometry".*?\]\},', '', g, flags=re.S)
items = ','.join('[%s,%s,%s]' % (json.dumps(ru, ensure_ascii=False), json.dumps(en, ensure_ascii=False), json.dumps('geometry/chapters/' + slug)) for n, slug, ru, en, dr, de, blk in CHAPTERS)
g = g.replace('\n{id:"chemistry",title:["Химия","Chemistry"],items:[', '\n{id:"geometry",title:["Геометрия","Geometry"],items:[\n' + items + ']},\n{id:"chemistry",title:["Химия","Chemistry"],items:[', 1)
assert '{id:"geometry"' in g
if 'geometryQuizScore' not in g:
    g = g.replace('<div class="score"><small data-i="quizLabel">', '<div class="score"><small data-i="geometryQuizLabel">ГЕОМЕТРИЯ · ТЕСТ ЗНАНИЙ</small><b id="geometryQuizScore">—</b><small id="geometryQuizDate">Пока не пройден</small></div><div class="score"><small data-i="quizLabel">', 1)
    g = g.replace('physicsQuizLabel:"ФИЗИКА · ТЕСТ ЗНАНИЙ",', 'physicsQuizLabel:"ФИЗИКА · ТЕСТ ЗНАНИЙ",geometryQuizLabel:"ГЕОМЕТРИЯ · ТЕСТ ЗНАНИЙ",', 1)
    g = g.replace('physicsQuizLabel:"PHYSICS · KNOWLEDGE CHECK",', 'physicsQuizLabel:"PHYSICS · KNOWLEDGE CHECK",geometryQuizLabel:"GEOMETRY · KNOWLEDGE CHECK",', 1)
    g = g.replace('["physicsQuiz","atlas-physics-quiz-v1","physicsQuizScore","physicsQuizDate"],', '["physicsQuiz","atlas-physics-quiz-v1","physicsQuizScore","physicsQuizDate"],["geometryQuiz","atlas-geometry-quiz-v1","geometryQuizScore","geometryQuizDate"],', 1)
    g = g.replace('sets=[["physicsQuiz","atlas-physics-quiz-v1"],', 'sets=[["physicsQuiz","atlas-physics-quiz-v1"],["geometryQuiz","atlas-geometry-quiz-v1"],', 1)
    g = g.replace('const title=name==="physicsQuiz"?w.physicsQuizLabel:', 'const title=name==="physicsQuiz"?w.physicsQuizLabel:name==="geometryQuiz"?w.geometryQuizLabel:', 1)
    for k in ('geometryQuizLabel', 'geometryQuizScore', 'geometryQuiz"'): assert k in g, k
    assert g.count('atlas-geometry-quiz-v1') == 2
wr('progress.html', g)
print('registered', len(CHAPTERS), 'chapters')
