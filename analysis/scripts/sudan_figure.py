# Fig. 2: Sudan (Hala'ib and Shalateen included), 2013-2026: change of rainfall, NDVI, NDMI, NDWI and LST from the mean of the ten years before the war
# Statistics by state for Fig. 3 (figure: state_maps.py)
import json,numpy as np,pandas as pd,matplotlib as mpl,matplotlib.pyplot as plt,scipy.stats as st
from matplotlib.colors import ListedColormap,BoundaryNorm
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import contains_xy
mpl.rcParams.update({'font.family':'Liberation Sans','font.size':8,'axes.edgecolor':'#6b6a66','axes.linewidth':.6,'savefig.dpi':400});exec(open('scripts/index_colors.py').read())
Z=np.load('data/sudan_annual_change_classes_2013_2026.npz');SD=json.load(open('data/study_area.json'))['SUD'];HT=json.load(open('data/halaib_triangle.json'))
S={n:unary_union([Polygon(p).buffer(0) for p in ps]) for n,ps in SD if ps};ALL=unary_union([g.buffer(.03) for g in S.values()]+[Polygon(HT).buffer(.03)]).buffer(-.03);parts=lambda g:list(g.geoms) if hasattr(g,'geoms') else [g]
B=(21.6,38.8,8.5,23.4);H,W=Z['NDVI'].shape[1:];gx,gy=np.meshgrid(B[0]+(np.arange(W)+.5)*(B[1]-B[0])/W,B[3]-(np.arange(H)+.5)*(B[3]-B[2])/H);IN=contains_xy(ALL,gx,gy);ASP=1/np.cos(np.radians(15.7));NOD='#dcdcdc';YS=list(range(2013,2027))
K=[-.05,-.03,-.015,-.005,.005,.015,.03,.05];VR=[('RAIN','Rainfall','mm per year',[-150,-75,-30,-10,10,30,75,150]),('NDVI','NDVI','green vegetation',K),('NDMI','NDMI','moisture',K),('NDWI','NDWI','open water',K),('LST','Daytime LST','°C',[-3,-2,-1,-.5,.5,1,2,3])]
def frame(a):a.set_xlim(B[0]-.1,B[1]+.1);a.set_ylim(B[2]-.1,B[3]+.1);a.set_aspect(ASP);a.axis('off')
def lines(a,lw=.13,kh=.75):
    for n,g in S.items():
        for q in parts(g):a.plot(*q.exterior.xy,color='#6b6a66',lw=lw,zorder=3)
    for q in parts(ALL):a.plot(*q.exterior.xy,color='#1a1a19',lw=lw*2.6,zorder=4)
    for q in parts(S['Khartoum']):a.plot(*q.exterior.xy,color='#e0001b',lw=kh,zorder=5)
