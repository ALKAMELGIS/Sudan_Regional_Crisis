# Fig. 3: flow maps, maps by state and table by state. Sudan (Hala'ib and Shalateen included): where people from Khartoum were and where returnees came from (flow maps, 27 October 2026); winter NDVI of mapped cropland by state
exec(open('scripts/sudan_figure.py').read().split("if __name__=='__main__':")[0])
import matplotlib.patheffects as pe
A2=json.load(open('data/sudan_adm2.json'));CO={r[1] if isinstance(r[1],str) else r[0]:r for r in A2['geo']}
D=pd.read_csv('data/dtm_khartoum_flows_2026-10-27.csv');D['state']=D.state.replace({'Aj Jazirah':'Gezira'});I=D[D.flow.str.startswith('IDPs from Khartoum')];R=D[D.flow.str.startswith('Returnees')].groupby('state').people.sum()
CS={'North Darfur':(25.2,15.6),'Northern':(29.6,19.6),'River Nile':(33.9,18.4),'Red Sea':(36.3,19.6),'White Nile':(32.3,13.5),'Gezira':(33.2,14.5),'Sennar':(34.0,13.0),'Gedaref':(35.3,14.1),'Kassala':(36.0,15.9),'Blue Nile':(34.2,11.4),'North Kordofan':(30.0,14.0),'West Kordofan':(28.3,12.4),'South Kordofan':(30.4,11.4),'East Darfur':(26.4,11.6),'South Darfur':(24.6,11.4),'Central Darfur':(23.4,12.7),'West Darfur':(22.5,13.7)}
K=(32.53,15.60);FW,FH=7.6,10.30;fig=plt.figure(figsize=(FW,FH));T=lambda x,y,s,**k:fig.text(x/FW,y/FH,s,**k);mh=3.27;mw=mh*17.2/(15.1*ASP)
def base(x0,y0,title,maps=True):   # white background, no frame; the four maps have the same size
    a=fig.add_axes([(x0+(3.76-mw)/2)/FW,y0/FH,mw/FW,mh/FH]);a.set_xlim(21.6,38.8);a.set_ylim(8.5,23.6);a.set_aspect(ASP,adjustable='box');a.axis('off');T(x0,y0+mh+.03,title,fontsize=7.6,fontweight='bold',va='bottom')
    if maps:
        for n,g in S.items():
            for q in parts(g):a.fill(*q.exterior.xy,fc='#f7e3cf' if n=='Khartoum' else 'white',ec='#a5a196',lw=.45,zorder=1)
        a.fill(*Polygon(HT).exterior.xy,fc='white',ec='none',zorder=.9)
        for q in parts(ALL):a.plot(*q.exterior.xy,color='#55534c',lw=.9,zorder=2)
    w=300/(111.32*np.cos(np.radians(9.2)));a.plot([35.9,35.9+w],[8.8]*2,color='#1a1a19',lw=1.8,solid_capstyle='butt',zorder=20);a.text(35.9+w/2,8.93,'300 km',ha='center',fontsize=5.8,zorder=20)
    a.annotate('N',xy=(38.4,23.4),xytext=(38.4,22.0),ha='center',va='center',fontsize=7,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color='#1a1a19',lw=.9),zorder=20);return a
def flow(a,p,q,lw,col,z,al,head,at,bend=.22,n=60):
    p,q=np.array(p,float),np.array(q,float);d=q-p;nr=np.array([-d[1],d[0]]);nr=nr if nr[1]>=0 else -nr;c=(p+q)/2+nr*bend;t=np.linspace(0,1,n)[:,None];P=(1-t)**2*p+2*t*(1-t)*c+t*t*q
    a.plot(P[:,0],P[:,1],color=col,lw=lw,alpha=al,zorder=z,solid_capstyle='round')
    if head:i=int(n*at);a.annotate('',xy=P[i+1],xytext=P[i-1],arrowprops=dict(arrowstyle='-|>',color='#1a1a19',lw=0,mutation_scale=3.5+lw*.9,shrinkA=0,shrinkB=0),zorder=z+.2)
def lab(a,x,y,s,**k):a.text(x,y,s,path_effects=[pe.withStroke(linewidth=1.9,foreground='white')],**{**dict(fontsize=5.9,ha='center',va='center',zorder=20,linespacing=1.02),**k})
def leg(x0,y0,cm,wd,tx,t):   # below the map, outside its frame
    T(x0,y0,t,fontsize=6.2,fontweight='bold',va='center');x=x0+.98
    for c,w,l in zip(cm,wd,tx):
        fig.add_artist(mpl.lines.Line2D([x/FW,(x+.15)/FW],[y0/FH]*2,color=c,lw=w,solid_capstyle='butt'));q=T(x+.18,y0,l,fontsize=5.3,va='center');x+=.18+.037*len(l)+.085
