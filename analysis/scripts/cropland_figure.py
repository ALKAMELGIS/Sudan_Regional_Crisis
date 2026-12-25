# Fig. 10: active winter cropland. (a), (b) Sentinel-2 grid of data/map.json; (c) Landsat 8, 13 winters, by locality and in three other states
import json,numpy as np,matplotlib as mpl,matplotlib.pyplot as plt,matplotlib.patheffects as pe
from matplotlib.patches import Rectangle
from matplotlib.colors import LinearSegmentedColormap
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
mpl.rcParams.update({'font.family':'Liberation Sans','font.size':9,'axes.edgecolor':'#6b6a66','axes.linewidth':.6,'xtick.color':'#3d3c39','ytick.color':'#3d3c39','savefig.dpi':400})
mp=json.load(open('data/map.json'));nm={'01':'Karrari','02':'Um Bada','03':'Um Durman','04':'Bahri','05':'Sharg An Neel','06':'Khartoum','07':'Jebel Awlia'}
U=[(u,Polygon(p).buffer(0)) for u,ps in mp['geom'] for p in ps]
def diss(g): return unary_union([x.buffer(.007) for x in g]).buffer(-.007)
L={u:diss([g for v,g in U if v==u]) for u in nm};state=diss([g for _,g in U])
parts=lambda g:list(g.geoms) if hasattr(g,'geoms') else [g]
cm=LinearSegmentedColormap.from_list('g',['#d3ecd9','#74c69a','#1c9a63','#00633f','#00331f'])
import pandas as pd
hal=[pe.withStroke(linewidth=2,foreground='white')]
H=7.6;Y=lambda y:y;Q=lambda h:h
fig=plt.figure(figsize=(7.4,H));tot={1:'569 km² active',2:'220 km² active'}
lab={'Karrari':(32.31,16.09),'Bahri':(32.98,16.11),'Sharg An Neel':(33.75,15.84)}
lead={'Um Bada':((31.75,15.86),(32.02,15.93)),'Um Durman':((31.90,15.40),(32.33,15.40)),'Khartoum':((31.88,15.60),(32.55,15.575)),'Jebel Awlia':((33.12,15.11),(32.66,15.30))}
for q,k,t in((0,1,'(a) Winter 2022/23, last before onset'),(1,2,'(b) Winter 2023/24, first after onset')):
    a=fig.add_axes([.0+q*.505,Y(.625),.495,Q(.345)])
    for z in parts(state): a.fill(*z.exterior.xy,fc='#f8f7f3',ec='none',zorder=1)
    for i_ in mp['grid']:
        i,j=divmod(i_[0],1000)
        if i_[k]>=3: a.add_patch(Rectangle((31+i*.02,15+j*.02),.0203,.0203,fc=cm(min(i_[k],100)/100),ec='none',zorder=2))
    for _,g in U:
        for z in parts(g): a.plot(*z.exterior.xy,color='#c9c6bd',lw=.25,zorder=3)
    for g in L.values():
        for z in parts(g): a.plot(*z.exterior.xy,color='#55534d',lw=.7,zorder=4)
    for z in parts(state): a.plot(*z.exterior.xy,color='#1a1a19',lw=1.1,zorder=5)
    for n,(x,y) in lab.items(): a.text(x,y,n,ha='center',va='center',fontsize=7.2,style='italic',path_effects=hal,zorder=7)
    for n,(p,e) in lead.items(): a.annotate(n,xy=e,xytext=p,ha='center',va='center',fontsize=7.2,style='italic',zorder=7,arrowprops=dict(arrowstyle='-',color='#1a1a19',lw=.6,shrinkB=0),path_effects=hal)
    a.set_xlim(31.52,34.46);a.set_ylim(15.04,16.72);a.set_aspect(1/np.cos(np.radians(15.9)));a.set_xticks([]);a.set_yticks([])
    for z in a.spines.values():z.set_edgecolor('#b9b7b0')
    a.set_title(t,loc='left',fontsize=9,fontweight='bold',pad=4);a.text(33.15,16.60,tot[k],ha='left',va='center',fontsize=8.2,fontweight='bold')
    x0=33.72;w=50/(111.32*np.cos(np.radians(15.2)));a.plot([x0,x0+w],[15.12]*2,color='#1a1a19',lw=2,solid_capstyle='butt');a.text(x0+w/2,15.155,'50 km',ha='center',fontsize=7)
    a.annotate('N',xy=(34.34,16.66),xytext=(34.34,16.45),ha='center',va='center',fontsize=8,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color='#1a1a19',lw=1))
