# -*- coding: utf-8 -*-
"""Перерисовка zoology-vertebrates, zoology-adaptation, fauna-invertebrates: настоящие фото вместо рисунков."""
from photo_lib import *
GEN = '/home/claude/atlas-of-knowledge/biology/images/generated/'
SP, PH = 'images/species/', 'images/photos/'

# ---------- 1. позвоночные ----------
V = [
 ('Рыбы', 'Fish', PH + 'zoology-trout.jpg', ['• Жабры у большинства видов', '• Плавники и водная среда'], 'Gills in most species · fins · aquatic life', 'Форель: USFWS Mountain Prairie, общ. достояние'),
 ('Земноводные', 'Amphibians', PH + 'zoology-frog.jpg', ['• Кожа часто участвует в дыхании', '• У многих есть водная личинка'], 'Skin often aids respiration · many have aquatic larvae', 'Травяная лягушка — Chmee2, CC BY 3.0'),
 ('Пресмыкающиеся', 'Reptiles', PH + 'zoology-agama.jpg', ['• Сухая кожа с роговыми чешуями', '• Дыхание лёгкими'], 'Dry scaly skin · lungs', 'Степная агама — Dûrzan cîrano, CC BY-SA 3.0'),
 ('Птицы', 'Birds', PH + 'zoology-eagle.jpg', ['• Перья и клюв', '• Передние конечности — крылья'], 'Feathers and beak · forelimbs are wings', 'Беркут — Giles Laurent, CC BY-SA 4.0'),
 ('Млекопитающие', 'Mammals', SP + 'capra-sibirica.jpg', ['• Волосы или шерсть на теле', '• Детёнышей кормят молоком'], 'Hair or fur · young fed with milk', 'Горный козёл (КР): Griha Hasanov, CC BY 4.0'),
]
o = head(1200, 955, 'Пять основных групп позвоночных / Five major vertebrate groups',
         'Учебное сравнение рыб, земноводных, пресмыкающихся, птиц и млекопитающих: по одной настоящей фотографии и характерным признакам. Это традиционная учебная группировка, а не пять равноправных клад. A teaching comparison of fish, amphibians, reptiles, birds and mammals with one real photograph each and their typical features.')
o += [T(600, 52, 'ПОЗВОНОЧНЫЕ / VERTEBRATES', 31, bold=True, anchor='middle'),
      T(600, 84, 'Пять привычных учебных групп и их характерные особенности / Five familiar teaching groups and their typical features', 17, 'muted', anchor='middle')]
POS = [(30, 115), (420, 115), (810, 115), (225, 520), (615, 520)]
for (ru, en, ph, bul, een, cr), (x, y) in zip(V, POS):
    o.append('<rect x="%d" y="%d" width="360" height="385" rx="18" fill="#fbfbfa" stroke="#d9ddd5" stroke-width="2"/>' % (x, y))
    o.append(photo(ph, x + 15, y + 15, 330, 190, 12))
    o.append(T(x + 20, y + 240, ru, 25, bold=True) + T(x + 20, y + 264, en, 17, 'muted'))
    o.append(T(x + 20, y + 296, bul[0], 15) + T(x + 20, y + 318, bul[1], 15) + T(x + 20, y + 342, een, 13, 'muted'))
    o.append(T(x + 20, y + 368, 'Фото: ' + cr, 10.5, 'muted'))
o.append('<rect x="30" y="925" width="1140" height="0" fill="none"/>')
o.append(T(600, 918, 'Важно: это удобные учебные группы, а не пять равноправных клад. В современной кладистике птицы входят в состав рептилий.', 13, 'muted', anchor='middle'))
o.append(T(600, 936, 'Important: these are familiar teaching groups, not five equal clades. In modern cladistics, birds are part of Reptilia.', 13, 'muted', anchor='middle'))
write(GEN + 'zoology-vertebrates.svg', o)

# ---------- 2. адаптации ----------
A = [
 ('ВОДА / AQUATIC', '#d7ebf0', PH + 'zoology-trout.jpg', ['Обтекаемое тело /', 'Streamlined body'], ['Плавники создают тягу', 'и помогают управлять', 'Fins provide propulsion', 'and control'], 'Жабры у многих рыб / Gills in many fish', 'Форель: USFWS Mountain Prairie, общ. достояние', (0.5, 0.5)),
 ('СУША / TERRESTRIAL', '#ece3d0', SP + 'capra-sibirica.jpg', ['Опорные конечности /', 'Weight-bearing limbs'], ['Конечности поддерживают', 'тело на твёрдой опоре', 'Limbs support the body', 'on solid ground'], 'Шерсть у многих млекопитающих / Fur in many mammals', 'Горный козёл (КР): Griha Hasanov, CC BY 4.0', (0.5, 0.5)),
 ('ВОЗДУХ / AERIAL', '#dfe9f2', PH + 'zoology-eagle.jpg', ['Крылья и перья /', 'Wings and feathers'], ['Крылья создают подъёмную', 'силу при полёте', 'Wings generate lift', 'during flight'], 'Перья формируют поверхность крыла / Feathers shape the wing surface', 'Беркут — Giles Laurent, CC BY-SA 4.0', (0.5, 0.5)),
]
o = head(1200, 900, 'Адаптации животных к водной, наземной и воздушной среде / Animal adaptations to aquatic, terrestrial and aerial habitats',
         'Три панели с настоящими фотографиями: форель — обтекаемое тело и плавники, горный козёл — опорные конечности и мех, беркут — крылья и перья. Three panels with real photographs: a trout (streamlined body, fins), an ibex (weight-bearing limbs, fur) and a golden eagle (wings, feathers).')
