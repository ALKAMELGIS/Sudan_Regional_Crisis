# Tables of the article and of the supplement, written to tables.json; Figs S1, S3, S4, S5
import json
exec(open('scripts/tests.py').read().split("\nif __name__==")[0])
exec(open('scripts/winters.py').read().split('if __name__')[0].replace('L=pd','WL=pd').replace('L.groupby','WL.groupby').replace(';S=pd',';WS=pd').replace('N=S.pivot','N=WS.pivot'))
mn=lambda s:s.replace('-','−')
def pv(p):return 'p < 0.001' if p<.001 else f'p = {p:.3f}' if p<.1 else f'p = {p:.2f}'
def sg(x,k):
    s=f'{x:+.{k}f}';return mn(s[1:] if float(s)==0 else s)
def cell(r,k):return f'{sg(r[0],k)} ({mn(f"{r[1]:.{k}f}")}, {mn(f"{r[2]:.{k}f}")}); {pv(r[3])}'
T={}
pc=lambda x:'0%' if abs(x)<.005 else mn(f'{100*x:+.0f}%')
def mean(v,z):return V[v,z].loc[LO:'2023-03'].mean()
rows=[]
for v in N4:
    k=1 if v=='LST' else 3;m=lambda x:mn(f'{x:.{k}f}')
    rows.append([v+(' (°C)' if v=='LST' else ''),m(mean(v,'state')),cell(its(V[v,'state']),k),m(mean(v,'cropland')),cell(its(V[v,'cropland']),k),cell(its(V[v,'state'],hi=DH,x=disp),2 if v=='LST' else 4)])
T['main3']=rows
rows=[]
for z in('state','cropland','built-up','other'):
    for v in N4:
        if (v,z) not in V:continue
        k=1 if v=='LST' else 3;y=V[v,z];rows.append([{'state':'Whole state','other':'Other land','cropland':'Cropland','built-up':'Built-up'}[z]+', '+v+(' (°C)' if k==1 else ''),mn(f'{mean(v,z):.{k}f}'),cell(its(y),k),cell(its(y,trend=True),k),cell(its(y,hi=DH,x=disp),2 if k==1 else 4),cell(its(y,hi='2026-10',x=light/100),2 if k==1 else 4)])
y=V['LST','difference'];rows.append(['Cropland minus state, LST (°C)',mn(f'{y.loc[:"2023-03"].mean():.1f}'),cell(its(y),1),cell(its(y,trend=True),1),cell(its(y,hi=DH,x=disp),2),cell(its(y,hi='2026-10',x=light/100),2)]);T['cover']=rows
exec(open('scripts/displacement_tests.py').read().split('if __name__')[0].split('def both')[1].join(['def both','']));rows=[]
for z in('state','cropland','built-up'):
    for v in N4:
        if (v,z) in V:
            k=2 if v=='LST' else 4;a_=both(V[v,z],disp,only=True)['d'];b_=both(V[v,z],disp);c_=both(V[v,z],disp,lo='2023-05',only=True)['d'];rows.append([{'state':'Whole state','cropland':'Cropland','built-up':'Built-up'}[z]+', '+v+(' (°C)' if v=='LST' else ''),cell(a_,k),cell(b_['d'],k),cell(b_['k'],k-1),cell(c_,k)])
T['h3']=rows
# Sentinel-2
D=pd.read_csv('data/monthly_indices_state_cropland.csv');S=per(pd.read_csv('data/s2_state_cover_monthly_2018_2026.csv',index_col=0));D['p']=pd.PeriodIndex([f'{y}-{m:02d}' for y,m in zip(D.year,D.month)],freq='M');nw={z:D[D['index']=='NDWI'].set_index('p')[z] for z in('state','cropland')}
rows=[]
for z,v,s in(('state','NDVI',S.all_ndvi),('state','NDMI',S.all_ndmi),('state','NDWI',nw['state']),('cropland','NDVI',S.crop_ndvi),('cropland','NDMI',S.crop_ndmi),('cropland','NDWI',nw['cropland']),('built-up','NDVI',S.built_ndvi),('built-up','NDMI',S.built_ndmi)):
    rows.append([{'state':'Whole state','cropland':'Cropland','built-up':'Built-up'}[z]+', '+v,cell(its(s,lo='2019-01'),3),cell(its(V[v,z],lo='2019-01'),3),cell(its(s,lo='2019-01',hi=DH,x=disp),4),f"{s.loc['2019-01':HI].corr(V[v,z]):.2f}"])
