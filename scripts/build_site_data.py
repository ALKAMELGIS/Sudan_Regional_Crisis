"""Builds data/app.json and data/raster/*.png from the analysis files.
Run from the folder analysis/ :  python3 ../scripts/build_site_data.py"""
import csv,json,os
import numpy as np,pandas as pd
from PIL import Image
from shapely import contains_xy
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
exec(open('scripts/sudan_figure.py').read().split("if __name__=='__main__':")[0]);SUD=dict(ALL=ALL,S=dict(S),Z=Z,B=B)
ring=lambda g,t=.01:[[[round(x,3),round(y,3)] for x,y in q.simplify(t).exterior.coords] for q in parts(g) if q.area>.002]
D={'sudan':ring(ALL),'states':{n:ring(g) for n,g in S.items()}}
# ---- flows
A2=json.load(open('data/sudan_adm2.json'));PC={k:A2['geo'][v][2] for k,v in A2['match'].items()};SP={'SD01':'Khartoum','SD02':'North Darfur','SD03':'South Darfur','SD04':'West Darfur','SD05':'East Darfur','SD06':'Central Darfur','SD07':'South Kordofan','SD08':'Blue Nile','SD09':'White Nile','SD10':'Red Sea','SD11':'Kassala','SD12':'Gedaref','SD13':'North Kordofan','SD14':'Sennar','SD15':'Gezira','SD16':'River Nile','SD17':'Northern','SD18':'West Kordofan'}
RT={r['date']:r for r in json.load(open('data/dtm_returns_by_round.json'))};O=json.load(open('data/dtm_khartoum_origin_by_locality.json'))   # 36 rounds, IDPs whose state of origin is Khartoum by locality
used=sorted({p for r in O for p in r[2]});nm2=pd.read_csv('data/dtm_khartoum_flows_2026-10-27.csv').dropna(subset=['pcode']).set_index('pcode');places={}
for p in used:
    g=A2['geo'][A2['match'][p]];q=nm2.loc[p] if p in nm2.index else None;st=SP[p[:4]];places[p]=[q.locality if q is not None else g[0],st,round(g[2][0],3),round(g[2][1],3)]
