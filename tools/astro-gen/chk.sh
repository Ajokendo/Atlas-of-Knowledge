#!/bin/bash
# usage: chk.sh NN slug
cd /home/claude/atlas-of-knowledge/tools/astro-gen
python3 - <<P
import re
s=open('chapters.py',encoding='utf-8').read()
s=re.sub(r'PLANNED = \[[^\]]*\]',lambda m:'PLANNED = '+repr([x for x in eval(m.group(0).split('=')[1]) if x!=$1]),s)
open('chapters.py','w',encoding='utf-8').write(s)
P
python3 c$1.py && python3 pwq.py $2.html -v 2>&1 | tail -4
cd ../.. && python3 - <<P
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':900,'height':900})
    pg.goto('file:///home/claude/atlas-of-knowledge/astronomy/chapters/$2.html');pg.wait_for_timeout(500)
    for i,l in enumerate(pg.query_selector_all('.lab')): l.scroll_into_view_if_needed();pg.wait_for_timeout(150);l.query_selector('svg').screenshot(path=f'/tmp/a$1_{i}.png')
P