T['s2']=rows
# robustness
y=V['NDVI','cropland'];d=V['LST','difference'];rows=[];R_=lambda n,r,k:rows.append([n,str(r[4]),cell(r,k)])
R_('Cropland NDVI, April 2013–November 2026 (main)',its(y),3);R_('  with a linear trend',its(y,trend=True),3);R_('  to December 2024',its(y,hi='2024-12'),3);R_('  to December 2025, without the dry year 2026',its(y,hi='2025-12'),3);R_('  from January 2019',its(y,lo='2019-01'),3);R_('  PERSIANN-CDR rainfall, to March 2026',its(y,hi='2026-03',rain='cdr'),3);R_('  IMERG rainfall, 2017–October 2026',its(y,hi='2026-10',rain='imerg'),3)
wi=y[y.index.month.isin([11,12,1,2,3])];R_('  irrigated season only (November–March)',its(wi),3)
NS={};exec(open('scripts/landsat_lst.py').read().split('if __name__')[0],NS);lst=NS['lst']
R_('LST, cropland minus state (°C), main',its(d),1);R_('  with a linear trend',its(d,trend=True),1);R_('  from January 2019',its(d,lo='2019-01'),1);R_('  from January 2019 with a linear trend',its(d,lo='2019-01',trend=True),1)
for th,n in((8,'  cold-cell limit 8 °C'),(12,'  cold-cell limit 12 °C'),(0,'  no cold-cell limit')):q=lst(th)[0];R_(n,its(q.cropland-q.state),1)
R_('LST of the whole state (°C), main',its(V['LST','state']),1);R_('  with a linear trend',its(V['LST','state'],trend=True),1);R_('  from January 2019',its(V['LST','state'],lo='2019-01'),1);R_('  to December 2024',its(V['LST','state'],hi='2024-12'),1)
for th,n in((8,'  cold-cell limit 8 °C'),(12,'  cold-cell limit 12 °C'),(0,'  no cold-cell limit')):R_(n,its(lst(th)[0].state),1)
T['robust']=rows
sa=pd.read_csv('data/sudan_state_change_2013_2026.csv');sa=sa[(sa.state!='Abyei PCA')&(sa.year>=2023)].groupby(['variable','state']).change.mean().unstack(0);cw=pd.read_csv('data/winter_cropland_ndvi_by_state_landsat8.csv').pivot(index='state',columns='winter',values='ndvi');cw=100*(cw.iloc[:,10:].mean(axis=1)/cw.iloc[:,:10].mean(axis=1)-1)
T['sudan']=[[s_,sg(sa.RAIN[s_],0),sg(sa.NDVI[s_],3),sg(sa.NDMI[s_],3),sg(sa.NDWI[s_],3),sg(sa.LST[s_],1),pc(cw[s_]/100)] for s_ in sorted(sa.index,key=lambda q:cw[q])]
FO=[(b,its(y,hi='2023-03',brk=f'{b}-05'),its(y,hi='2023-03',brk=f'{b}-05',trend=True),its(d,hi='2023-03',brk=f'{b}-05')) for b in range(2015,2023)];T['false']=[[f'May {b}',cell(a,3),cell(c,3),cell(e,1)] for b,a,c,e in FO]+[['May 2023, observed',cell(its(y),3),cell(its(y,trend=True),3),cell(its(d),1)]]
# winters
N=tab();p=N.iloc[:10].mean();C5=['Khartoum','River Nile','Northern','RN+N','Gezira'];
T['states']=[[w]+[f'{N.loc[w,c]:,.0f}' for c in C5] for w in N.index]+[['Mean of ten winters']+[f'{p[c]:,.0f}' for c in C5]]+[['Change, '+w]+[pc(N.loc[w,c]/p[c]-1) for c in C5] for w in N.index[10:]]
Q=WL.pivot(index='winter',columns='locality',values='gt_0.30');C7=['Jebel Awlia','Sharg An Neel','Bahri','Karrari','Um Durman','Um Bada','Khartoum'];p=Q.iloc[:10].mean()
T['loc']=[[w]+[f'{Q.loc[w,c]:.0f}' for c in C7] for w in Q.index]+[['Mean of ten winters']+[f'{p[c]:.0f}' for c in C7]]+[['Change, '+w]+[pc(Q.loc[w,c]/p[c]-1) for c in C7] for w in Q.index[10:]]
rows=[]
for c,n in(('gt_0.30','90th percentile > 0.30 (main)'),('gt_0.25','90th percentile > 0.25'),('gt_0.35','90th percentile > 0.35'),('gt_0.40','90th percentile > 0.40'),('median_gt_0.30','Winter median > 0.30'),('no_mask_gt_0.30','No cropland mask (all land except trees and water), 90th percentile > 0.30')):q=WL.groupby('winter')[c].sum();b=q.iloc[:10].mean();rows.append([n,f'{b:.0f}']+[f'{x:.0f}' for x in q.iloc[10:]]+[pc(q.iloc[10:12].mean()/b-1)])
a=pd.read_csv('data/winter_active_cropland.csv').groupby('season')['ndvi_gt_0.3_km2'].sum();b=a.iloc[:5].mean();rows.append(['Sentinel-2, 90th percentile > 0.30 (five pre-war winters)',f'{b:.0f}']+[f'{x:.0f}' for x in a.iloc[5:]]+[pc(a.iloc[5:7].mean()/b-1)]);T['sens']=rows
# lags
rows=[]
for v in N4:
    for l in range(4):
        r=[v,str(l)]
        for lim in(HI,'2025-12'):
            z=V[v,'state'].loc[LO:lim];x=Rn.chirps.shift(l).reindex(z.index);q=pd.concat([x,z],axis=1).dropna();a=tst(z,x);r+=[mn(f'{a[0]:.2f}')+'; '+pv(a[1]),mn(f'{g(q.iloc[:,0]).corr(g(q.iloc[:,1])):.2f}')+'; '+pv(hac(z,x))]
        rows.append(r)
