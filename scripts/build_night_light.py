import re,numpy as np,json,os
from PIL import Image
from shapely import contains_xy
from shapely.geometry import Polygon
from shapely.ops import unary_union
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/";OUT=R+"data/night/"  # run next to t/ (tiles from fetch_night_light_state.py) and cm.xml (GIBS colour map VIIRS_DayNightBand_At_Sensor_Radiance)
A=json.load(open(R+'data/app.json'));ST=unary_union([Polygon(r).buffer(0) for r in A['kst']]).buffer(.003)
my=lambda y:np.degrees(np.log(np.tan(np.pi/4+np.radians(y)/2)));iy=lambda m:np.degrees(2*np.arctan(np.exp(np.radians(m)))-np.pi/2)
enc=lambda v:np.where(np.isfinite(v),1+np.round(127*np.clip(np.log(np.maximum(v,1e-6)/.5)/np.log(120),0,1))*2,0).astype('u1')
def put(n,a): Image.fromarray(a,'L').save(OUT+n+'.png',optimize=True)
# study layers, whole state
Z=np.load(R+'analysis/data/ntl_eog_periods_state.npz');W0,E0,S0,N0=31.52,34.46,15.06,16.74;H=590
ym=my(N0)-(np.arange(H)+.5)*(my(N0)-my(S0))/H;la=iy(ym);row=np.clip(((N0-la)/(N0-S0)*572).astype(int),0,571);lo=W0+(np.arange(1000)+.5)*(E0-W0)/1000
ins=contains_xy(ST,*np.meshgrid(lo,la));P={}
for k in('pre','low','now'):
    z=Z[k].astype(float);v=np.where(z==0,0.,np.exp(np.log(.3)+z/255*(np.log(100)-np.log(.3))));P[k]=np.where(ins,v[row],np.nan);put('ntl_'+k,enc(P[k]))
pre=np.where(P['pre']>=1,P['pre'],np.nan);l=(1-P['low']/pre)*100;q=(1-P['now']/pre)*100
pct=lambda a,m:np.where(np.isfinite(a),1+np.round(254*np.clip(a/m,0,1)),0).astype('u1')
put('nloss_low',pct(l,100));put('nloss_now',pct(q,100));put('nrec',pct(l-q,60));put('nclass',np.where(~np.isfinite(pre),0,np.where((l<25)&(q<25),1,np.where(q<25,2,np.where(l-q>=10,3,4)))).astype('u1'))
# monthly frames
s=open('cm.xml').read();E=[(int(a),float(re.findall(r'[\d.]+',v)[0])) for a,v in re.findall(r'<ColorMapEntry rgb="(\d+),\d+,\d+" transparent="false" sourceValue="([^"]+)"',s)];lut=np.full(256,np.nan)
for i,(a,v) in enumerate(E):lut[a]=(v+E[i+1][1])/2 if i+1<len(E) else v
print('lut',len(E),np.nanmax(lut))
T=360/256;px=T/256;L0=-180+150*T;Y0=180-116*T
c0,c1=int((W0-L0)/px),int(np.ceil((E0-L0)/px));r0,r1=int((Y0-my(N0))/px),int(np.ceil((Y0-my(S0))/px));r0=max(0,r0);r1=min(512,r1)
b=[L0+c0*px,float(iy(Y0-r1*px)),L0+c1*px,float(iy(Y0-r0*px))]
lo=L0+(np.arange(c0,c1)+.5)*px;la=iy(Y0-(np.arange(r0,r1)+.5)*px);fi=contains_xy(ST,*np.meshgrid(lo,la))
fs=sorted({f[:10] for f in os.listdir('t')});mon=sorted({f[:7] for f in fs});tot=0
for m in mon:
    X=[]
    for d in [f for f in fs if f[:7]==m]:
        g=np.full((512,768),np.nan,'f4')
        for r in(0,1):
            for c in(0,1,2):
                f=f't/{d}_{116+r}_{150+c}.png'
                if os.path.exists(f):
                    try:a=np.array(Image.open(f).convert('RGBA'))
                    except Exception:continue
                    v=lut[a[...,0]].astype('f4');v[(a[...,3]==0)|(a[...,0]!=a[...,1])]=np.nan;g[r*256:r*256+256,c*256:c*256+256]=v
        X.append(g[r0:r1,c0:c1])
    import warnings;warnings.simplefilter('ignore')
    M=np.nanmedian(np.array(X),0);M=np.where(fi,np.nan_to_num(M,nan=0),np.nan);put(m,enc(M));tot+=os.path.getsize(OUT+m+'.png')
print(len(mon),mon[-1],b,tot//1024,'KB',fi.shape)
n=json.load(open(R+'data/night.json'));n['b']=[round(x,5) for x in b];n['b2']=[W0,S0,E0,N0]
n['scale']='grey 0 no data; light: 0.5*exp((g-1)/254*ln 120) nW; loss: (g-1)/254*100 %; regained: *60 points; class 1-4'
json.dump(n,open(R+'data/night.json','w'),ensure_ascii=False,separators=(',',':'))
