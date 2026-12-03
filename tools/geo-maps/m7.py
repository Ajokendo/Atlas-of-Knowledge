# -*- coding: utf-8 -*-
"""12-A Африка (рельеф-ориентиры) и 12-B макрорегионы Азии на данных Natural Earth (замена хотлинков Commons)."""
import sys,json,math
sys.argv=[sys.argv[0]]
from shapely.geometry import shape,box
from shapely.ops import unary_union
import importlib.util
src=open('worldmaps.py',encoding='utf-8').read().split('# ---------- 09-H')[0]
exec(src)
rivers=json.load(open(NE+'ne_10m_rivers_lake_centerlines.geojson'))['features']
FN=('Контуры, реки, озёра — Natural Earth (общественное достояние). Метки добавлены для учебной ориентации, положение приблизительное.','Outlines, rivers and lakes — Natural Earth (public domain). Labels added for teaching orientation; positions are approximate.')
def region_map(fn,ru,en,desc,box_,sel,colmap,labels,listing,note,W=1000,H=860,side=300):
    x0,x1,y0,y1=box_; clip=box(x0-1,y0-1,x1+1,y1+1)
    c=math.cos(math.radians((y0+y1)/2)); mw=W-60-side; k=min(mw/((x1-x0)*c),(H-100-110)/(y1-y0)); 
    ox,oy=30,100; P=lambda lo,la:(ox+(lo-x0)*c*k,oy+(y1-la)*k)
    w=(x1-x0)*c*k; h=(y1-y0)*k
    s=f'<rect x="{ox}" y="{oy}" width="{w:.0f}" height="{h:.0f}" fill="#e6f0f7"/><clipPath id="cp"><rect x="{ox}" y="{oy}" width="{w:.0f}" height="{h:.0f}"/></clipPath><g clip-path="url(#cp)">'
    for f in feats:
        p=f['properties']; g=shape(f['geometry']).buffer(0).intersection(clip)
        if g.is_empty: continue
        fill=colmap(p); s+=f'<path d="{pth(g.simplify(0.03),P)}" fill="{fill}" stroke="#fff" stroke-width="1" fill-rule="evenodd"/>'
    for lk in lakes:
        if lk.area>0.3 and lk.intersects(clip): s+=f'<path d="{pth(lk.intersection(clip).simplify(0.03),P)}" fill="#8fc3e3" stroke="#5d9bc4" stroke-width="1" fill-rule="evenodd"/>'
    for f in rivers:
        n=f['properties']['name']
        if n in sel:
            g=shape(f['geometry'])
            for ln in ([g] if g.geom_type=='LineString' else g.geoms):
                s+='<path d="M'+'L'.join('%.1f %.1f'%P(*q[:2]) for q in ln.coords)+'" fill="none" stroke="#2f7ca0" stroke-width="2.6" stroke-linecap="round"/>'
    s+='</g>'
    for i,(lo,la) in enumerate(labels,1):
        x,y=P(lo,la); s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="12" fill="#fff" stroke="#3f566a" stroke-width="1.8"/><text x="{x:.0f}" y="{y+5:.0f}" class="n">{i}</text>'
    lx=ox+w+24; y=112
    for ln in listing:
        if ln[0]=='h': s+=f'<text x="{lx:.0f}" y="{y}" class="ru" style="font-size:20px">{esc(ln[1])}</text><text x="{lx:.0f}" y="{y+20}" class="en">{esc(ln[2])}</text>'; y+=62
        else: s+=f'<text x="{lx:.0f}" y="{y}" class="ru" style="font-size:17px">{esc(ln[0])}</text><text x="{lx:.0f}" y="{y+18}" class="en" style="font-size:14px">{esc(ln[1])}</text>'; y+=48
    open(OUT+fn,'w',encoding='utf-8').write(head(ru,en,W,H,desc,s,note[0],note[1]))
# Африка
def afr(p): return '#e9dcbc' if p['CONTINENT']=='Africa' else '#eceff2'
region_map('12-A-africa-physical-map-bilingual.svg','Африка: природные области и реки','Africa: natural regions and rivers',
 'Контурная карта Африки с реками Нил, Нигер, Конго и Замбези и пронумерованными метками: Атласские горы, Сахара, нагорье Ахаггар, Эфиопское нагорье, Восточно-Африканский рифт, бассейн Конго, Калахари, Драконовы горы. Положение меток приблизительное. / Outline map of Africa with the Nile, Niger, Congo and Zambezi rivers and numbered markers: Atlas Mountains, Sahara, Ahaggar Highlands, Ethiopian Highlands, East African Rift, Congo Basin, Kalahari and Drakensberg. Marker positions are approximate.',
 (-20,53,-37,38),{'Nile','Niger','Congo','Zambezi','Lualaba'},afr,
 [(-3,32),(15,23),(5.5,23),(39,10),(34,-1),(22,-1),(22,-23),(29,-29)],
 [('h','Метки','Markers'),('1. Атласские горы','Atlas Mountains'),('2. Сахара','Sahara'),('3. Ахаггар','Ahaggar Highlands'),('4. Эфиопское нагорье','Ethiopian Highlands'),('5. Восточно-Афр. рифт','East African Rift'),('6. Бассейн Конго','Congo Basin'),('7. Калахари','Kalahari'),('8. Драконовы горы','Drakensberg'),('h','Реки (синие линии)','Rivers (blue lines)'),('Нил, Нигер, Конго, Замбези','Nile, Niger, Congo, Zambezi')],FN)
# Азия
RC={'Western Asia':('#d9b8ec',),'Central Asia':('#e84a8a',),'Southern Asia':('#f2a65a',),'Eastern Asia':('#8fc9a0',),'South-Eastern Asia':('#f1d46a',)}
def asia(p): 
    t=RC.get(p['SUBREGION']); 
    if p['CONTINENT']=='Asia' and t: return t[0]
    if p['NAME']=='Russia': return '#dfe5ea'
    return '#eceff2'
region_map('12-B-asia-macroregions-map-bilingual.svg','Макрорегионы Азии','Asia\'s macro-regions',
 'Карта Азии с пятью макрорегионами по геосхеме ООН (подрегионы): Западная, Центральная, Южная, Восточная и Юго-Восточная Азия. Справа дан двуязычный список. Россия показана серым. Границы регионов — по подрегионам геосхемы ООН в данных Natural Earth. / Map of Asia with five macro-regions after the UN geoscheme subregions: West, Central, South, East and Southeast Asia. A bilingual list is on the right. Russia is shown in grey. Region boundaries follow UN geoscheme subregions in Natural Earth data.',
 (25,150,-12,56),set(),asia,[(44,31),(67,45),(78,22),(112,35),(108,10)],
 [('h','Макрорегионы Азии','Asia\'s macro-regions'),('1. Западная Азия','West Asia'),('2. Центральная Азия','Central Asia'),('3. Южная Азия','South Asia'),('4. Восточная Азия','East Asia'),('5. Юго-Восточная Азия','Southeast Asia'),('Россия — серым','Russia shown in grey'),('Границы — по ООН','UN subregion boundaries'),('Другие источники могут делить иначе','Other sources may divide differently')],
 ('Контуры — Natural Earth (общественное достояние). Деление на макрорегионы условно.','Outlines — Natural Earth (public domain). Division into macro-regions is conventional.'),H=700)
