# Fig. 11: monthly series and correlation matrix, April 2013 - November 2026
import json,numpy as np,pandas as pd,scipy.stats as st,matplotlib as mpl,matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
mpl.rcParams.update({'font.family':'Liberation Sans','font.size':8,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.6,'axes.edgecolor':'#8a8a86','savefig.dpi':400})

exec(open('scripts/core.py').read());N=len(W);C={'Rain0':Rn.chirps.reindex(W),'Rain1':Rn.chirps.shift(1).reindex(W),'War':war,'Displaced':disp,'Light':light.reindex(W)}
d=pd.DataFrame({v:V[v,'state'].reindex(W) for v in('LST','NDVI','NDMI','NDWI')});d['Rain']=C['Rain0'];d['RainPrev']=C['Rain1'];d['War']=C['War'];d['Displaced']=C['Displaced'];d['Light']=C['Light']
def test(a,b):
    q=pd.concat([a,b],axis=1).dropna();x,y=q.iloc[:,0].values,q.iloc[:,1].values;n=len(x);r=np.corrcoef(x,y)[0,1];ac=lambda z:np.corrcoef(z[1:],z[:-1])[0,1];k=ac(x)*ac(y);ne=min(n,n*(1-k)/(1+k));t=lambda m:2*st.t.sf(abs(r)*np.sqrt((m-2)/(1-r*r)),m-2);return r,t(n),t(ne),ne
R=['LST','NDVI','NDMI','NDWI','Rain'];C=['LST','NDVI','NDMI','NDWI','Rain','RainPrev','War','Displaced','Light']
T={(a,b):test(d[a],d[b]) for a in R for b in C if a!=b}
cm=LinearSegmentedColormap.from_list('r',['#b2182b','#e58267','#f7f7f7','#7aa6d8','#2155a3'])
fig=plt.figure(figsize=(7.4,7.1));x=np.arange(N);mn=lambda v:str(v).replace('-','−')
S=[('LST','LST (°C)','#cf3a2c',(31,61),[40,50,60]),('NDVI','NDVI','#35913f',(.09,.23),[.10,.15,.20]),('NDMI','NDMI','#75509f',(-.13,-.03),[-.12,-.08,-.04]),('NDWI','NDWI','#1a7ba6',(-.38,-.25),[-.36,-.31,-.26]),('Rain','Rain (mm)','#2f7fbd',(0,125),[0,50,100])]
for k,(v,l,c,yl,tk) in enumerate(S):
    a=fig.add_axes([.095,.875-k*.098,.885,.082]);a.axvspan(-.5,119.5,color='#f4f2ec',zorder=0)
    if v=='Rain':a.bar(x,d[v],color=c,width=.75)
    else:
        a.plot(x,d[v],color=c,lw=1.2,marker='o',ms=1.5,mec='white',mew=.2)
        for lo,hi in((0,120),(120,N)):a.plot([lo-.3,hi-.7],[d[v].iloc[lo:hi].mean()]*2,color='#1a1a19',lw=.8,ls=(0,(3,2)))
    a.axvline(119.97,color='#a3151a',lw=1);a.set_xlim(-.6,N-.4);a.set_ylim(*yl);a.set_yticks(tk);a.set_yticklabels([mn(f'{t:g}' if abs(t)>=1 or t==0 else f'{t:.2f}') for t in tk],fontsize=6.8);a.set_ylabel(l,fontsize=7.6);a.yaxis.set_label_coords(-.062,.5);a.set_xticks(range(9,N,12));a.tick_params(length=2)
    a.set_xticklabels([str(2014+q) for q in range(13)] if k==4 else [],fontsize=7)
    if k==0:
        a.set_title('(a) Monthly series, April 2013–November 2026',loc='left',fontsize=9,fontweight='bold',pad=5);a.text(120.5,61.5,'Conflict onset',color='#a3151a',fontsize=7,va='bottom',ha='left')
b=fig.add_axes([.095,.045,.885,.27]);NC={'LST':'LST','NDVI':'NDVI','NDMI':'NDMI','NDWI':'NDWI','Rain':'Rain,\nsame month','RainPrev':'Rain,\nprevious month','War':'War\n(before/after)','Displaced':'People\ndisplaced','Light':'Night\nlight'}
gap={0:0,1:0,2:0,3:0,4:.18,5:.18,6:.36,7:.36,8:.36}
for i,r in enumerate(R[:4]):
    for j,c in enumerate(C):
        X=j+gap[j]
        if r==c:b.add_patch(plt.Rectangle((X,i),.96,.94,fc='#e3e2de',ec='none'));continue
        if c in R and C.index(c)>R.index(r) and c!='Rain':b.add_patch(plt.Rectangle((X,i),.96,.94,fc='#fafaf8',ec='none'));continue
        q,p,pa,ne=T[r,c];sg=pa<.05;b.add_patch(plt.Rectangle((X,i),.96,.94,fc=cm((q+1)/2),ec='#1a1a19' if sg else 'none',lw=1.3 if sg else 0,zorder=3 if sg else 2));w='white' if abs(q)>.7 else '#1a1a19'
        b.text(X+.48,i+.38,mn(f'{q+0:.2f}').replace('−0.00','0.00'),ha='center',va='center',fontsize=9,fontweight='bold' if sg else 'normal',color=w,zorder=4);b.text(X+.48,i+.72,'p < 0.001' if pa<.001 else f'p = {pa:.3f}' if pa<.1 else f'p = {pa:.2f}',ha='center',va='center',fontsize=6,color=w,zorder=4)
b.set_xlim(-.02,9.36);b.set_ylim(4,-.02);b.set_yticks([i+.47 for i in range(4)]);b.set_yticklabels(['LST','NDVI','NDMI','NDWI'],fontsize=8.2);b.xaxis.tick_top();b.set_xticks([j+gap[j]+.48 for j in range(9)]);b.set_xticklabels([NC[c] for c in C],fontsize=7.2);b.tick_params(length=0,pad=2)
for q in b.spines.values():q.set_visible(False)
fig.text(.095,.388,'(b) Correlation of the monthly series (Pearson r)',fontsize=9,fontweight='bold')
fig.savefig('fig/mCorr.png',bbox_inches='tight',facecolor='white')
sg=[(a,b_,round(T[a,b_][0],2),round(T[a,b_][2],3)) for a in R for b_ in C if a!=b_ and T[a,b_][2]<.05];print(sg)
