# -*- coding: utf-8 -*-
"""Общие помощники: фото внутри SVG (base64, обрезка по рамке) и подписи авторов."""
import base64, io
from PIL import Image
ROOT = '/home/claude/atlas-of-knowledge/biology/'
INK, MUT, GRN = '#202923', '#657267', '#557c58'

def b64(rel, w, h, focus=(0.5, 0.5), q=80):
    im = Image.open(ROOT + rel).convert('RGB')
    r = max(w / im.width, h / im.height)
    nw, nh = int(im.width * r) + 1, int(im.height * r) + 1
    im = im.resize((nw, nh), Image.LANCZOS)
    x = int((nw - w) * focus[0]); y = int((nh - h) * focus[1])
    im = im.crop((x, y, x + w, y + h))
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=q, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

_cid = [0]
def photo(rel, x, y, w, h, rx=12, focus=(0.5, 0.5), scale=2):
    """Фото в скруглённой рамке с позиции (x,y)."""
    _cid[0] += 1; c = 'pc%d' % _cid[0]
    return ('<clipPath id="%s"><rect x="%g" y="%g" width="%g" height="%g" rx="%g"/></clipPath>'
            '<image href="%s" x="%g" y="%g" width="%g" height="%g" clip-path="url(#%s)" preserveAspectRatio="none"/>'
            '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="none" stroke="%s" stroke-width="2"/>') % (
        c, x, y, w, h, rx, b64(rel, int(w * scale), int(h * scale), focus), x, y, w, h, c, x, y, w, h, rx, GRN)

def circle_photo(rel, cx, cy, r, focus=(0.5, 0.5)):
    _cid[0] += 1; c = 'pc%d' % _cid[0]
    return ('<clipPath id="%s"><circle cx="%g" cy="%g" r="%g"/></clipPath>'
            '<image href="%s" x="%g" y="%g" width="%g" height="%g" clip-path="url(#%s)" preserveAspectRatio="none"/>'
            '<circle cx="%g" cy="%g" r="%g" fill="none" stroke="#fff" stroke-width="5"/><circle cx="%g" cy="%g" r="%g" fill="none" stroke="%s" stroke-width="2"/>') % (
        c, cx, cy, r, b64(rel, int(2 * r * 2), int(2 * r * 2), focus), cx - r, cy - r, 2 * r, 2 * r, c, cx, cy, r, cx, cy, r + 2.5, GRN)

def head(W, H, title, desc, extra=''):
    return ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-labelledby="title desc">' % (W, H),
            '<title id="title">%s</title><desc id="desc">%s</desc>' % (title, desc),
            '<defs><style>.ink{fill:%s;font-family:Arial,sans-serif}.muted{fill:%s;font-family:Arial,sans-serif}%s</style></defs>' % (INK, MUT, extra),
            '<rect width="%d" height="%d" fill="#f2f2ef"/>' % (W, H)]
def T(x, y, s, size=16, cls='ink', bold=False, anchor='start'):
    return '<text class="%s" x="%g" y="%g" font-size="%g"%s text-anchor="%s">%s</text>' % (cls, x, y, size, ' font-weight="bold"' if bold else '', anchor, s)
def write(path, parts):
    open(path, 'w', encoding='utf-8').write('\n'.join(parts + ['</svg>']) + '\n')