yt=FH-.18-mh
a=base(.02,yt,'(a) Displaced from Khartoum: where they were')
PC={k:A2['geo'][v][2] for k,v in A2['match'].items()};br=[1000,5000,15000,30000];cm=['#f3b9a0','#ec8a68','#d9502f','#a81f1c','#5e0b12'];wd=[.3,.65,1.2,2.0,3.2]
for r in I[I.state!='Khartoum'].sort_values('people').itertuples():
    i=int(np.digitize(r.people,br));c=PC[r.pcode];flow(a,K,c,wd[i],cm[i],3+i,.55 if i==0 else .85,i>1,.5);a.plot(*c,'o',ms=1.4+1.0*i,color=cm[i],mec='white',mew=.3,zorder=9+i)
H=I.groupby('state').people.sum();assert abs(I.people.sum()-1485295)<=2,I.people.sum();k_=lambda v:f'{v/1000:.0f}k'
for n,(x,y) in {'East Darfur':(27.2,9.45),'Northern':(27.6,20.75),'River Nile':(33.35,20.75),'Red Sea':(36.9,20.55),'Kassala':(37.2,17.1),'Gedaref':(37.0,13.1),'Blue Nile':(35.0,9.55),'White Nile':(32.95,11.55),'West Kordofan':(28.9,10.75),'West Darfur':(22.75,14.75),'North Kordofan':(29.0,15.15)}.items():lab(a,x,y,n+'\n'+k_(H[n]))
a.plot(*K,'o',ms=11,mfc='none',mec='#1a1a19',mew=1.4,zorder=18);a.plot(*K,'o',ms=5,color='#1a1a19',mec='white',mew=.7,zorder=19);leg(.03,yt-.10,cm,wd,['< 1k','1k–5k','5k–15k','15k–30k','> 30k'],'IDPs per locality')
b=base(3.82,yt,'(b) Returned to Khartoum: where they came from');cb=['#b9d3e8','#7fb0d6','#3f86c6','#1d5c9c','#0c2f5c'];b2=[10000,50000,150000,300000];wb=[.4,.95,2.0,3.5,5.8];print(R.to_dict(),R.sum());ab=[n for n in R.index if n not in S][0];assert abs(R.sum()-2884725)<=2
for n,v in R.sort_values().items():
    if n=='Khartoum':continue
    p=(31.6,23.2) if n==ab else CS[n];i=int(np.digitize(v,b2));flow(b,p,K,wb[i],cb[i],3+i,.85,i>0,.42);b.plot(*p,'o',ms=2+1.0*i,color=cb[i],mec='white',mew=.4,zorder=9+i)
    if v>30000:dx,dy={'Red Sea':(0,.85),'River Nile':(1.75,-.75),'Northern':(-.3,.75),'Kassala':(.95,-.8),'Gedaref':(1.35,-.55),'Gezira':(1.0,-.6),'Sennar':(1.2,-.35),'White Nile':(-.95,-.75),'Blue Nile':(0,-.85),'North Kordofan':(-.8,.65)}.get(n,(2.5,-.35));lab(b,p[0]+dx,p[1]+dy,('From abroad' if n==ab else n)+'\n'+k_(v))
