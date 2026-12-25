# Fig. 1: study area
import re;exec(open('scripts/base.py').read())
from matplotlib.path import Path
from matplotlib.patches import PathPatch,Rectangle,Patch
from matplotlib.lines import Line2D
D=json.load(open('data/study_area.json'))
fig=plt.figure(figsize=(7.4,4.0));a=fig.add_axes([.055,.07,.70,.90])
tint={1:'#f3ead9',2:'#efe3e6',3:'#e8ecdc',4:'#e6eaf1',5:'#f7f1e1',6:'#ead9d3',7:'#e3ece8'}
for l,g in L.items():fill(a,g,tint[l])
for k,v in D['RL'].items():
    t,r=map(int,k.split('_'));col='#5c9e52' if t==1 else '#8d8a86'
    for s in v.split(','):
        x=[int(z) for z in s.split('-')];x0,x1=x[0],x[-1];a.add_patch(Rectangle((31.5+x0*.01,15+r*.01),(x1-x0+1)*.0101,.0101,fc=col,ec='none',alpha=.9 if t==1 else .8,zorder=2.5))
for f in D['WAT']:
    for p in f:
        V,Cc=[],[]
        for r in p:
            if len(r)<4:continue
            V+=r;Cc+=[Path.MOVETO]+[Path.LINETO]*(len(r)-2)+[Path.CLOSEPOLY]
        if V:a.add_patch(PathPatch(Path(V,Cc),fc='#3f86c6',ec='#3f86c6',lw=.35,zorder=3.5))
outline(a,units=True,loc=.9,st=1.6);frame(a,'')
a.set_xticks([32,32.5,33,33.5,34]);a.set_xticklabels(['32.0°E','32.5°E','33.0°E','33.5°E','34.0°E']);a.set_yticks([15.2,15.6,16,16.4]);a.set_yticklabels([f'{v:.1f}°N' for v in(15.2,15.6,16,16.4)])
def tx(x,y,s,**k):a.text(x,y,s,ha='center',va='center',path_effects=hal,zorder=8,**k)
for l,(x,y) in {1:(32.33,16.06),2:(31.92,16.33),4:(32.90,16.10),5:(33.72,15.84)}.items():tx(x,y,nm[l],fontsize=9,fontweight='bold')
for l,p,e in((3,(31.83,15.42),(32.30,15.42)),(6,(31.80,15.62),(32.56,15.56)),(7,(33.03,15.12),(32.62,15.28))):a.annotate(nm[l],xy=e,xytext=p,ha='center',va='center',fontsize=9,fontweight='bold',path_effects=hal,zorder=8,arrowprops=dict(arrowstyle='-',color='#1a1a19',lw=.6,shrinkA=2,shrinkB=0))
for n,c,p in(('Omdurman',(32.478,15.644),(31.78,15.80)),('Khartoum North',(32.555,15.640),(32.97,15.76)),('Khartoum city',(32.532,15.592),(33.0,15.60))):
    a.plot(*c,'o',color='#c21f1f',ms=4,mec='white',mew=.7,zorder=9);a.annotate(n,xy=c,xytext=p,ha='center',va='center',fontsize=8,color='#7d1414',path_effects=hal,zorder=8,arrowprops=dict(arrowstyle='-',color='#7d1414',lw=.5,shrinkA=2,shrinkB=2))
r=dict(fontsize=8,style='italic',color='#1c5a94');tx(32.70,16.20,'Nile',**r);a.annotate('White Nile',xy=(32.478,15.29),xytext=(32.03,15.13),ha='center',va='center',path_effects=hal,zorder=8,arrowprops=dict(arrowstyle='-',color='#1c5a94',lw=.5),**r);a.annotate('Blue Nile',xy=(32.862,15.338),xytext=(33.10,15.45),ha='center',va='center',path_effects=hal,zorder=8,arrowprops=dict(arrowstyle='-',color='#1c5a94',lw=.5),**r)
b=fig.add_axes([.775,.50,.22,.46])
for n,ps in D['SUD']:
    for p in ps:
        p=np.array(p);k=n=='Khartoum';b.fill(p[:,0],p[:,1],fc='#c21f1f' if k else '#efeee9',ec='#8f8d85',lw=.4,zorder=3 if k else 2)
b.set_aspect(1/np.cos(np.radians(15.5)));b.set_xticks([]);b.set_yticks([]);H_=np.array(json.load(open('data/halaib_triangle.json')));b.fill(H_[:,0],H_[:,1],fc='#efeee9',ec='#8f8d85',lw=.4,zorder=2.5);b.set_xlim(21.2,39.2);b.set_ylim(8.2,25.2);b.text(35.4,24.2,'Halaib and\nShalateen',ha='center',va='center',fontsize=6,linespacing=.95,zorder=6)
b.text(28.3,18.6,'SUDAN',ha='center',fontsize=9,fontweight='bold',zorder=5);b.annotate('Khartoum\nState',xy=(33,16),xytext=(29.6,14.6),fontsize=7.5,ha='center',va='center',zorder=6,path_effects=hal,arrowprops=dict(arrowstyle='-',color='#1a1a19',lw=.6));b.set_title('Location in Sudan',fontsize=8.5,fontweight='bold',loc='left',pad=3)
c=fig.add_axes([.775,.07,.22,.38]);c.axis('off')
h=[Patch(fc='#5c9e52',label='Cropland, 2021'),Patch(fc='#8d8a86',label='Built-up land, 2021'),Patch(fc='#3f86c6',label='Water'),Line2D([],[],color='#1a1a19',lw=1.6,label='State boundary'),Line2D([],[],color='#4b4a45',lw=.9,label='Locality (7)'),Line2D([],[],color='#a9a69d',lw=.6,label='Administrative unit (36)'),Line2D([],[],marker='o',ls='',color='#c21f1f',ms=4,label='City')]
c.legend(handles=h,loc='upper left',frameon=False,fontsize=8,borderaxespad=0,labelspacing=.55,handlelength=1.5);save(fig,'m0')
