# Series and test functions used by all scripts: Khartoum State, April 2013 - November 2026, Landsat 8, CHIRPS v3.0
import pandas as pd,numpy as np,statsmodels.api as sm,scipy.stats as st,itertools,json,warnings;warnings.filterwarnings('ignore')
P=lambda s:pd.Period(s,'M');ex=lambda lo,hi:pd.period_range(lo,hi,freq='M');LO,HI='2013-04','2026-11'
def per(d):d.index=pd.PeriodIndex(d.index,freq='M');return d
Rn=per(pd.read_csv('data/rain_monthly_2012_2026.csv',index_col=0))
L8=pd.read_csv('data/landsat8_locality_cover_monthly_2013_2026.csv')
def series(sel,v,mn=.7):      # mean over the clear cells, months with less than mn of the area clear are left out
    q=L8[sel].copy();q['s']=q[v]*q.clear;g=q.groupby('month')[['cells','clear','s']].sum();o=(g.s/g.clear).where(g.clear/g.cells>=mn);o.index=pd.PeriodIndex(o.index,freq='M');return o
ALL=L8.month>'';COV={'state':ALL,'cropland':L8.cover=='cropland','built-up':L8.cover=='built-up','other':L8.cover=='other'}
V={(v.upper(),z):series(s,v) for v in('ndvi','ndmi','ndwi') for z,s in COV.items()}
T_=per(pd.read_csv('data/lst_landsat8_monthly_2013_2026.csv',index_col=0));V['LST','state'],V['LST','cropland']=T_.state,T_.cropland;V['LST','difference']=T_.cropland-T_.state
light=per(pd.read_csv('data/ntl_index_vnp46a2.csv',index_col=0)).State
DD=pd.read_csv('data/dtm_khartoum_origin_idps.csv',parse_dates=['date']);DH='2026-10'   # 80 dated values of IOM DTM (displaced_series.py); daily linear interpolation, monthly means, millions
_s=pd.Series(np.nan,pd.date_range('2013-04-01','2026-10-31'));_s[:'2023-04-14']=0.;_s[DD.date]=DD.people.values/1e6;_s=_s.interpolate(method='time').ffill();disp=_s.groupby(_s.index.to_period('M')).mean()
W=ex(LO,HI);war=pd.Series((W>=P('2023-04')).astype(float),W)
def tst(a,b):                 # Pearson r, p with the effective sample size (Bretherton et al., 1999)
    q=pd.concat([a,b],axis=1).dropna();x,y=q.iloc[:,0].values,q.iloc[:,1].values;n=len(x);r=np.corrcoef(x,y)[0,1];ac=lambda z:np.corrcoef(z[1:],z[:-1])[0,1];k=ac(x)*ac(y);ne=min(n,n*(1-k)/(1+k));return r,2*st.t.sf(abs(r)*np.sqrt((ne-2)/(1-r*r)),ne-2),ne
def its(y,lo=LO,hi=HI,brk='2023-05',x=None,L=6,trend=False,rain='chirps'):   # interrupted time series, Newey-West errors
    y=y.loc[lo:hi].dropna();X=pd.DataFrame(index=y.index);X['k']=(y.index>=P(brk)).astype(float) if x is None else x.reindex(y.index)
    for l in(0,1,2):X[f'r{l}']=(Rn[rain].shift(l)/10).reindex(y.index)
    if trend:X['t']=[p.ordinal/12 for p in y.index]
    X=pd.concat([X,pd.get_dummies(X.index.month,drop_first=True,prefix='m').set_index(X.index).astype(float)],axis=1);ok=X.notna().all(axis=1);f=sm.OLS(y[ok],sm.add_constant(X[ok])).fit(cov_type='HAC',cov_kwds=dict(maxlags=L,use_correction=True),use_t=True);c=f.conf_int().loc['k'];return f.params.k,c[0],c[1],f.pvalues.k,int(f.nobs),y[y.index<P('2023-04')].mean(),f
F=lambda r,k=4:f'{r[0]:+.{k}f} ({r[1]:+.{k}f}, {r[2]:+.{k}f}) p={r[3]:.2g} n={r[4]} pre={r[5]:.{k}f} ({100*r[0]/abs(r[5]):+.0f}%)'
