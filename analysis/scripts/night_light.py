# Fig. 5: night-time light
import matplotlib as mpl0
exec(open('scripts/base.py').read())
import pandas as pd
from matplotlib.path import Path
from matplotlib.patches import PathPatch
Z=np.load('data/ntl_eog_periods_state.npz');V=pd.read_csv('data/ntl_index_vnp46a2.csv',index_col=0);WAT=json.load(open('data/study_area.json'))['WAT']
cm=LinearSegmentedColormap.from_list('n',['#f3f3f1','#fdebb8','#fdc765','#f9913d','#e4502e','#b81f3c','#7a1050','#3a0a3f'])
mpl.rcParams['mathtext.default']='regular';mpl.rcParams['mathtext.fontset']='custom';mpl.rcParams['mathtext.rm']='Liberation Sans';HF=6.75;fig=plt.figure(figsize=(7.4,HF));tt=[('pre','(a) Before the war','Jan 2022–Mar 2023'),('low','(b) War','Mar 2024–Feb 2025'),('now','(c) Latest year','Oct 2025–Sep 2026')]
lo,hi=np.log(1),np.log(60);X0,X1,Y0,Y1=32.16,32.92,15.33,15.91
def ntl(a,n,lw):
    from scipy.ndimage import median_filter;z=Z[n].copy();m5=median_filter(z,5);z[(z==0)&(m5>0)]=m5[(z==0)&(m5>0)];z=np.ma.masked_equal(z,0);g=np.log(.3)+z.astype(float)/255*(np.log(100)-np.log(.3));h=a.imshow(g,extent=[31.52,34.46,15.06,16.74],cmap=cm,vmin=lo,vmax=hi,aspect='auto',interpolation='nearest',zorder=1)
    for f in WAT:
        for p in f:
            W,Cc=[],[]
            for r in p:
                if len(r)>=4:W+=r;Cc+=[Path.MOVETO]+[Path.LINETO]*(len(r)-2)+[Path.CLOSEPOLY]
            if W:a.add_patch(PathPatch(Path(W,Cc),fc='#8fbfe3',ec='#8fbfe3',lw=.15,zorder=3))
    outline(a,loc=lw,st=1.0);return h
for k,(n,t,u) in enumerate(tt):
    a=fig.add_axes([.005+k*.332,.735,.326,.235]);ntl(a,n,.45);a.set_xlim(31.52,34.46);a.set_ylim(15.06,16.74);a.set_aspect(AS);a.set_xticks([]);a.set_yticks([]);a.set_title(f'{t}, {u}',loc='left',fontsize=8,fontweight='bold',pad=3)
    a.add_patch(plt.Rectangle((X0,Y0),X1-X0,Y1-Y0,fc='none',ec='#0b5cad',lw=1.1,zorder=9))
    if k==0:
        for s0,x0,y0 in(('Um Bada',32.0,16.33),('Karrari',32.36,16.05),('Bahri',32.86,16.08),('Sharg An Neel',33.62,15.84)):a.text(x0,y0,s0,fontsize=6.6,fontweight='bold',ha='center',va='center',path_effects=hal,zorder=10)
        for s0,x0,y0,x1,y1 in(('Um Durman',31.86,15.27,32.32,15.27),('Jebel Awlia',33.12,15.14,32.62,15.24)):a.annotate(s0,xy=(x1,y1),xytext=(x0,y0),fontsize=6.6,fontweight='bold',ha='center',va='center',path_effects=hal,zorder=10,arrowprops=dict(arrowstyle='-',color='#1a1a19',lw=.5))
    if k==2:
        w=50/(111.32*np.cos(np.radians(15.2)));a.plot([33.88,33.88+w],[15.15]*2,color='#1a1a19',lw=1.8,solid_capstyle='butt',zorder=9);a.text(33.88+w/2,15.19,'50 km',fontsize=6.6,ha='center')
        a.annotate('N',xy=(34.32,16.68),xytext=(34.32,16.42),ha='center',va='center',fontsize=7.5,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color='#1a1a19',lw=1))
    a=fig.add_axes([.005+k*.332,.435,.326,.285]);h=ntl(a,n,.7);a.set_xlim(X0,X1);a.set_ylim(Y0,Y1);a.set_aspect(AS);a.set_xticks([]);a.set_yticks([])
    for q in a.spines.values():q.set_color('#0b5cad');q.set_linewidth(1.1)
    if k==0:
        for s0,x0,y0 in(('Karrari',32.44,15.80),('Um Bada',32.27,15.69),('Um Durman',32.29,15.46),('Bahri',32.70,15.82),('Sharg An Neel',32.79,15.60),('Khartoum',32.555,15.565),('Jebel Awlia',32.63,15.39)):a.text(x0,y0,s0,fontsize=6.8,fontweight='bold',ha='center',va='center',path_effects=hal,zorder=10)
    if k==2:
        w=20/(111.32*np.cos(np.radians(15.3)));a.plot([32.185,32.185+w],[15.862]*2,color='#1a1a19',lw=1.8,zorder=9,solid_capstyle='butt');a.text(32.185+w/2,15.872,'20 km',fontsize=6.6,ha='center',zorder=9)