T['lags']=rows
# returnee panel, seven localities, eleven dates
RT=pd.read_csv('data/returnees.csv').drop(columns='snapshot');ms=[P(x) for x in('2025-11','2025-12','2026-02','2026-03','2026-04','2026-05','2026-06','2026-07','2026-08','2026-09','2026-10')];loc=list(RT.columns);rows=[]
def dm(M):return M-M.mean(0)-M.mean(1,keepdims=True)+M.mean()
for c,n in((None,'All land'),('cropland','Cropland'),('built-up','Built-up land')):
    for v in('ndvi','ndmi','ndwi'):
        Y={}
        for l in loc:s=series((L8.locality==l)&((L8.cover==c) if c else ALL),v,.3);r=s.loc[LO:'2023-03'];Y[l]=s-r.groupby(r.index.month).mean().reindex(s.index.month).values
        A=np.array([[Y[l].get(m,np.nan) for l in loc] for m in ms]);ok=~np.isnan(A).any(1);X=RT.values[ok]/1e5;a=dm(A[ok]);b=lambda x:(dm(x)*a).sum()/(dm(x)**2).sum();b0=b(X);bs=np.array([b(X[:,list(q)]) for q in itertools.permutations(range(7))]);rows.append([n+', '+v.upper(),str(int(ok.sum()*7)),sg(b0,4),f'{mn(f"{np.percentile(bs,2.5):.4f}")} to {mn(f"{np.percentile(bs,97.5):.4f}")}',f'{np.mean(abs(bs)>=abs(b0)-1e-12):.2f}'])
