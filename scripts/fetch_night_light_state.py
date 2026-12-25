import urllib.request,urllib.error,os,datetime as dt,time
from concurrent.futures import ThreadPoolExecutor
L='VIIRS_NOAA20_GapFilled_BRDF_Corrected_DayNightBand_Radiance'
days=[dt.date(y,m,d).isoformat() for y in range(2019,2027) for m in range(1,13) for d in (2,5,8,11,14,17,20,23,26,28)];days=[d for d in days if d<='2026-12-22']
J=[(d,r,c) for d in days for r in (116,117) for c in (150,151,152)]
def g(j):
    d,r,c=j;f=f't/{d}_{r}_{c}.png'
    if os.path.exists(f): return 1
    for k in range(4):
        try:
            b=urllib.request.urlopen(f'https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/{L}/default/{d}/GoogleMapsCompatible_Level8/8/{r}/{c}.png',timeout=40).read();open(f,'wb').write(b);return 1
        except urllib.error.HTTPError as e:
            if e.code==404:return 0
            time.sleep(2*k+1)
        except Exception: time.sleep(2*k+1)
    return 0
with ThreadPoolExecutor(12) as p: r=list(p.map(g,J))
print(sum(r),len(J),sorted({j[0] for j,q in zip(J,r) if not q})[:40])
