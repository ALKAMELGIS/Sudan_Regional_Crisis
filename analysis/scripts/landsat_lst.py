# Landsat 8 daytime LST (about 10:00 local time): monthly state and cropland means and the maps of Figs 7 and 9
# Input data/lst_landsat8_pixels.npz: one byte per map cell and month, 1-255 = 15-65 degC, 0 = no data (scripts/gee_landsat_lst.js)
import numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
z=np.load('data/lst_landsat8_pixels.npz');raw=z['raw'];per=pd.PeriodIndex(z['per'],freq='M');mm=z['mm']
idx=np.nonzero(mm)[0];crop=mm[idx]>100;X=np.where(raw==0,np.nan,15+50*(raw.astype(float)-1)/254);mon,yr=per.month.values,per.year.values;REF=np.asarray(per<=pd.Period('2023-03','M'))
def lst(thr=10):
    Y=X.copy()
    if thr:                       # residual cloud: cells more than thr degC below the 2013-2026 median of the same calendar month
        for m in range(1,13):q=mon==m;t=Y[q];t[t<np.nanmedian(X[q],0)-thr]=np.nan;Y[q]=t
    C=np.full((12,X.shape[1]),np.nan)
    for m in range(1,13):q=(mon==m)&REF;C[m-1]=np.where(np.isfinite(Y[q]).sum(0)>=3,np.nanmean(Y[q],0),np.nan)
    A=Y-C[mon-1];v=np.isfinite(A)  # means are pre-war climatology + mean anomaly, so gaps do not shift them
    r=pd.DataFrame({'state':np.nanmean(A,1)+np.nanmean(C,1)[mon-1],'cropland':np.nanmean(A[:,crop],1)+np.nanmean(C[:,crop],1)[mon-1],'valid_state':v.mean(1),'valid_cropland':v[:,crop].mean(1)},index=per)
    r.loc[r.valid_state<.5,['state','cropland']]=np.nan;r.loc[r.valid_cropland<.5,'cropland']=np.nan;return r,A,Y
if __name__=='__main__':
    r,A,Y=lst();r.index.name='month';r.round(4).to_csv('data/lst_landsat8_monthly_2013_2026.csv');print(r.tail(3),r.state.isna().sum())
    g=np.full((len(per),149*260),np.nan,'f4');g[:,idx]=Y;d=np.full((14,149*260),np.nan,'f4')
    for y in range(2013,2027):q=(yr==y)&(mon>=5)&(mon<=10);d[y-2013,idx]=np.where(np.isfinite(A[q]).sum(0)>=3,np.nanmean(A[q],0),np.nan)
    np.savez_compressed('data/lst_landsat8_maps.npz',months=[str(p) for p in per],LST=g.reshape(-1,149,260).astype('f2'),D_LST=d.reshape(-1,149,260).astype('f2'))