T['panel']=rows
AN=pd.read_csv('data/change_may_oct_2013_2026.csv').pivot(index='year',columns='index');T['mayoct']=[[str(y)]+[sg(AN['state_change','RAIN'][y],0)]+[sg(AN[c,v][y],1 if v=='LST' else 3) for v in N4 for c in('state_change','cropland_change')] for y in AN.index]
json.dump(T,open('data/tables.json','w'),ensure_ascii=False,indent=0)
for k in('main3','cover','s2','robust','false','sens','panel'):print(k);[print('  ',r) for r in T[k]]
# ---- figures
import matplotlib as mpl,matplotlib.pyplot as plt
mpl.rcParams.update({'font.family':'Liberation Sans','font.size':8,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#8a8a86','axes.linewidth':.6,'axes.titlesize':8.6,'axes.titleweight':'bold','axes.titlelocation':'left','legend.frameon':False,'savefig.dpi':300})
B=per(pd.read_csv('data/s2_band8_band8a_check.csv',index_col=0));fig,ax=plt.subplots(1,2,figsize=(7.3,2.8),gridspec_kw=dict(wspace=.28))
for a,(v,c,t) in zip(ax,(('NDVI','v','(a) NDVI'),('NDMI','m','(b) NDMI'))):
    x=np.arange(48);o=[i for i in range(48)]
    for q,cl,lb,lw,ls in((V[v,'state'].reindex(B.index),'#1a1a19','Landsat 8',1.8,'-'),(B[c+'8a'],'#2f7fbd','Sentinel-2, narrow band 8A',1.4,'-'),(B[c+'8'],'#d9661f','Sentinel-2, broad band 8',1.4,(0,(3,1.5)))):
        w_=q.values.astype(float);
        for j in range(0,48,12):a.plot(x[j:j+12],w_[j:j+12],color=cl,lw=lw,ls=ls,label=lb if j==0 else None)
    a.set_xticks([5.5,17.5,29.5,41.5]);a.set_xticklabels(['2020','2021','2022','2024']);a.set_title(t+', state mean');[a.axvline(k-.5,color='#d5d3cc',lw=.6) for k in(12,24,36)];a.tick_params(length=2)
ax[0].legend(fontsize=6.8,loc='upper left',ncol=1);ax[0].set_ylim(.06,.25);fig.savefig('fig/fS1.png',bbox_inches='tight',facecolor='white');plt.close(fig)
fig,ax=plt.subplots(1,3,figsize=(7.8,2.6),gridspec_kw=dict(wspace=.5));a=ax[0];z=V['NDVI','state'].loc[LO:HI];raw_,ds=[],[]
for l in range(5):x=Rn.chirps.shift(l).reindex(z.index);q=pd.concat([x,z],axis=1).dropna();raw_.append(q.corr().iloc[0,1]);ds.append(g(q.iloc[:,0]).corr(g(q.iloc[:,1])))
a.plot(range(5),raw_,'-o',color='#2f7fbd',lw=1.6,ms=4.5,mec='white');a.plot(range(5),ds,'-o',color='#c96a1b',lw=1.6,ms=4.5,mec='white');a.text(1.5,.84,'Monthly values',color='#2f7fbd',fontsize=7);a.text(2.2,.40,'Season\nremoved',color='#c96a1b',fontsize=7);a.axhline(0,color='#8a8a86',lw=.6);a.set_ylim(-.3,.95);a.set_xticks(range(5));a.set_xlabel('Rainfall lag (months)');a.set_ylabel('Correlation with NDVI (r)');a.set_title('(a) NDVI and rainfall')
j=Rn.chirps[Rn.index.month.isin([6,7,8,9])];rs=YR(j).sum().loc[2013:]
for a,z_,t in((ax[1],'state','(b) Whole state'),(ax[2],'cropland','(c) Mapped cropland')):
    s=V['NDVI',z_];s=s[s.index.month.isin([9,10])];ny=YR(s).mean();b=ny.loc[:2022];k=np.polyfit(rs.loc[2013:2022],b,1);xx=np.array([60,270]);a.plot(xx,np.polyval(k,xx),color='#8a8a86',lw=1);print(t,'r pre-war',np.corrcoef(rs.loc[2013:2022],b)[0,1],'residuals',(ny-np.polyval(k,rs)).round(3).to_dict())
    for y_ in ny.index:a.plot(rs[y_],ny[y_],'o',color='#a8431f' if y_>=2023 else '#2f7fbd',ms=5,mec='white',mew=.7);a.annotate(str(y_)[2:],(rs[y_],ny[y_]),xytext=(4,2),textcoords='offset points',fontsize=6.4)
    a.set_xlabel('June–September rainfall (mm)');a.set_ylabel('September–October NDVI');a.set_title(t);a.set_xlim(50,285)
ax[1].legend(handles=[mpl.lines.Line2D([],[],marker='o',ls='',color='#2f7fbd',label='Before the war'),mpl.lines.Line2D([],[],marker='o',ls='',color='#a8431f',label='After onset')],fontsize=6.4,loc='lower right');fig.savefig('fig/fS3.png',bbox_inches='tight',facecolor='white');plt.close(fig)
fig,ax=plt.subplots(1,3,figsize=(7.8,2.6),gridspec_kw=dict(wspace=.5))
for a,i,t,yl in((ax[0],1,'(a) Cropland NDVI','Change after onset'),(ax[1],2,'(b) The same with a trend','Change after onset'),(ax[2],3,'(c) LST, cropland − state','Change (°C)')):
    obs=its(y) if i==1 else its(y,trend=True) if i==2 else its(d)
    for k,q in enumerate([f[i] for f in FO]+[obs]):cc='#a8431f' if k==8 else '#8d9a94';a.plot([k,k],q[1:3],color=cc,lw=1.6);a.plot(k,q[0],'o',color=cc,ms=5,mec='white',mew=.6)
    a.axhline(0,color='#6b6a66',lw=.6);a.set_xticks(range(9));a.set_xticklabels(range(2015,2024),rotation=90,fontsize=6.8);a.get_xticklabels()[-1].set_color('#a8431f');a.set_title(t);a.set_ylabel(yl);a.yaxis.set_major_formatter(lambda v,p:mn(f'{v:g}'))
fig.savefig('fig/fS4.png',bbox_inches='tight',facecolor='white');plt.close(fig)
fig,a=plt.subplots(figsize=(6.4,2.6));x=[p.year+(p.month-.5)/12 for p in disp.loc['2022-01':].index];a.plot(x,disp.loc['2022-01':],color='#a8431f',lw=1.8);a.plot(DD.date.dt.year+(DD.date.dt.dayofyear-.5)/365,DD.people/1e6,'o',color='#a8431f',ms=3.2,mec='white',mew=.4);a.set_ylabel('People displaced (million)');a.set_title('(a) People displaced from Khartoum State');a.set_xlim(2022,2026.9);a.set_xticks(range(2022,2027));plt.close(fig)
fig,ax=plt.subplots(1,2,figsize=(7.4,2.6),gridspec_kw=dict(wspace=.26));a=ax[0];a.plot(x,disp.loc['2022-01':],color='#a8431f',lw=1.6);a.plot(DD.date.dt.year+(DD.date.dt.dayofyear-.5)/365,DD.people/1e6,'o',color='#a8431f',ms=3.2,mec='white',mew=.4);rt=RT.sum(axis=1)/1e6;a.plot([m.year+(m.month-.5)/12 for m in ms],rt,'-o',color='#2b77b8',lw=1.6,ms=4,mec='white');a.text(2024.1,3.95,'Displaced from the state',color='#a8431f',fontsize=7);a.text(2024.9,2.35,'Returnees',color='#2b77b8',fontsize=7);a.set_ylim(0,4.4);a.set_ylabel('Million people');a.set_title('(a) Displacement and return');a.set_xlim(2022,2026.95);a.set_xticks(range(2022,2027))
a=ax[1];q=light.loc['2022-01':];a.plot([p.year+(p.month-.5)/12 for p in q.index],q,color='#4b4a45',lw=1.6);a.set_ylabel('Night light (mean of 2022 = 100)');a.set_ylim(0,140);a.set_title('(b) Night light, lit area of the state');a.set_xlim(2022,2026.95);a.set_xticks(range(2022,2027));[b.axvline(2023.29,color='#a3151a',lw=.8) for b in ax];fig.savefig('fig/fS5.png',bbox_inches='tight',facecolor='white')
