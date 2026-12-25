# Monthly pages, April 2013 - December 2026: rainfall, NDVI, NDMI, NDWI, daytime LST (Figs 6, 7, S6-S8). Rows are years, columns are months
exec(open('scripts/base.py').read());exec(open('scripts/core.py').read());ST=diss(G.values())
exec(open('scripts/locator.py').read());ST=diss(G.values());L={l:diss([g for u,g in G.items() if u//100==l]) for l in nm}
import os
from shapely import contains_xy
Z=np.load('data/khartoum_monthly_landsat8.npz');LZ=np.load('data/lst_landsat8_maps.npz');LK=list(LZ['months']);LG=LZ['LST'].astype('f4');keys=list(Z['months']);RZ=np.load('data/rain_monthly_grid.npz');RK=list(RZ['months']);RG=RZ['mm']
MN=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];YS=list(range(2013,2027))
CM={'RAIN':(['#f7f6f1','#e4eef5','#c9dff0','#a3cbe5','#74b0d8','#4590c4','#2470ae','#114f8d','#08306b'],[1,5,10,20,40,60,80,100]),
'NDVI':(['#f7f3e3','#e6edc3','#c9e2a0','#a0d07f','#6db95f','#3f9c4a','#1e7b37','#0c5a27','#053d1a'],[.08,.10,.12,.14,.17,.22,.30,.40]),
'NDMI':(['#7a4a12','#a9712a','#cfa25a','#e8cf9f','#f3efe9','#d3c6e3','#a78bc6','#75509f','#43216f'],[-.16,-.13,-.11,-.10,-.08,-.06,-.03,.02]),
'NDWI':(['#fbfaf6','#efede6','#e0ddd4','#cbc7bc','#b2ada1','#969186','#79756b','#3f93d6','#0b3f8a'],[-.41,-.37,-.34,-.31,-.28,-.25,-.20,-.10]),
'LST':(['#fff7d6','#fee8a4','#fed26b','#fdae45','#fb8133','#f0502a','#d4231f','#a50f24','#67001f'],[36,39,42,45,48,51,54,57])}
TT={'RAIN':'Monthly rainfall','NDVI':'NDVI – green vegetation','NDMI':'NDMI – moisture in vegetation and soil','NDWI':'NDWI – open water','LST':'Daytime land surface temperature (LST)'}
CB={'RAIN':'Rainfall (mm per month)','NDVI':'NDVI','NDMI':'NDMI','NDWI':'NDWI','LST':'Daytime LST (°C)'};KC={'RAIN':'#2f7fbd','NDVI':'#35913f','NDMI':'#75509f','NDWI':'#1a7ba6','LST':'#cf3a2c'}
H0,W0=149,260;xs=31.52+(np.arange(520)+.5)*2.94/520;ys=16.74-(np.arange(298)+.5)*1.68/298;gx,gy=np.meshgrid(xs,ys);IN=contains_xy(ST,gx,gy);IN1=contains_xy(ST,31.52+(np.arange(W0)+.5)[None,:]*2.94/W0+np.zeros((H0,1)),16.74-(np.arange(H0)+.5)[:,None]*1.68/H0+np.zeros((1,W0)))
jj=np.floor((gx-31.45)/.05).astype(int);ii=np.floor((16.85-gy)/.05).astype(int)
def cls(v,br):return np.where(np.isfinite(v),np.digitize(np.nan_to_num(v),br)+1,10)
def layer(v,y,m):              # class 1-9, 10 = no data, 0 = outside the state
    k=f'{y}-{m:02d}'
    if v=='RAIN':
        if k not in RK:return None,None
        a=cls(RG[RK.index(k)][ii,jj],CM[v][1]);a[~IN]=0;return a,Rn.chirps[k]
    if k not in keys:return None,None
    a=cls(LG[LK.index(k)],CM[v][1]) if v=='LST' else np.where(Z[v][keys.index(k)]==0,10,Z[v][keys.index(k)]);a=a.copy();a[~IN1]=0;return a,V[v,'state'].get(P(k),np.nan)
fmt=lambda v,s:'' if s!=s else (('0' if s<.5 else f'{s:.0f}') if v=='RAIN' else '%.1f'%s if v=='LST' else '%.3f'%s).replace('-','−')
def tile(fig,box,x,cols,war,txt='',nod='#cfcfcf',fs=5.2,lw=.5,msg='no data'):
    a=fig.add_axes(box);a.axis('off');a.set_xlim(31.50,34.48);a.set_ylim(15.07,16.75);a.set_aspect(AS)
    if x is None:
        for q in parts(ST):a.fill(*q.exterior.xy,fc='#f6f6f4',ec='#d3d2cc',lw=.35)
        a.text(32.95,15.82,msg,fontsize=4.2,ha='center',va='center',color='#77756e',linespacing=.95);return
    for q in parts(ST):a.fill(*q.exterior.xy,fc=nod,ec='none',zorder=.5)
    a.imshow(np.ma.masked_equal(x,0),extent=[31.52,34.46,15.06,16.74],cmap=ListedColormap(cols+[nod]),norm=BoundaryNorm(np.arange(.5,11),10),aspect='auto',interpolation='nearest',zorder=1)
    for g in L.values():
        for q in parts(g):a.plot(*q.exterior.xy,color='#4b4a45',lw=.1,zorder=3)
    for q in parts(ST):a.plot(*q.exterior.xy,color='#c2101a' if war else '#1a1a19',lw=lw,zorder=4)
    a.text(34.38,16.60,txt,fontsize=fs,ha='right',va='center',fontweight='bold',color='#1a1a19')
def page(v,out):
    cols,br=CM[v];FW,FH=7.4,6.52;fig=plt.figure(figsize=(FW,FH));x0,px,w,h=.40,.5835,.572,.336;top=FH-.60;py=.378
    fig.text(.5,(FH-.02)/FH,TT[v]+', April 2013–December 2026',ha='center',va='top',fontsize=11,fontweight='bold',color=KC[v])
    for m in range(12):fig.text((x0+m*px+w/2)/FW,(FH-.50)/FH,MN[m],ha='center',va='center',fontsize=8,fontweight='bold')
    for i,y in enumerate(YS):
        yb=top-(i+1)*py+.02;fig.text(.36/FW,(yb+h/2)/FH,str(y),ha='right',va='center',fontsize=8,fontweight='bold',color='#a3151a' if y>=2023 else '#1a1a19')
        for m in range(12):
            x,s=layer(v,y,m+1);k=(y,m+1);msg='not yet\nreleased' if k==(2026,12) else 'before\nLandsat 8' if v!='RAIN' else ''
            if x is None and k<(2013,4) and v=='RAIN':continue
            tile(fig,[(x0+m*px)/FW,yb/FH,w/FW,h/FH],x,cols,k>=(2023,4),'' if x is None else fmt(v,s),'#f3c9cf' if v=='NDWI' else '#cfcfcf',msg=msg)
    yl=lambda i:(top-i*py+.008)/FH;X=lambda m:(x0+m*px-.005)/FW   # line between March and April 2023
    fig.add_artist(mpl.lines.Line2D([.02/FW,X(3),X(3),X(12)],[yl(11),yl(11),yl(10),yl(10)],color='#c2101a',lw=1.0))
    c=fig.add_axes([.30,.17/FH,.42,.075/FH]);q=mpl.colorbar.ColorbarBase(c,cmap=ListedColormap(cols),norm=BoundaryNorm(range(10),9),orientation='horizontal',ticks=range(1,9));q.set_ticklabels([(f'{b:g}' if v in('LST','RAIN') else f'{b:.2f}').replace('-','−') for b in br]);c.tick_params(labelsize=6.4,length=2,pad=1.2);q.outline.set_linewidth(.4)
    fig.text(.29,.21/FH,CB[v],fontsize=7.4,fontweight='bold',ha='right',va='center')
    fig.text(.735,.21/FH,'Red line and red outlines: war, from April 2023',fontsize=6.2,color='#a3151a',va='center')
    locator(fig,0,FH-.50,.50,{'Khartoum':('#c21f1f',None)},fs=3);save(fig,out)
if __name__=='__main__':
    q=np.array([(np.nanmean(RG[i][ii,jj][IN]),Rn.chirps[k]) for i,k in enumerate(RK)]);print('rain grid check r',round(np.corrcoef(q.T)[0,1],4),'max diff',round(abs(q[:,0]-q[:,1]).max(),2))
    MM=pd.read_csv('data/khartoum_map_means.csv',index_col=0)
    for v in('NDVI','NDMI','NDWI'):q=np.array([(MM[v][k],V[v,'state'].get(P(k),np.nan)) for k in keys],float);o=np.isfinite(q).all(1);print(v,'map mean against series r',round(np.corrcoef(q[o].T)[0,1],4))
    for v,o in zip(('RAIN','NDVI','NDMI','NDWI','LST'),('mP0','mP1','mP2','mP3','mP4')):page(v,o)
