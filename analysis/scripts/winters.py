# Active winter cropland, 13 winters, Landsat 8 (Tables 4, S4, S5; Fig. 13)
import pandas as pd,numpy as np,statsmodels.api as sm,scipy.stats as st
L=pd.read_csv('data/winter_active_cropland_landsat8_locality.csv');S=pd.read_csv('data/winter_active_cropland_landsat8_2013_2026.csv')
def tab(c='gt_0.30',s='ndvi_gt_0.3_km2'):
    N=S.pivot(index='winter',columns='state',values=s);N['Khartoum']=L.groupby('winter')[c].sum();N['RN+N']=N['River Nile']+N.Northern;return N
if __name__=='__main__':
    for c,s in(('gt_0.30','ndvi_gt_0.3_km2'),('gt_0.40','ndvi_gt_0.4_km2')):
        N=tab(c,s);p=N.iloc[:10].mean();print(c);print(N.round(0).to_string());print('pre',p.round(0).to_dict(),'range Khartoum',N.Khartoum.iloc[:10].min(),N.Khartoum.iloc[:10].max());print((100*(N.iloc[10:]/p-1)).round(1).to_string());print('first two',(100*(N.iloc[10:12].mean()/p-1)).round(1).to_dict(),'three',(100*(N.iloc[10:].mean()/p-1)).round(1).to_dict())
        x=np.r_[np.zeros(10),np.ones(3)];t=np.arange(13)
        for n,r in(('Khartoum / (River Nile+Northern)',np.log(N.Khartoum/N['RN+N']).values),('Khartoum alone',np.log(N.Khartoum).values)):
            for k,X in(('level',np.c_[np.ones(13),x]),('trend',np.c_[np.ones(13),x,t])):q=sm.OLS(r,X).fit();print(n,k,(100*(np.exp(q.params[1])-1)).round(1),(100*(np.exp(q.conf_int()[1])-1)).round(1),'p=%.2g'%q.pvalues[1])
            y=r[:10];print('   false onsets in pre-war winters',{N.index[b]:round(100*(np.exp(sm.OLS(y,np.c_[np.ones(10),(np.arange(10)>=b).astype(float),np.arange(10)]).fit().params[1])-1),0) for b in range(3,8)})
    W=L.pivot(index='winter',columns='locality',values='gt_0.30');p=W.iloc[:10].mean();print((100*(W.iloc[10:]/p-1)).round(0).to_string());ls=(p-W.iloc[10:12].mean());print('share of loss',(100*ls/ls.sum()).round(0).to_dict(),'first two',(100*(W.iloc[10:12].mean()/p-1)).round(0).to_dict())
    print('sensitivity');K=[c for c in L if 'gt' in c]
    for c in K:q=L.groupby('winter')[c].sum();b=q.iloc[:10].mean();print(c,round(b),q.iloc[10:].round(0).tolist(),'first two %.0f%% three %.0f%%'%(100*(q.iloc[10:12].mean()/b-1),100*(q.iloc[10:].mean()/b-1)))
    a=pd.read_csv('data/winter_active_cropland.csv').groupby('season')['ndvi_gt_0.3_km2'].sum();q=L.groupby('winter')['gt_0.30'].sum().loc[a.index];print('Sentinel-2',a.round(0).to_dict(),'r',np.corrcoef(a,q)[0,1],'ratio',(q/a).round(2).to_dict())
    X=pd.read_csv('data/ntl_index_vnp46a2.csv',index_col=0).loc['2024-03':'2025-02',W.columns].mean()-100;print('light loss vs cropland loss',st.spearmanr(X,(W.iloc[10:12].mean()/p-1)))
    R=pd.read_csv('data/returnees.csv');print('returnees vs recovery 25/26',st.spearmanr(R.iloc[-1][list(W.columns)].astype(float).values,(W.iloc[12]/p).values))
