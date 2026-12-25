# H3 with all dated values (80 values, monthly means by linear interpolation between dates), April 2013 - October 2026; onset and displacement in one model
exec(open('scripts/core.py').read())
DP=disp
def both(y,x,lo=LO,hi='2026-10',only=False,trend=False):
    y=y.loc[lo:hi].dropna();X=pd.DataFrame({'d':x.reindex(y.index)});
    if not only:X['k']=(y.index>=P('2023-05')).astype(float)
    for l in(0,1,2):X[f'r{l}']=(Rn['chirps'].shift(l)/10).reindex(y.index)
    if trend:X['t']=[p.ordinal/12 for p in y.index]
    X=pd.concat([X,pd.get_dummies(X.index.month,drop_first=True,prefix='m').set_index(X.index).astype(float)],axis=1);f=sm.OLS(y,sm.add_constant(X)).fit(cov_type='HAC',cov_kwds=dict(maxlags=6,use_correction=True),use_t=True);c=f.conf_int();o={'d':(f.params.d,*c.loc['d'],f.pvalues.d,int(f.nobs))}
    if not only:o['k']=(f.params.k,*c.loc['k'],f.pvalues.k)
    return o
if __name__=='__main__':
    m=DD.date.dt.to_period('M').nunique();print('months with value',m,DP.loc['2023-04':].round(2).to_dict())
    k=(DP.index>=P('2023-05')).astype(float);print('r onset-displaced',np.corrcoef(k,DP)[0,1],'VIF',1/(1-np.corrcoef(k,DP)[0,1]**2))
    g=lambda t:' '.join(f'{x:+.4f}' for x in t[:3])+f' p={t[3]:.3g}'
    for z in('state','cropland','built-up'):
        for v in('NDVI','NDMI','NDWI','LST'):
            if (v,z) in V:
                y=V[v,z];a=both(y,DP,only=True);b=both(y,DP);post=both(y,DP,lo='2023-05',only=True);print(f'{v:5}{z:9} alone {g(a["d"])} n={a["d"][4]} | joint: displaced {g(b["d"])}, onset {g(b["k"])} | after onset only {g(post["d"])} n={post["d"][4]}')
