# All tests of the article: H1 rainfall, H2 war, H3 displacement (Tables 3-4, S1-S6)
exec(open('scripts/core.py').read())
g=lambda s:s-s.groupby(s.index.month).transform('mean');N4=['NDVI','NDMI','NDWI','LST'];YR=lambda s:s.groupby(s.index.year)
def hac(y,x):
    q=pd.concat([y,x],axis=1).dropna();X=pd.concat([q.iloc[:,1],pd.get_dummies(q.index.month,drop_first=True).set_index(q.index).astype(float)],axis=1);X.columns=map(str,X.columns);return sm.OLS(q.iloc[:,0],sm.add_constant(X)).fit(cov_type='HAC',cov_kwds=dict(maxlags=6,use_correction=True),use_t=True).pvalues.iloc[1]
if __name__=='__main__':
    print('== H1');j=Rn.chirps[Rn.index.month.isin([6,7,8,9])];js=YR(j).sum();print('Jun-Sep rain',js.round(0).to_dict(),'mean 2013-22',js.loc[2013:2022].mean(),(100*(js.loc[2023:]/js.loc[2013:2022].mean()-1)).round(0).to_dict())
    for v in N4:
        y=V[v,'state'].loc[LO:HI]
        for lim in(HI,'2025-12'):
            z=y.loc[:lim];o=[]
            for l in range(4):x=Rn.chirps.shift(l).reindex(z.index);q=pd.concat([x,z],axis=1).dropna();a=tst(z,x);o.append((l,round(a[0],2),'%.2g'%a[1],round(a[2]),'| no season',round(g(q.iloc[:,0]).corr(g(q.iloc[:,1])),2),'%.2g'%hac(z,x)))
            print(v,lim,o)
    f=its(V['NDVI','state'])[6];print('rain coefficients per 10 mm',f.params[['r0','r1','r2']].round(4).to_dict(),f.pvalues[['r0','r1','r2']].round(4).to_dict(),'joint p',f.f_test('r0=0,r1=0,r2=0').pvalue)
    print('index pairs',{(a,b):tuple(np.round(tst(V[a,'state'].reindex(W),V[b,'state'].reindex(W)),3)) for i,a in enumerate(N4) for b in N4[:i]})
    print('== H2')
    for z in('state','cropland','built-up','other'):
        for v in N4:
            if (v,z) in V:k=2 if v=='LST' else 4;print(v,z,F(its(V[v,z]),k),'| trend',F(its(V[v,z],trend=True),k),'| 2019-',F(its(V[v,z],lo='2019-01'),k))
    print('LST difference',F(its(V['LST','difference']),2),'| trend',F(its(V['LST','difference'],trend=True),2),'| 2019',F(its(V['LST','difference'],lo='2019-01'),2));q=V['LST','difference'];print('  mean',q.loc[:'2023-03'].mean(),q.loc['2023-05':].mean())
    y=V['NDVI','cropland'];print('to Dec 2024',F(its(y,hi='2024-12')),'| to Dec 2025',F(its(y,hi='2025-12')))
    for r_,hi in(('cdr','2026-03'),('imerg','2026-10')):print(r_,F(its(y,hi=hi,rain=r_)))
    print('placebo NDVI crop',[(b,F(its(y,hi='2023-03',brk=b))) for b in [f'{k}-05' for k in range(2015,2023)]]);print('placebo with trend',[(b,round(its(y,hi='2023-03',brk=b,trend=True)[0],4)) for b in [f'{k}-05' for k in range(2015,2023)]])
    print('placebo LST diff',[(b,round(its(V['LST','difference'],hi='2023-03',brk=b)[0],2)) for b in [f'{k}-05' for k in range(2015,2023)]])
    print('crop NDVI by year Apr-Nov',YR(y[y.index.month.isin(range(4,12))]).mean().round(3).to_dict())
    print('== H3');print('r onset-displaced',np.corrcoef(war.loc[:DH],disp)[0,1])
    for z in('state','built-up','cropland'):
        for v in N4:
            if (v,z) in V:k=2 if v=='LST' else 4;print(v,z,'disp',F(its(V[v,z],hi=DH,x=disp),k),'| light/100',F(its(V[v,z],hi='2026-10',x=light/100),k),'| disp+trend',F(its(V[v,z],hi=DH,x=disp,trend=True),k))
    for z in('state','built-up','cropland'):
        s=V['NDVI',z];a=np.array([s.get(P(f'2024-{m:02d}'),np.nan) for m in range(1,13)]);b=np.array([s.get(P(f'2023-{m:02d}'),np.nan) for m in range(1,13)]);o=np.isfinite(a+b);print('2024 vs 2023',z,round((a-b)[o].mean(),4),'p',round(st.ttest_rel(a[o],b[o]).pvalue,3),'n',o.sum())
    for a_,b_ in((V['NDVI','state'],disp),(V['NDVI','state'],war)):print('n eff',tst(a_.reindex(b_.index),b_))
    print('== light')
    L_=per(pd.read_csv('data/ntl_index_vnp46a2.csv',index_col=0))
    for a,b in(('2013-04','2022-12'),('2023-01','2023-03'),('2024-03','2025-02'),('2025-11','2026-10')):print(a,b,L_.loc[a:b].mean().round(0).to_dict())
    print(L_.State.loc['2023-03':'2023-09'].round(0).to_dict(),YR(L_).mean().round(0).to_string())
    print('== S2 2019-2026 check')
    D=pd.read_csv('data/monthly_indices_state_cropland.csv');S=pd.read_csv('data/s2_state_cover_monthly_2018_2026.csv',index_col=0);S=per(S);D['p']=pd.PeriodIndex([f'{y}-{m:02d}' for y,m in zip(D.year,D.month)],freq='M')
    s2={'NDVI state':S.all_ndvi,'NDVI cropland':S.crop_ndvi,'NDMI state':S.all_ndmi,'NDMI cropland':S.crop_ndmi,'NDVI built-up':S.built_ndvi,'NDMI built-up':S.built_ndmi}
    for z in('state','cropland'):s2['NDWI '+z]=D[D['index']=='NDWI'].set_index('p')[z]
    for k,y2 in s2.items():v,z=k.split(' ');print(k,F(its(y2,lo='2019-01')),'| disp',F(its(y2,lo='2019-01',hi=DH,x=disp)),'| r with L8',round(y2.loc['2019-01':HI].corr(V[v,z]),2),'L8 2019-',F(its(V[v,z],lo='2019-01')))
