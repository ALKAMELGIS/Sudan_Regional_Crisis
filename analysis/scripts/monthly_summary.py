# Monthly anomalies of the state and of mapped cropland from the ten-year reference April 2013 - March 2023 (Fig. S2)
exec(open('scripts/base.py').read());exec(open('scripts/core.py').read());exec(open('scripts/index_colors.py').read())
MN='J F M A M J J A S O N D'.split();YS=list(range(2013,2027));VS=['NDVI','NDMI','NDWI','LST'];CMV={v:LinearSegmentedColormap.from_list(v,DIV[v]) for v in DIV};lim={'NDVI':.06,'NDMI':.06,'NDWI':.06,'LST':7};out=[]
fig,ax=plt.subplots(4,2,figsize=(7.4,9.3));fig.subplots_adjust(left=.065,right=.915,top=.965,bottom=.02,hspace=.25,wspace=.08)
for i,v in enumerate(VS):
    for j,z in enumerate(('state','cropland')):
        a=ax[i,j];s=V[v,z].reindex(ex('2013-01','2026-12'));ref=s.loc['2013-04':'2023-03'];gm=ref.groupby(ref.index.month);b,lo,hi=gm.mean(),gm.min(),gm.max();A=(s-b.reindex(s.index.month).values).values.reshape(14,12);O=s.values.reshape(14,12);cm=CMV[v]
        a.imshow(A,cmap=cm,vmin=-lim[v],vmax=lim[v],aspect='auto');a.set_xticks(range(12));a.set_xticklabels(MN);a.set_yticks(range(14));a.set_yticklabels(YS if j==0 else []);a.tick_params(length=0,labelsize=6.8)
        for y in range(14):
            for m in range(12):
                x=A[y,m];war_=(y>10 or (y==10 and m>2))
                if np.isnan(x):a.add_patch(plt.Rectangle((m-.5,y-.5),1,1,fc='#e4e4e1',ec='none'));continue
                e=war_ and (O[y,m]<lo[m+1] or O[y,m]>hi[m+1]);a.text(m,y,(f'{x:+.1f}' if v=='LST' else f'{1000*x:+.0f}').replace('-','−'),ha='center',va='center',fontsize=5.2,fontweight='bold' if e else 'normal',color='white' if abs(x)>.72*lim[v] else '#1a1a19');out.append((v,z,2013+y,m+1,x,e,war_))
        a.set_xticks(np.arange(-.5,12),minor=True);a.set_yticks(np.arange(-.5,14),minor=True);a.grid(which='minor',color='white',lw=.6);a.tick_params(which='minor',length=0);a.plot([-.5,2.5,2.5,11.5],[10.5,10.5,9.5,9.5],color='#c21f1f',lw=1.6)
        a.set_title(f"({'abcdefgh'[2*i+j]}) {'Daytime LST (°C)' if v=='LST' else v+' (× 1000)'}, {'whole state' if z=='state' else 'mapped cropland'}",loc='left',fontsize=8,fontweight='bold',color=MAIN[v],pad=3);[q.set_visible(False) for q in a.spines.values()]
for i,v in enumerate(VS):
    p=ax[i,1].get_position();c=fig.add_axes([.928,p.y0,.010,p.height]);l=lim[v];b=mpl.colorbar.ColorbarBase(c,cmap=CMV[v],norm=mpl.colors.Normalize(-l,l),ticks=[-l,0,l]);b.set_ticklabels([(f'{x:+.0f}' if v=='LST' else f'{1000*x:+.0f}').replace('-','−').replace('+0','0') for x in(-l,0,l)]);c.tick_params(labelsize=6.4,length=2);b.outline.set_linewidth(.4)
save(fig,'mCal');o=pd.DataFrame(out,columns=['v','z','y','m','an','ext','war']);o.drop(columns='war').round(5).to_csv('data/monthly_anomalies.csv',index=False);c=o[(o.z=='cropland')&(o.v=='NDVI')];w=c[c.war&((c.y>2023)|(c.m>=6))]
print('cropland NDVI from Jun 2023: below',(w.an<0).sum(),'of',len(w),'outside range',w.ext.sum());print('by year',c.groupby('y').an.mean().round(3).to_dict());print('Apr-Dec 2023',c[(c.y==2023)&(c.m>=4)].an.mean(),'Aug22-Mar23',c[((c.y==2022)&(c.m>=8))|((c.y==2023)&(c.m<4))].an.mean());n=c[c.war&c.m.isin([11,12,1,2,3])];print('Nov-Mar after onset',n.an.mean(),n.an.min(),n.an.max(),len(n),'first months',c[(c.y==2023)][['m','an']].round(3).values.tolist())