json.dump({'source':'IOM DTM Sudan, countrywide mobility updates 1-23, overviews 2-4 and displacement and return snapshots 1-11 (https://dtm.iom.int/sudan). Derived: IDPs whose state of origin is Khartoum, by locality; returnees to Khartoum by state of previous displacement and by locality.','places':places,'idp':[[r[0],[r[2].get(p,0) for p in used]] for r in O],'returns':list(RT.values())},open(os.path.join(OUT,'dtm_flows.json'),'w'),separators=(',',':'))
D['series']=[[r['date'],int(r['people'])] for r in csv.DictReader(open('data/dtm_khartoum_origin_idps.csv'))]
# ---- cropland
w=pd.read_csv('data/winter_active_cropland_landsat8_locality.csv').pivot(index='winter',columns='locality',values='gt_0.30').round(1);D['winters']=list(w.index);D['crop']={c:list(w[c]) for c in w};D['cropState']=[round(x,1) for x in w.sum(axis=1)]
o=pd.read_csv('data/winter_active_cropland_landsat8_2013_2026.csv').pivot(index='winter',columns='state',values='ndvi_gt_0.3_km2').round(0);D['cropOther']={c:[int(x) for x in o[c]] for c in('River Nile','Northern','Gezira')}
q=pd.read_csv('data/winter_lst_cropland_groups.csv').pivot(index='winter',columns='group',values='lst');D['cool']={k:[round(x,2) for x in q[k]-q['not irrigated']] for k in('lost','kept')}
C=pd.read_csv('data/winter_cropland_ndvi_by_state_landsat8.csv').pivot(index='state',columns='winter',values='ndvi');wi=list(C.columns);D['stateNdvi']={s:[round(100*(x/C.loc[s,wi[:10]].mean()-1),1) for x in C.loc[s,wi]] for s in C.index}
# ---- Khartoum
exec(open('scripts/base.py').read());L_={nm[k]:g for k,g in L.items()};D['loc']={n:ring(g,.003) for n,g in L_.items()};D['kst']=ring(ST,.003)
D['grid']=[[round(31+i_[0]//1000*.02,2),round(15+i_[0]%1000*.02,2),*i_[1:4]] for i_ in mp['grid']]
W=json.load(open('data/study_area.json'))['WAT'];D['wat']=[[[round(x,3),round(y,3)] for x,y in r] for f in W for p in f for r in p if len(r)>=4]
v=pd.read_csv('data/validation_points.csv');D['points']=[[r.id,round(r.lon,4),round(r.lat,4),r.ref_2022_23,r.ref_2023_24,r.ref_2024_25,round(r.l8_2022_23,2),round(r.l8_2023_24,2),round(r.l8_2024_25,2)] for r in v.itertuples()]
exec(open('scripts/monthly_pages.py').read().split('def tile(')[0]);months=[str(k) for k in keys];D['months']=months;D['pal']={k.lower():CM[k] for k in CM}
sv={}
for k in('NDVI','NDMI','NDWI','LST'):
    for z in('state','cropland'):x=V[k,z];sv[k.lower()+('C' if z=='cropland' else '')]=[None if (m not in x.index.astype(str)) or not np.isfinite(x[P(m)]) else round(float(x[P(m)]),4 if k!='LST' else 1) for m in months]
sv['rain']=[round(float(Rn.chirps.get(P(m),np.nan)),1) if np.isfinite(Rn.chirps.get(P(m),np.nan)) else None for m in months];sv['light']=[round(float(light[P(m)]),1) if P(m) in light.index and np.isfinite(light[P(m)]) else None for m in months];D['monthly']=sv
a=pd.read_csv('data/ntl_index_vnp46a2.csv',index_col=0);D['lightLoc']={c:[round(float(a[c].get(m,np.nan)),1) if np.isfinite(a[c].get(m,np.nan)) else None for m in months] for c in a.columns if c!='State'}
A=json.load(open('data/tables.json'));D['effect']=A['main3']
# ---- rasters: class 0 outside, 1-9 class, 10 no data; months of a year stacked downwards
R=os.path.join(OUT,'raster');os.makedirs(R,exist_ok=True);sz=0
def put(n,a):
    global sz
    f=os.path.join(R,n+'.png');Image.fromarray(a.astype('u1')).save(f,optimize=True);sz+=os.path.getsize(f)
for k in('NDVI','NDMI','NDWI','LST'):
    for y in range(2013,2027):
        s=np.zeros((149*12,260))
        for m in range(1,13):
            x,_=layer(k,y,m)
            if x is not None:s[(m-1)*149:m*149]=x
        put(f'{k.lower()}_{y}',s)
for y in range(2013,2027):
    s=np.zeros((37*12,61))
    for m in range(1,13):
        t=f'{y}-{m:02d}'
        if t in RK:s[(m-1)*37:m*37]=cls(RG[RK.index(t)],CM['RAIN'][1])
    put(f'rain_{y}',s)
gx2,gy2=np.meshgrid(21.6+(np.arange(344)+.5)*17.2/344,23.4-(np.arange(299)+.5)*14.9/299);inn=contains_xy(SUD['ALL'],gx2,gy2)
for k in('RAIN','NDVI','NDMI','NDWI','LST'):put(f'sudan_{k.lower()}',np.vstack([np.where(inn,SUD['Z'][k][i],0) for i in range(14)]))
exec(open('scripts/index_colors.py').read());D['div']={k.lower():DIV[k] for k in DIV}
N=np.load('data/ntl_eog_periods_state.npz');gxn,gyn=np.meshgrid(31.52+(np.arange(1000)+.5)*2.94/1000,16.74-(np.arange(572)+.5)*1.68/572);ins=contains_xy(ST,gxn,gyn)
for k in('pre','low','now'):
    z=N[k].astype(float);g=np.log(.3)+z/255*(np.log(100)-np.log(.3));c=np.clip(np.floor(1+8*(g-np.log(1))/np.log(60)),1,9);put('light_'+k,np.where(ins,np.where(z==0,1,c),0))
json.dump(D,open(os.path.join(OUT,'app.json'),'w'),separators=(',',':'),allow_nan=False);print('app.json',os.path.getsize(os.path.join(OUT,'app.json'))//1024,'KB; rasters',sz//1024,'KB')
