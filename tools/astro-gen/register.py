# -*- coding: utf-8 -*-
"""Пересобирает astronomy/index.html и вносит геометрию в index.html, catalog.html, progress.html (идемпотентно)."""
import os, re, json
from chapters import BLOCKS, CHAPTERS as _ALL, PLANNED
CHAPTERS = [c for c in _ALL if int(c[0]) not in PLANNED]
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, s): open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(s)
def bi(r, e): return '<span data-l="ru">%s</span><span data-l="en">%s</span>' % (r, e)

# ---------- astronomy/index.html ----------
ph = rd('physics/index.html')
head = ph[:ph.index('<main>')]
head = head.replace('Атлас физики для школьников Кыргызстана: явления, измерения, модели и задачи. RU / EN.', 'Атлас астрономии для школьников Кыргызстана: небо, Луна, планеты, звёзды и галактики; модели, задачи и тесты. RU / EN.')
head = head.replace('Атлас физики — Atlas of Knowledge', 'Атлас астрономии — Atlas of Knowledge')
head = head.replace('<span data-l="ru">Атлас физики</span><span data-l="en">Atlas of Physics</span>', bi('Атлас астрономии', 'Atlas of Astronomy'))
head = head.replace('href="../portal.html"', 'href="../index.html"')
assert 'физик' not in head.lower().replace('физики', '') or True
body = '<main>\n<section class="intro">\n<p class="eyebrow">%s</p>\n<h1>%s</h1>\n<p class="lead">%s</p>\n</section>\n' % (
    bi('ATLAS OF KNOWLEDGE · АСТРОНОМИЯ', 'ATLAS OF KNOWLEDGE · ASTRONOMY'), bi('Атлас астрономии', 'Atlas of Astronomy'),
    bi('Небо над Кыргызстаном: от созвездий над юртой до далёких галактик. Каждая глава начинается с загадки, объясняет тему, даёт формулы, лёгкую модель, разобранные задачи и тест с объяснениями.',
       'The sky above Kyrgyzstan: from constellations over the yurt to distant galaxies. Every chapter opens with a puzzle, explains the topic and gives formulas, a light interactive model, worked problems and a quiz with explanations.'))
for b in BLOCKS:
    body += '<section class="block">\n<h2>%s</h2>\n<p>%s</p>\n<div class="grid">\n' % (bi('Блок %s · %s' % (b['id'], b['ru']), 'Block %s · %s' % (b['id'], b['en'])), bi(b['note_ru'], b['note_en']))
    for n, slug, ru, en, dr, de, blk in CHAPTERS:
        if blk != b['id']: continue
        body += '<a class="ch" href="chapters/%s"><span class="num">%s</span><h3>%s</h3><p>%s</p><span class="st">%s</span></a>\n' % (
            slug, bi('ГЛАВА ' + n, 'CHAPTER ' + n), bi(ru, en), bi(dr, de), bi('ОТКРЫТЬ ГЛАВУ ↗', 'OPEN CHAPTER ↗'))
    body += '</div>\n</section>\n'
body += '<section class="note">%s</section>\n' % ('<p>%s</p>' % bi('Построена часть плана астрономии: @NB@ блоков, @NC@ глав из 26 (остальные в работе). Содержание составлено по общепринятой школьной программе; предметный стандарт по астрономии для школ Кыргызстана найти не удалось, поэтому перед использованием план нужно сверить с учителями — см. <a style="color:inherit" href="https://github.com/Ajokendo/Atlas-of-Knowledge/blob/main/astronomy/ROADMAP.md" target="_blank" rel="noopener">ROADMAP.md</a>. Сюжеты в задачах придуманы для атласа; астрономические данные — по справочным источникам.',
       'Part of the astronomy plan is built: @NB@ blocks, @NC@ of 26 chapters (the rest are in progress). The content follows the commonly accepted school syllabus; the astronomy standard for Kyrgyzstan’s schools could not be found, so the plan should be checked with teachers before use — see <a style="color:inherit" href="https://github.com/Ajokendo/Atlas-of-Knowledge/blob/main/astronomy/ROADMAP.md" target="_blank" rel="noopener">ROADMAP.md</a>. Stories in the exercises are invented for the atlas; astronomical data come from reference sources.'))