c=fig.add_axes([.3,Y(.603),.4,Q(.010)]);cb=fig.colorbar(mpl.cm.ScalarMappable(mpl.colors.Normalize(0,100),cm),cax=c,orientation='horizontal');cb.set_label('Share of each 0.02° cell under active winter cropland (%)',labelpad=2,fontsize=7.4);cb.ax.tick_params(labelsize=7,length=2);cb.outline.set_linewidth(.4)
w=pd.read_csv('data/winter_active_cropland_landsat8_locality.csv').pivot(index='winter',columns='locality',values='gt_0.30');w['Khartoum State']=w.sum(axis=1)
o=pd.read_csv('data/winter_active_cropland_landsat8_2013_2026.csv').pivot(index='winter',columns='state',values='ndvi_gt_0.3_km2');w=w.join(o[['Gezira','River Nile','Northern']])
order=['Khartoum State','Sharg An Neel','Jebel Awlia','Bahri','Karrari','Um Durman','Um Bada','Khartoum','Gezira','River Nile','Northern']
fig.text(.0,Y(.535),'(c) Active winter cropland (km²), 2013/14–2025/26: Khartoum State, its localities and three other states',fontsize=9,fontweight='bold')
for i,l in enumerate(order):
    a=fig.add_axes([.04+(i%4)*.247,Y(.385-(i//4)*.168),.205,Q(.105)]);v=w[l].values;pr=v[:10].mean();cc='#a8431f' if l not in('River Nile','Northern') else '#cda592'
    a.bar(range(13),v,color=['#8d9a94']*10+[cc]*3,width=.76);a.axhline(pr,color='#1a1a19',lw=.7,ls=(0,(3,2)));a.set_ylim(0,max(v)*1.32);a.set_xlim(-.6,13.4)
    a.set_title({'Khartoum':'Khartoum locality','Gezira':'Gezira State (war from Dec 2023)','River Nile':'River Nile State','Northern':'Northern State'}.get(l,l),loc='left',fontsize=7.4,pad=2,fontweight='bold' if l=='Khartoum State' else 'normal')
    for k in(10,11,12):a.text(k+.3+(k-11)*.45,max(v[k],pr)+max(v)*.04,f'{100*(v[k]/pr-1):+.0f}'.replace('-','−'),ha='center',fontsize=5.4,fontweight='bold')
    a.set_xticks(range(13));a.set_xticklabels([s[2:] for s in w.index] if i>6 else [],rotation=90,fontsize=5.6);a.tick_params(length=1.6,labelsize=6,pad=1.5)
    if i<=6:a.set_xticklabels([])
    for z in('top','right'):a.spines[z].set_visible(False)
    print(l,v.round(0),round(pr),(100*(v[10:]/pr-1)).round(0),'first two',round(100*(v[10:12].mean()/pr-1),1))
fig.text(.80,Y(.030),'Printed values: change in %',fontsize=6.4);a=fig.add_axes([.79,Y(.05),.2,.1]);a.axis('off');a.legend(handles=[mpl.patches.Patch(color='#8d9a94',label='Before the war'),mpl.patches.Patch(color='#a8431f',label='After onset (war area)'),mpl.patches.Patch(color='#cda592',label='After onset (calmer states)'),mpl.lines.Line2D([],[],color='#1a1a19',lw=.8,ls='--',label='Mean of ten winters')],loc='center left',fontsize=6.4,frameon=False)
exec(open('scripts/locator.py').read());locator(fig,.12,H*.572,.62,{'Khartoum':('#c21f1f',None)});fig.savefig('fig/mCrop.png',facecolor='white',bbox_inches='tight')