cls=lambda v,br:np.where(IN,v,0)   # classes 1-9 were set in scripts/gee_sudan_2013.js with the limits above; 10 = no data
_a=pd.read_csv('data/sudan_state_change_2013_2026.csv');_a=_a[_a.state!='Abyei PCA'];A={v:_a[_a.variable==v].pivot(index='state',columns='year',values='change') for v,*_ in VR}   # state means of the change
if __name__=='__main__':
    FW,FH=7.6,5.80;fig=plt.figure(figsize=(FW,FH));w=.688;h=w/1.111;px=.700;py=.640;top=FH-.80;X0=[.30,4.09];T=lambda x,y,s,**k:fig.text(x/FW,y/FH,s,**k)
    T(FW/2,FH-.01,'Sudan, 2013–2026: change from the mean of the ten years before the war',ha='center',va='top',fontsize=11,fontweight='bold')
    for b in(0,1):
        for j,(v,n,u,br) in enumerate(VR):
            T(X0[b]+j*px+w/2,FH-.52,n,ha='center',va='center',fontsize=8,fontweight='bold',color=MAIN[v]);T(X0[b]+j*px+w/2,FH-.66,u,ha='center',va='center',fontsize=6,color='#52514e')
            for i in range(7):
                y=YS[b*7+i];yb=top-(i+1)*py+.01;a=fig.add_axes([(X0[b]+j*px)/FW,yb/FH,w/FW,h/FH]);a.imshow(np.ma.masked_equal(cls(Z[v][b*7+i],br),0),extent=B,cmap=ListedColormap(DIV[v]+[NOD]),norm=BoundaryNorm(np.arange(.5,11),10),aspect='auto',interpolation='nearest',zorder=1);frame(a);lines(a)
                if j==0:T(X0[b]-.04,yb+h/2,str(y),ha='right',va='center',fontsize=8.4,fontweight='bold',color='#a3151a' if y>=2023 else '#1a1a19',rotation=90)
    yl=(top-3*py)/FH;fig.add_artist(mpl.lines.Line2D([(X0[1]-.2)/FW,(X0[1]+5*px)/FW],[yl]*2,color='#c2101a',lw=1.1));T(FW/2,FH-.27,'Khartoum State outlined in red. Red line and red years: war, from April 2023',ha='center',va='center',fontsize=6.8,color='#a3151a')
    for j,(v,n,u,br) in enumerate(VR):
        c=fig.add_axes([(.30+j*1.50)/FW,.20/FH,1.16/FW,.075/FH]);q=mpl.colorbar.ColorbarBase(c,cmap=ListedColormap(DIV[v]),norm=BoundaryNorm(range(10),9),orientation='horizontal',ticks=range(1,9));q.set_ticks([k+1 for k in(0,2,5,7)]);q.set_ticklabels([f'{br[k]:+g}'.replace('-','−').replace('+0.','+0.') for k in(0,2,5,7)]);c.tick_params(labelsize=4.9,length=1.5,pad=1);q.outline.set_linewidth(.4);T(.30+j*1.50+.58,.31,n+(', mm' if v=='RAIN' else ', °C' if v=='LST' else ''),ha='center',va='bottom',fontsize=6.6,fontweight='bold',color=MAIN[v])
    fig.savefig('fig/nSudan.png',facecolor='white',bbox_inches='tight',pad_inches=.03);plt.close(fig)
    # ---- Fig. 3
    D=pd.read_csv('data/dtm_khartoum_flows_2026-10-27.csv');LB=[10,50,100,200];FW,FH=7.6,3.72;fig=plt.figure(figsize=(FW,FH));T=lambda x,y,s,**k:fig.text(x/FW,y/FH,s,**k);mh=1.62;mw=mh*1.111
    FL=[('IDPs from Khartoum','(a) People displaced from Khartoum,\n     by state where they were',['#f9ddd2','#f3b9a0','#e58267','#c8371f','#7a0c1d']),('Returnees','(b) People back in Khartoum,\n     by state they came from',['#deebf5','#a9cbe6','#6fa8d6','#2b6cb0','#08306b'])];FLW={}
    for k,(fl,t,cols) in enumerate(FL):
        y0=1.98-k*1.93;g=D[D.flow.str.startswith(fl)].groupby('state').people.sum().rename({'Aj Jazirah':'Gezira'});FLW[k]=g;a=fig.add_axes([0,y0/FH,mw/FW,(mh-.26)/FH])
        for n,s in S.items():
            for q in parts(s):a.fill(*q.exterior.xy,fc='#1a1a19' if n=='Khartoum' else cols[int(np.digitize(g.get(n,0)/1000,LB))],ec='white',lw=.3,zorder=1)
            if n in g.index and n!='Khartoum' and g[n]>=30000:p=s.representative_point();a.text(p.x,p.y,f'{g[n]/1000:.0f}',ha='center',va='center',fontsize=5.6,color='white' if g[n]>=100000 else '#1a1a19',zorder=6)
        a.fill(*Polygon(HT).exterior.xy,fc=cols[int(np.digitize(g.get('Red Sea',0)/1000,LB))],ec='none',zorder=.9)
        for q in parts(ALL):a.plot(*q.exterior.xy,color='#1a1a19',lw=.5,zorder=4)
        frame(a);T(0,y0+mh-.24,t,fontsize=6.9,fontweight='bold',va='bottom',linespacing=1.1)
        for i,(c,l) in enumerate(zip(cols,('< 10','10–50','50–100','100–200','> 200'))):fig.add_artist(plt.Rectangle(((mw+.02)/FW,(y0+.95-i*.14)/FH),.10/FW,.09/FH,fc=c,transform=fig.transFigure));T(mw+.15,y0+.995-i*.14,l,fontsize=5.4,va='center')
        T(mw+.02,y0+1.10,'thousand',fontsize=5.4)
    C=pd.read_csv('data/winter_cropland_ndvi_by_state_landsat8.csv').pivot(index='state',columns='winter',values='ndvi');WI=list(C.columns);pre=C[WI[:10]].mean(axis=1);rel=100*(C.div(pre,axis=0)-1);rel['post']=rel[WI[10:]].mean(axis=1);rel=rel.sort_values('post')
    a=fig.add_axes([3.55/FW,.30/FH,3.65/FW,(FH-.62)/FH]);M=rel[WI].values;cm=mpl.colors.LinearSegmentedColormap.from_list('n',DIV['NDVI']);a.imshow(M,cmap=cm,vmin=-30,vmax=30,aspect='auto')
    for i in range(len(rel)):
        lo,hi=M[i,:10].min(),M[i,:10].max()
        for j in range(13):a.text(j,i,f'{M[i,j]:+.0f}'.replace('-','−').replace('+0','0').replace('−0','0'),ha='center',va='center',fontsize=5.6,fontweight='bold' if j>9 and not lo<=M[i,j]<=hi else 'normal',color='white' if abs(M[i,j])>21 else '#1a1a19')
    a.set_yticks(range(len(rel)));a.set_yticklabels(rel.index,fontsize=6.4);[(l.set_color('#e0001b'),l.set_fontweight('bold')) for l in a.get_yticklabels() if l.get_text()=='Khartoum'];a.set_xticks(range(13));a.set_xticklabels([x[2:] for x in WI],fontsize=6);a.tick_params(length=0,pad=2);a.axvline(9.5,color='#c2101a',lw=1.3)
    a.set_xticks(np.arange(-.5,13),minor=True);a.set_yticks(np.arange(-.5,len(rel)),minor=True);a.grid(which='minor',color='white',lw=.7);a.tick_params(which='minor',length=0);[q.set_visible(False) for q in a.spines.values()]
    T(2.72,FH-.17,'(c) Winter NDVI of mapped cropland by state, % change from the ten winters before the war',fontsize=6.9,fontweight='bold',va='bottom')
    plt.close(fig)   # the figure itself: state_maps.py
    print(rel.round(1).to_string());o=(M[:,10:]<M[:,:10].min(1,keepdims=True));print('below pre-war range',dict(zip(rel.index,o.sum(1))))
    g=FLW[0].reindex([s for s in rel.index if s!='Khartoum']).fillna(0);print('Spearman with hosted IDPs',st.spearmanr(g,rel.post.drop('Khartoum')),len(g));print(FLW[0].round(0).sort_values().to_dict(),FLW[0].sum(),FLW[1].round(0).sort_values().to_dict(),FLW[1].sum())
    for v,*_ in VR:
        q=A[v];p=q[[2023,2024,2025,2026]].mean(axis=1);o=p.sort_values();print(v,'Khartoum rank from lowest',list(o.index).index('Khartoum')+1,'of',len(o),'Khartoum by year',q.loc['Khartoum'].round(3).to_dict());print('   post mean',o.round(3).to_dict())
        if v!='RAIN':print('   corr of state-year change with rainfall change',round(np.corrcoef(q.values.ravel(),A['RAIN'].values.ravel())[0,1],2),'yearly mean of states',q.mean().round(3).to_dict())