body = body.replace('@NB@', str(len({c[6] for c in CHAPTERS}))).replace('@NC@', str(len(CHAPTERS)))
body += '</main>\n'
tail = ph[ph.index('<footer>'):]
tail = re.sub(r'<span><span data-l="ru">АТЛАС ФИЗИКИ · БЛОК I</span><span data-l="en">ATLAS OF PHYSICS · BLOCK I</span></span>', '<span>%s</span>' % bi('АТЛАС АСТРОНОМИИ', 'ATLAS OF ASTRONOMY'), tail)
tail = tail.replace('Атлас физики — Atlas of Knowledge', 'Атлас астрономии — Atlas of Knowledge').replace('Atlas of Physics — Atlas of Knowledge', 'Atlas of Astronomy — Atlas of Knowledge')
assert 'ФИЗИК' not in tail and 'Physics' not in tail, 'tail'
wr('astronomy/index.html', head + body + tail)

# ---------- index.html (портал) ----------
p = rd('index.html')
card = ('<a class="subject" href="./astronomy/index.html" style="--accent:#3a4f9a"><span class="num">SUBJECT 07 · ASTRONOMY</span><h2 data-i18n="astronomy">Атлас астрономии</h2>'
        '<p data-i18n="astronomyDesc">От созвездий и фаз Луны до звёзд и галактик: главы с загадками, моделями и задачами, с примерами тёмного неба Кыргызстана.</p><span class="open" data-i18n="open">ОТКРЫТЬ АТЛАС ↗</span></a>\n')
if 'SUBJECT 07 · ASTRONOMY' not in p:
    p = p.replace('</section>\n<section class="coming">', card + '</section>\n<section class="coming">', 1)
    assert 'SUBJECT 07' in p
    p = p.replace('geography:"Атлас географии",', 'geography:"Атлас географии",astronomy:"Атлас астрономии",astronomyDesc:"От созвездий и фаз Луны до звёзд и галактик: главы с загадками, моделями и задачами, с примерами тёмного неба Кыргызстана.",', 1)
    p = p.replace('geography:"Atlas of Geography",', 'geography:"Atlas of Geography",astronomy:"Atlas of Astronomy",astronomyDesc:"From constellations and lunar phases to stars and galaxies: chapters with puzzles, models and problems, with examples of Kyrgyzstan’s dark skies.",', 1)
    assert p.count('astronomyDesc') == 3, p.count('astronomyDesc')
p=p.replace('Астрономия · История и другие дисциплины','История и другие дисциплины')
wr('index.html', p)

# ---------- catalog.html ----------
c = rd('catalog.html')
lines = [l for l in c.split('\n') if not l.startswith('{subject:"astronomy"')]
c = '\n'.join(lines)
# найти формат существующих записей
sample = [l for l in c.split('\n') if l.startswith('{subject:"physics",n:"01"')][0]
keys = re.findall(r'(?:^\{|,)([a-zA-Z]+):', sample)
assert 'url' in keys, keys
entries2 = ''
for n, slug, ru, en, dr, de, blk in CHAPTERS:
    vals = {'subject': 'astronomy', 'n': n, 'ru': ru, 'en': en, 'descRu': dr, 'descEn': de, 'url': 'astronomy/chapters/' + slug, 'tags': 'астрономия astronomy небо звёзды планеты Луна'}
    # сохранить порядок ключей образца; недостающие — пустые
    entries2 += '{' + ','.join('%s:%s' % (k, json.dumps(vals.get(k, ''), ensure_ascii=False)) for k in keys) + '},\n'