c=fig.add_axes([.30,.413,.40,.011]);b=fig.colorbar(h,cax=c,orientation='horizontal',ticks=np.log([1,3,10,30,60]));b.set_ticklabels(['≤ 1','3','10','30','≥ 60']);b.outline.set_linewidth(.4);c.tick_params(labelsize=7,length=2,pad=1.5);fig.text(.71,.4185,r'nW cm$^{-2}$ sr$^{-1}$',fontsize=7.5,va='center')
a=fig.add_axes([.065,.035,.795,.30]);x=np.array([int(m[:4])+(int(m[5:])-.5)/12 for m in V.index])
S={'River Nile and Northern':('#8a8a86','River Nile and\nNorthern States',1.3,(0,(4,2))),'Karrari':('#2f7fc1','Karrari',1.5,'-'),'Um Bada':('#5c9e52','Um Bada',1.2,'-'),'Um Durman':('#9a7b1c','Um Durman',1.2,'-'),'Jebel Awlia':('#8c5aa8','Jebel Awlia',1.2,'-'),'Sharg An Neel':('#d9661f','Sharg An Neel',1.2,'-'),'Bahri':('#1b9e9e','Bahri',1.2,'-'),'Khartoum':('#c21f1f','Khartoum',2.2,'-')}
for n,(col,lb,lw,ls) in S.items():a.plot(x,V[n],color=col,lw=lw,ls=ls,zorder=4 if n=='Khartoum' else 3)
e={n:V[n].iloc[-1] for n in S};ys=sorted(e,key=e.get);pos=np.array([e[n] for n in ys],float)
for _ in range(400):
    for q in range(len(pos)-1):
        g=14.5-(pos[q+1]-pos[q])
        if g>0:pos[q]-=g/2;pos[q+1]+=g/2
    pos[0]=max(pos[0],4)
for n,y in zip(ys,pos):
    a.plot([x[-1],x[-1]+.18,x[-1]+.42],[e[n],y,y],color=S[n][0],lw=.6,clip_on=False);a.text(x[-1]+.48,y,S[n][1],fontsize=7,va='center',color=S[n][0],fontweight='bold',linespacing=.95)
a.axvline(2023.29,color='#1a1a19',lw=.9,ls=(0,(4,2)));a.text(2023.25,236,'Conflict onset',fontsize=7,ha='right');a.axhline(100,color='#b9b7ae',lw=.6)
a.axvspan(2025.17,2025.75,color='#efece4',zorder=0);a.text(2025.46,241,'Power cuts',fontsize=6.4,ha='center')
a.set_xlim(2013.2,2026.85);a.set_ylim(0,250);a.set_xticks(range(2014,2027));a.set_ylabel('Night light (mean of 2022 = 100)',fontsize=7.8);a.set_title('(d) Monthly night light by locality, April 2013–October 2026',loc='left',fontsize=8.5,fontweight='bold',pad=4)
for s in('top','right'):a.spines[s].set_visible(False)
exec(open('scripts/locator.py').read());locator(fig,.04,2.40,.49,{'Khartoum':('#c21f1f',None)},fs=3.4);save(fig,'mNight')
