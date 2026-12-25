"""Accuracy of the active winter cropland map at 200 stratified points read from Sentinel-2 images (10 m).
Stratified estimators with strata that differ from the map classes (Stehman, 2014); 95% CI from the stratified bootstrap.
Usage (from the main folder): python3 scripts/validate_points.py   -> data/validation_accuracy_l8.csv, _s2.csv (Table S13)
ref_*: A active, F field not active, N not farmland; read by an AI model (Claude, Anthropic) from Sentinel-2 images; not field data and not a human reading"""
import sys,pandas as pd,numpy as np
AREA=pd.Series({'lost':343.55,'kept':227.28,'not_active_before':1466.86})   # km2
p=sys.argv[1] if len(sys.argv)>1 else 'data'
d=pd.read_csv(f'{p}/validation_points.csv');g=d.stratum;W=AREA/AREA.sum();n=g.value_counts();w=g.map(W)/g.map(n)
ref={k:(d[f'ref_{k}']=='A').values for k in('2022_23','2023_24','2024_25')}
def stats(m,w):
    o={}
    for k in ref:
        r,q=ref[k],m[k];o[f'OA {k}']=w[r==q].sum()/w.sum();o[f'UA {k}']=w[r&q].sum()/w[q].sum();o[f'PA {k}']=w[r&q].sum()/w[r].sum();o[f'ref area {k}']=w[r].sum()*AREA.sum();o[f'map area {k}']=w[q].sum()*AREA.sum()
    for k in('2023_24','2024_25'):o[f'ref change {k} %']=100*(w[ref[k]].sum()/w[ref['2022_23']].sum()-1);o[f'map change {k} %']=100*(w[m[k]].sum()/w[m['2022_23']].sum()-1)
    a=ref['2023_24']|ref['2024_25'];b=m['2023_24']|m['2024_25'];o['ref change either %']=100*(w[a].sum()/w[ref['2022_23']].sum()-1);o['map change either %']=100*(w[b].sum()/w[m['2022_23']].sum()-1)
    R,M=ref['2022_23']&~a,m['2022_23']&~b;o['UA lost']=w[R&M].sum()/w[M].sum();o['PA lost']=w[R&M].sum()/w[R].sum();o['ref lost km2']=w[R].sum()*AREA.sum()
    return o
def run(name,col,t=0.3):
    m={k:(d[f'{col}_{k}']>t).values for k in ref};e=stats(m,w.values);rg=np.random.default_rng(1);ix=[np.where(g==h)[0] for h in W.index];B=[]
    for _ in range(4000):
        c=np.zeros(len(d))
        for i in ix:np.add.at(c,rg.choice(i,len(i)),1)
        B.append(stats(m,w.values*c))
    B=pd.DataFrame(B);r=pd.DataFrame({'estimate':e,'low':B.quantile(.025),'high':B.quantile(.975)}).loc[list(e)];print('\n'+name,n.to_dict());print(r.round(3).to_string());r.round(3).to_csv(f'{p}/validation_accuracy_{col}.csv');return r
run('Landsat 8 map','l8');run('Sentinel-2 map','s2')