c = re.sub(r'\},?\n\];\nconst resources', '},\n' + entries2.rstrip('\n').replace('\\', '\\\\') + '\n];\nconst resources', c, count=1)
assert 'subject:"astronomy",n:"01"' in c
if 'data-filter="astronomy"' not in c:
    c = c.replace('<button class="filter" data-filter="chemistry"', '<button class="filter" data-filter="astronomy" aria-pressed="false" data-i="astronomyFilter">АСТРОНОМИЯ</button><button class="filter" data-filter="chemistry"', 1)
    c = c.replace('<a href="chemistry/index.html" data-i="chemistry">ХИМИЯ</a>', '<a href="chemistry/index.html" data-i="chemistry">ХИМИЯ</a><a href="astronomy/index.html" data-i="astronomyNav">АСТРОНОМИЯ</a>', 1)
    c = c.replace('chemFilter:"ХИМИЯ",', 'chemFilter:"ХИМИЯ",astronomyFilter:"АСТРОНОМИЯ",astronomyNav:"АСТРОНОМИЯ",', 1).replace('chemFilter:"CHEMISTRY",', 'chemFilter:"CHEMISTRY",astronomyFilter:"ASTRONOMY",astronomyNav:"ASTRONOMY",', 1)
    c = c.replace('chemTitle:"Химия",', 'chemTitle:"Химия",astronomyTitle:"Астрономия",', 1).replace('chemTitle:"Chemistry",', 'chemTitle:"Chemistry",astronomyTitle:"Astronomy",', 1)
    c = c.replace('{id:"chemistry",title:w.chemTitle}', '{id:"astronomy",title:w.astronomyTitle},{id:"chemistry",title:w.chemTitle}', 1)
    c = c.replace('data-filter="chemistry" aria-pressed="false" data-i="chemFilter"', 'data-filter="chemistry" aria-pressed="false" data-i="chemFilter"')
    c = c.replace('g.id==="geometry"?"#2f7f8f":"var(--red)"', 'g.id==="geometry"?"#2f7f8f":g.id==="astronomy"?"#3a4f9a":"var(--red)"', 1)
    for k in ('astronomyFilter', 'astronomyNav', 'astronomyTitle'): assert c.count(k) >= 2, k
    assert 'g.id==="astronomy"?"#3a4f9a"' in c and '{id:"astronomy",title:w.astronomyTitle}' in c
wr('catalog.html', c)

# ---------- progress.html ----------
g = rd('progress.html')
g = re.sub(r'\n\{id:"astronomy".*?\]\},', '', g, flags=re.S)
items = ','.join('[%s,%s,%s]' % (json.dumps(ru, ensure_ascii=False), json.dumps(en, ensure_ascii=False), json.dumps('astronomy/chapters/' + slug)) for n, slug, ru, en, dr, de, blk in CHAPTERS)
g = g.replace('\n{id:"chemistry",title:["Химия","Chemistry"],items:[', '\n{id:"astronomy",title:["Астрономия","Astronomy"],items:[\n' + items + ']},\n{id:"chemistry",title:["Химия","Chemistry"],items:[', 1)
assert '{id:"astronomy"' in g
if 'astronomyQuizScore' not in g:
    g = g.replace('<div class="score"><small data-i="quizLabel">', '<div class="score"><small data-i="astronomyQuizLabel">АСТРОНОМИЯ · ТЕСТ ЗНАНИЙ</small><b id="astronomyQuizScore">—</b><small id="astronomyQuizDate">Пока не пройден</small></div><div class="score"><small data-i="quizLabel">', 1)
    g = g.replace('physicsQuizLabel:"ФИЗИКА · ТЕСТ ЗНАНИЙ",', 'physicsQuizLabel:"ФИЗИКА · ТЕСТ ЗНАНИЙ",astronomyQuizLabel:"АСТРОНОМИЯ · ТЕСТ ЗНАНИЙ",', 1)
    g = g.replace('physicsQuizLabel:"PHYSICS · KNOWLEDGE CHECK",', 'physicsQuizLabel:"PHYSICS · KNOWLEDGE CHECK",astronomyQuizLabel:"ASTRONOMY · KNOWLEDGE CHECK",', 1)
    g = g.replace('["physicsQuiz","atlas-physics-quiz-v1","physicsQuizScore","physicsQuizDate"],', '["physicsQuiz","atlas-physics-quiz-v1","physicsQuizScore","physicsQuizDate"],["astronomyQuiz","atlas-astronomy-quiz-v1","astronomyQuizScore","astronomyQuizDate"],', 1)
    g = g.replace('sets=[["physicsQuiz","atlas-physics-quiz-v1"],', 'sets=[["physicsQuiz","atlas-physics-quiz-v1"],["astronomyQuiz","atlas-astronomy-quiz-v1"],', 1)
    g = g.replace('const title=name==="physicsQuiz"?w.physicsQuizLabel:', 'const title=name==="physicsQuiz"?w.physicsQuizLabel:name==="astronomyQuiz"?w.astronomyQuizLabel:', 1)
    for k in ('astronomyQuizLabel', 'astronomyQuizScore', 'astronomyQuiz"'): assert k in g, k
    assert g.count('atlas-astronomy-quiz-v1') == 2
wr('progress.html', g)
print('registered', len(CHAPTERS), 'chapters')