o.append(T(600, 56, 'СРЕДА И СТРОЕНИЕ / HABITAT AND FORM', 30, bold=True, anchor='middle'))
for i, (h, bg, ph, l1, l2, l3, cr, fc) in enumerate(A):
    x = 30 + i * 390
    o.append('<rect x="%d" y="90" width="360" height="760" rx="18" fill="%s" stroke="#cfd6cb" stroke-width="2"/>' % (x, bg))
    o.append(T(x + 180, 132, h, 24, bold=True, anchor='middle'))
    o.append(photo(ph, x + 15, 156, 330, 300, 14, fc))
    o.append(T(x + 180, 500, l1[0], 20, bold=True, anchor='middle') + T(x + 180, 526, l1[1], 17, 'muted', anchor='middle'))
    o.append(T(x + 180, 575, l2[0], 17, anchor='middle') + T(x + 180, 599, l2[1], 17, anchor='middle') + T(x + 180, 635, l2[2], 15, 'muted', anchor='middle') + T(x + 180, 656, l2[3], 15, 'muted', anchor='middle'))
    o.append(T(x + 180, 712, l3.split(' / ')[0], 17, bold=True, anchor='middle') + T(x + 180, 736, l3.split(' / ')[1], 15, 'muted', anchor='middle'))
    o.append(T(x + 180, 825, 'Фото: ' + cr, 11, 'muted', anchor='middle'))
o.append(T(600, 878, 'Адаптации наследуются и формируются в популяциях за поколения · Adaptations are inherited and shaped in populations over generations', 14, 'muted', anchor='middle'))
write(GEN + 'zoology-adaptation.svg', o)

# ---------- 3. беспозвоночные ----------
I = [
 ('Насекомое / Insect', PH + 'zoology-honeybee.jpg', 'Голова · грудь · брюшко / Head · thorax · abdomen', '3 пары ног · усики / 3 pairs of legs · antennae', 'Медоносная пчела — John Severns, общественное достояние'),
 ('Паук / Spider (arachnid)', PH + 'zoology-orb-weaver.jpg', '2 отдела тела · 4 пары ног · без усиков', '2 body parts · 4 pairs of legs · no antennae', 'Паук-кругопряд — NorbertNagel, CC BY-SA 4.0'),
 ('Мотылёк / Moth (insect)', PH + 'evolution-peppered-moth.jpg', '2 пары крыльев · 3 пары ног', '2 pairs of wings · 3 pairs of legs', 'Пяденица берёзовая — Ben Sale, CC BY 2.0'),
]
o = head(1200, 700, 'Наземные беспозвоночные горных экосистем / Terrestrial invertebrates of mountain ecosystems',
         'Три настоящие фотографии: пчела и мотылёк (насекомые) и паук-кругопряд (паукообразное) с основными признаками строения. Three real photographs: a bee and a moth (insects) and an orb-weaver spider (arachnid) with their main body-plan features.')
o += [T(600, 52, 'НАЗЕМНЫЕ БЕСПОЗВОНОЧНЫЕ · TERRESTRIAL INVERTEBRATES', 28, bold=True, anchor='middle'),
      T(600, 82, 'Обобщённые строения, не определение видов / Generalised body plans, not species identifications', 16, 'muted', anchor='middle')]
for i, (t, ph, a, b, cr) in enumerate(I):
    x = 30 + i * 390
    o.append('<rect x="%d" y="110" width="360" height="520" rx="18" fill="#fbfbfa" stroke="#d9ddd5" stroke-width="2"/>' % x)
    o.append(T(x + 20, 148, t, 21, bold=True))
    o.append(photo(ph, x + 15, 168, 330, 270, 12))
    o.append(T(x + 20, 478, a, 15) + T(x + 20, 502, b, 14, 'muted'))
    o.append(T(x + 20, 600, 'Фото: ' + cr, 11, 'muted'))
o.append(T(600, 668, 'Членистоногие разнообразны: пауки — паукообразные, а не насекомые. / Arthropods are diverse: spiders are arachnids, not insects.', 15, 'muted', anchor='middle'))
write(GEN + 'fauna-invertebrates.svg', o)
print('ok')
