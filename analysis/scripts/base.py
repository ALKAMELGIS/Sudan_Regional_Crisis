# Boundaries, colours and helpers shared by the maps
import json,re,numpy as np,matplotlib as mpl,matplotlib.pyplot as plt,matplotlib.patheffects as pe
from matplotlib.patches import Circle,Ellipse
from matplotlib.colors import LinearSegmentedColormap,ListedColormap,BoundaryNorm
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
from PIL import Image
mpl.rcParams.update({'font.family':'Liberation Sans','font.size':8.5,'axes.edgecolor':'#6b6a66','axes.linewidth':.6,'xtick.color':'#3d3c39','ytick.color':'#3d3c39','xtick.labelsize':7.5,'ytick.labelsize':7.5,'savefig.dpi':400})
mp=json.load(open('data/map.json'));order="0601 0604 0603 0605 0606 0602 0204 0201 0203 0202 0307 0301 0305 0303 0302 0306 0304 0401 0404 0403 0402 0704 0701 0703 0702 0502 0501 0503 0508 0506 0507 0505 0504 0103 0102 0101".split()
nm={1:'Karrari',2:'Um Bada',3:'Um Durman',4:'Bahri',5:'Sharg An Neel',6:'Khartoum',7:'Jebel Awlia'}
G={int(o):unary_union([Polygon(p).buffer(0) for p in ps]) for o,(l,ps) in zip(order,mp['geom'])}
def diss(g): return unary_union([x.buffer(.007) for x in g]).buffer(-.007)
L={l:diss([g for u,g in G.items() if u//100==l]) for l in nm};ST=diss(G.values());B=ST.bounds
parts=lambda g:list(g.geoms) if hasattr(g,'geoms') else [g]
AS=1/np.cos(np.radians(15.9));hal=[pe.withStroke(linewidth=2.2,foreground='white')]
def outline(a,units=False,loc=.8,st=1.3):
    if units:
        for g in G.values():
            for q in parts(g):a.plot(*q.exterior.xy,color='#a9a69d',lw=.3,zorder=3)
    for g in L.values():
        for q in parts(g):a.plot(*q.exterior.xy,color='#4b4a45',lw=loc,zorder=4)
    for q in parts(ST):a.plot(*q.exterior.xy,color='#1a1a19',lw=st,zorder=5)
def fill(a,g,c):
    for q in parts(g):a.fill(*q.exterior.xy,fc=c,ec='none',zorder=2)
def frame(a,t,x=True,y=True,sb=True,n=True):
    a.set_xlim(31.52,34.46);a.set_ylim(15.06,16.74);a.set_aspect(AS);a.set_xticks([32,33,34]);a.set_yticks([15.4,16,16.6]);a.tick_params(length=2.5)
    a.set_xticklabels(['32°E','33°E','34°E'] if x else []);a.set_yticklabels(['15.4°N','16.0°N','16.6°N'] if y else [])
    a.set_title(t,loc='left',fontsize=9,fontweight='bold',pad=4)
    if sb:
        x0,w=33.78,50/(111.32*np.cos(np.radians(15.2)));a.plot([x0,x0+w],[15.17]*2,color='#1a1a19',lw=2.2,solid_capstyle='butt');a.text(x0+w/2,15.21,'50 km',ha='center',fontsize=7)
    if n:a.annotate('N',xy=(34.32,16.67),xytext=(34.32,16.47),ha='center',va='center',fontsize=8,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color='#1a1a19',lw=1))
C={1:(32.36,16.02),2:(31.86,16.40),3:(32.33,15.40),4:(32.79,16.07),5:(33.60,15.86),6:(32.55,15.575),7:(32.60,15.33)}
def save(f,n):f.savefig(f'fig/{n}.png',bbox_inches='tight',facecolor='white');plt.close(f)
