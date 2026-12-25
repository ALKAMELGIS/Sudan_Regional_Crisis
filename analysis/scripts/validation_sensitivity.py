# Sensitivity of the point validation (Text S5): threshold of the Landsat 8 map, without the four points whose stratum was seen, with high-confidence readings only
import pandas as pd,numpy as np
AREA=pd.Series({'lost':343.55,'kept':227.28,'not_active_before':1466.86});D=pd.read_csv('data/validation_points.csv');Y=['2022_23','2023_24','2024_25'];rows=[]
def one(d,t,w):
    r={y:(d['ref_'+y]=='A').values for y in Y};m={y:(d['l8_'+y]>t).values for y in Y};o={}
    for y in Y:o['OA '+y]=100*w[r[y]==m[y]].sum()/w.sum();o['UA '+y]=100*w[r[y]&m[y]].sum()/w[m[y]].sum();o['PA '+y]=100*w[r[y]&m[y]].sum()/w[r[y]].sum()
    for y in Y[1:]:o['ref '+y]=100*(w[r[y]].sum()/w[r[Y[0]]].sum()-1);o['map '+y]=100*(w[m[y]].sum()/w[m[Y[0]]].sum()-1)
    return o
def run(n,d,t=.3):
    d=d.reset_index(drop=True);g=d.stratum;w=(g.map(AREA)/g.map(g.value_counts())).values;e=one(d,t,w);rg=np.random.default_rng(1);B=[]
    for _ in range(4000):
        c=np.zeros(len(d))
        for h in AREA.index:i=np.where(g==h)[0];np.add.at(c,rg.choice(i,len(i)),1)
        B.append(one(d,t,w*c))
    B=pd.DataFrame(B);rows.append(dict(variant=n,points=len(d),**{k:f'{v:.0f} ({B[k].quantile(.025):.0f} to {B[k].quantile(.975):.0f})' for k,v in e.items()}))
for t in(.3,.35,.4,.45):run(f'threshold {t}',D,t)
run('without four seen points',D.iloc[4:]);H=D[(D[['confidence_'+y for y in Y]]=='High').all(axis=1)];run('high confidence in all winters',H);run('high confidence, threshold 0.4',H,.4)
X=pd.DataFrame(rows).set_index('variant');X.to_csv('data/validation_sensitivity.csv');print(X.T.to_string())
