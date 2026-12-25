# One small map of Sudan (Hala'ib and Shalateen included) that shows where the mapped state lies
import json as _j,numpy as _n
from shapely.geometry import Polygon as _P
from shapely.ops import unary_union as _U
_SD=_j.load(open('data/study_area.json'))['SUD'];_HT=_n.array(_j.load(open('data/halaib_triangle.json')))
_ALL=_U([_P(p).buffer(.03) for n,ps in _SD for p in ps]+[_P(_HT).buffer(.03)]).buffer(-.03)
def locator(fig,left,bottom,height,hi,fs=4.4,face='white'):
    """left, bottom, height in inches; hi = {state name: (color, label or None)}"""
    W,H=fig.get_size_inches();x0,x1,y0,y1=21.3,39.2,8.2,25.6;asp=1/_n.cos(_n.radians(15.5));w=height*(x1-x0)/((y1-y0)*asp)
    a=fig.add_axes([left/W,bottom/H,w/W,height/H],zorder=20);a.set_facecolor(face)
    for n,ps in _SD:
        for p in ps:p=_n.array(p);a.fill(p[:,0],p[:,1],fc=hi[n][0] if n in hi else '#efeee9',ec='#a5a39b',lw=.2,zorder=3 if n in hi else 2)
    a.fill(_HT[:,0],_HT[:,1],fc='#efeee9',ec='#a5a39b',lw=.2,zorder=2.5)
    for g in(_ALL.geoms if hasattr(_ALL,'geoms') else [_ALL]):a.plot(*g.exterior.xy,color='#4b4a45',lw=.55,zorder=4)
    for n,(c,t) in hi.items():
        if t:
            q=max((_P(p) for m,ps in _SD if m==n for p in ps),key=lambda z:z.area).representative_point();a.text(q.x,q.y,t,ha='center',va='center',fontsize=fs+.4,fontweight='bold',color='white',zorder=6)
    if fs>=4:a.text(35.4,24.35,'Halaib and\nShalateen',ha='center',va='center',fontsize=fs,color='#1a1a19',linespacing=.95,zorder=6);a.text(27.6,13.4 if 'Northern' in hi and len(hi)==1 else 14.6,'SUDAN',ha='center',va='center',fontsize=fs+.6,fontweight='bold',color='#4b4a45',zorder=6)
    a.set_xlim(x0,x1);a.set_ylim(y0,y1);a.set_xticks([]);a.set_yticks([])
    for s in a.spines.values():s.set_edgecolor('#b9b7b0');s.set_linewidth(.5)
    return a
