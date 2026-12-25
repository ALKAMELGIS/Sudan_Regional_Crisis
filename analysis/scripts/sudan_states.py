# The same regression for the whole-state means of all 18 states (Landsat 8 indices, Landsat 8 at 5 km); data/sudan_state_monthly_anomaly.csv
exec(open('scripts/core.py').read())
M=pd.read_csv('data/sudan_state_monthly_anomaly.csv');M['p']=pd.PeriodIndex(M.month,freq='M');X_={v:g.pivot(index='p',columns='state',values='anomaly') for v,g in M.groupby('variable')}
if __name__=='__main__':
    x=X_['LST'];print('5 km against 1 km',x.Khartoum.corr(V['LST','state']-V['LST','state'].groupby(V['LST','state'].index.month).transform('mean')))
    print(x.groupby(x.index.year).mean().round(1).T.to_string())
    for v in('NDVI','NDMI','NDWI','LST'):
        r={s:its(X_[v][s],hi='2026-11') for s in X_[v]};o=pd.DataFrame({s:[q[0],q[1],q[2],q[3]] for s,q in r.items()},index=['b','lo','hi','p']).T.sort_values('b');print(v);print(o.round(4).to_string())
    for c in(['River Nile','Northern'],['River Nile','Northern','North Kordofan','White Nile','Gezira','Kassala','Gedaref'],[s for s in x if s!='Khartoum']):
        for v in('LST','NDVI'):d=X_[v].Khartoum-X_[v][c].mean(axis=1);print(v,'Khartoum minus',len(c),F(its(d,hi='2026-11'),3),'|t',F(its(d,hi='2026-11',trend=True),3))