b.plot(*K,'o',ms=11,mfc='none',mec='#1a1a19',mew=1.8,zorder=18);b.plot(*K,'o',ms=5,color='#1a1a19',mec='white',mew=.7,zorder=19);lab(b,28.7,16.3,'Moved back within\nKhartoum '+k_(R['Khartoum']));lab(a,35.3,16.55,'Within Khartoum\n'+k_(H['Khartoum']))
leg(3.83,yt-.10,cb,wb,['< 10k','10k–50k','50k–150k','150k–300k','> 300k'],'Returnees per origin')
# (c), (d) totals by state
LB=[10,50,100,200];yc=yt-.52-mh
PT={'Northern':(29.6,19.4),'River Nile':(33.7,17.45),'Red Sea':(36.0,19.7),'Kassala':(36.3,16.45),'Gedaref':(35.0,14.0),'Gezira':(33.25,14.75),'White Nile':(32.33,13.05),'Sennar':(34.0,13.1),'Blue Nile':(34.05,11.35),'North Kordofan':(30.0,14.3),'West Kordofan':(28.3,12.3),'South Kordofan':(30.4,11.5),'East Darfur':(26.45,11.25),'South Darfur':(24.6,10.9),'Central Darfur':(23.6,12.6),'West Darfur':(22.5,13.2),'North Darfur':(25.2,16.0)}
for x0,g,t,cols in((.02,H,'(c) People displaced from Khartoum, by state where they were',['#f9ddd2','#f3b9a0','#e58267','#c8371f','#7a0c1d']),(3.82,R,'(d) People back in Khartoum, by state they came from',['#deebf5','#a9cbe6','#6fa8d6','#2b6cb0','#08306b'])):
    e=base(x0,yc,t,False);z=lambda n:cols[int(np.digitize(g.get(n,0)/1000,LB))]
    e.fill(*Polygon(HT).exterior.xy,fc=z('Red Sea'),ec='none',zorder=.9)
    for n,q in S.items():
        for p in parts(q):e.fill(*p.exterior.xy,fc='#1a1a19' if n=='Khartoum' else z(n),ec='white',lw=.35,zorder=1)
        if n in PT:e.text(*PT[n],f'{g[n]/1000:.0f}',ha='center',va='center',fontsize=6.4 if n in('White Nile','West Darfur') else 7.2,color='white' if g[n]>=100000 else '#1a1a19',zorder=6)
    for p in parts(ALL):e.plot(*p.exterior.xy,color='#1a1a19',lw=.55,zorder=4)
    T(x0+.01,yc-.10,'Thousand people',fontsize=6.2,fontweight='bold',va='center');lx=x0+.80
    for c,l in list(zip(cols,('< 10','10–50','50–100','100–200','> 200')))+[('#1a1a19','Khartoum '+k_(g['Khartoum']))]:fig.add_artist(plt.Rectangle((lx/FW,(yc-.15)/FH),.15/FW,.10/FH,fc=c,transform=fig.transFigure));T(lx+.18,yc-.10,l,fontsize=5.3,va='center');lx+=.18+.036*len(l)+.07
# (e) heatmap with the two flows by state
C=pd.read_csv('data/winter_cropland_ndvi_by_state_landsat8.csv').pivot(index='state',columns='winter',values='ndvi');WI=list(C.columns);pre=C[WI[:10]].mean(axis=1);rel=100*(C.div(pre,axis=0)-1);rel['post']=rel[WI[10:]].mean(axis=1);rel=rel.sort_values('post');N=len(rel)
y0,hh=.20,2.30;ax=[.92,4.10];a=fig.add_axes([ax[0]/FW,y0/FH,ax[1]/FW,hh/FH]);M=rel[WI].values;a.imshow(M,cmap=mpl.colors.LinearSegmentedColormap.from_list('n',DIV['NDVI']),vmin=-30,vmax=30,aspect='auto')
for i in range(N):
    lo,hi=M[i,:10].min(),M[i,:10].max()
    for j in range(13):a.text(j,i,f'{M[i,j]:+.0f}'.replace('-','−').replace('+0','0').replace('−0','0'),ha='center',va='center',fontsize=5.8,fontweight='bold' if j>9 and not lo<=M[i,j]<=hi else 'normal',color='white' if abs(M[i,j])>21 else '#1a1a19')
a.set_yticks(range(N));a.set_yticklabels(rel.index,fontsize=6.4);[(l.set_color('#e0001b'),l.set_fontweight('bold')) for l in a.get_yticklabels() if l.get_text()=='Khartoum'];a.set_xticks(range(13));a.set_xticklabels([x[2:] for x in WI],fontsize=6);a.tick_params(length=0,pad=2);a.axvline(9.5,color='#c2101a',lw=1.3)
a.set_xticks(np.arange(-.5,13),minor=True);a.set_yticks(np.arange(-.5,N),minor=True);a.grid(which='minor',color='white',lw=.7);a.tick_params(which='minor',length=0);[q.set_visible(False) for q in a.spines.values()]
T(.02,y0+hh+.06,'(e) Winter NDVI of mapped cropland by state,\n     % change from the ten winters before the war',fontsize=7.6,fontweight='bold',va='bottom',linespacing=1.1)
for x0,s,c,t in((5.16,H,'#d9502f','People from Khartoum\nwho were there'),(6.42,R,'#3f86c6','Returnees who\ncame from there')):
    e=fig.add_axes([x0/FW,y0/FH,1.15/FW,hh/FH]);v=[s.get(n,0) for n in rel.index];e.barh(range(N),v,color=['#1a1a19' if n=='Khartoum' else c for n in rel.index],height=.7);e.set_ylim(N-.5,-.5);e.set_xlim(0,max(v)*1.55);e.axis('off')
    for i,z in enumerate(v):e.text(z+max(v)*.03,i,f'{z:,.0f}',va='center',fontsize=5.8,color='#3d3c39')
    T(x0,y0+hh+.06,t,fontsize=6.6,fontweight='bold',va='bottom',linespacing=1.1)
fig.savefig('fig/nStates.png',facecolor='white',bbox_inches='tight',pad_inches=.03)
