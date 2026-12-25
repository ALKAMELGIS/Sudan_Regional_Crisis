# Fig. 4: displacement and return by locality
exec(open('scripts/base.py').read())
RAW=json.load(open('data/dtm_raw.json'))['full'];num=lambda x:float(x or 0);WAT=json.load(open('data/study_area.json'))['WAT']
from matplotlib.path import Path
from matplotlib.patches import PathPatch
N={'Um Bada':(31.93,16.33),'Karrari':(32.33,16.02),'Bahri':(32.84,16.07),'Sharg An Neel':(33.45,15.80),'Khartoum':(32.55,15.575),'Um Durman':(32.30,15.42),'Jebel Awlia':(32.61,15.30)}
def table(s,a):
    R=RAW[s];h=[x.strip() for x in R[3]][6:a];return {r[2]:{k:num(r[6+i]) for i,k in enumerate(h)} for r in R if r[0].strip()=='Khartoum'}
D,RT=table('IDPs Masterlist (ADMIN2)',24),table('Returnees Masterlist (ADMIN2)',25)
def bez(p,q,bend,n=70):
    p,q=np.array(p,float),np.array(q,float);d=(q-p)*[1,AS];nr=np.array([-d[1],d[0]/AS]);c=(p+q)/2+nr*bend;t=np.linspace(0,1,n)[:,None];return (1-t)**2*p+2*t*(1-t)*c+t*t*q
def panel(fig,y,h,T,O,cm,br,wd,hal_c,title,leg,unit,mn):
    a=fig.add_axes([.005,y,.735,h]);a.set_facecolor('#e4e4e2')
    for l,g in L.items():fill(a,g,'#fbfaf6')
    for f in WAT:
        for p in f:
            W,Cc=[],[]
            for r in p:
                if len(r)>=4:W+=r;Cc+=[Path.MOVETO]+[Path.LINETO]*(len(r)-2)+[Path.CLOSEPOLY]
            if W:a.add_patch(PathPatch(Path(W,Cc),fc='#a9cbe6',ec='#a9cbe6',lw=.2,zorder=2.5))
    for g in L.values():
        for q in parts(g):a.plot(*q.exterior.xy,color='#8f8c83',lw=.7,zorder=3)
    for q in parts(ST):a.plot(*q.exterior.xy,color='#3a3935',lw=1.3,zorder=3.2)
    tot=sum(sum(v.values()) for v in T.values());fl=[];dr=[];allv=sum(T[l][n] for l in T for q in O.values() for n in q[4])
    for o,(x,yy,al,b,names) in O.items():
        for l in T:
            v=sum(T[l][n] for n in names)
            if v>=mn:fl.append((v,o,l,b));dr.append(v)
    print('drawn',len(dr),round(100*sum(dr)/allv,1),'%')
    for v,o,l,b in sorted(fl):
        i=int(np.digitize(v,br));P=bez(O[o][:2],N[l],b);a.plot(P[:,0],P[:,1],color=cm[i],lw=wd[i],alpha=.55 if i==0 else .8,zorder=5+i,solid_capstyle='round')
        if i>0:
            k=int(len(P)*.52);a.annotate('',xy=P[k+1],xytext=P[k-1],arrowprops=dict(arrowstyle='-|>',color='#111',lw=0,mutation_scale=4.5+wd[i]*.8,shrinkA=0,shrinkB=0),zorder=5.5+i)
    for o,(x,yy,al,b,names) in O.items():
        v=sum(T[l][n] for l in T for n in names);a.plot(x,yy,'o',ms=11,color=hal_c,alpha=.45,mec='none',zorder=11);a.plot(x,yy,'o',ms=4,color=cm[3],mec='white',mew=.5,zorder=12)
        dx,ha={'l':(-.10,'right'),'r':(.10,'left'),'t':(0,'center'),'b':(0,'center')}[al];dy={'t':.13,'b':-.13}.get(al,0)
        a.text(x+dx,yy+dy,f'{o}\n{v:,.0f}',fontsize=7.3,ha=ha,va='center',linespacing=1.08,zorder=20,path_effects=[pe.withStroke(linewidth=2,foreground='#e4e4e2')])
    for l,(x,yy) in N.items():
        w=T[l]['Khartoum'];r=4+16*np.sqrt(w/max(T[m]['Khartoum'] for m in T));a.plot(x,yy,'o',ms=r+4,color=hal_c,alpha=.35,mec='none',zorder=13);a.plot(x,yy,'o',ms=r,mfc='none',mec='#111',mew=1.6,zorder=14);a.plot(x,yy,'o',ms=3.4,color='#111',zorder=15)
    LP={'Um Bada':(31.93,16.58),'Karrari':(32.33,16.25),'Bahri':(33.02,16.23),'Sharg An Neel':(33.72,15.93),'Khartoum':(32.90,15.62),'Um Durman':(32.02,15.23),'Jebel Awlia':(32.86,15.14)}
    for l,(x,yy) in LP.items():a.text(x,yy,l,fontsize=8,fontweight='bold',ha='center',va='center',zorder=21,path_effects=[pe.withStroke(linewidth=2.4,foreground='white')])
    a.set_xlim(30.35,35.25);a.set_ylim(14.42,17.36);a.set_aspect(AS);a.set_xticks([]);a.set_yticks([])
    for s in a.spines.values():s.set_color('#6b6a66')
    a.set_title(title,loc='left',fontsize=9,fontweight='bold',pad=4)
    hd=[mpl.lines.Line2D([],[],color=c,lw=w,label=t,solid_capstyle='butt') for c,w,t in zip(cm,wd,leg)]+[mpl.lines.Line2D([],[],marker='o',ls='',mfc='none',mec='#111',mew=1.5,ms=9,label='Moved within the state')]
    g=a.legend(handles=hd,title=unit,loc='upper left',bbox_to_anchor=(-.012,-.005),ncol=6,fontsize=6.2,title_fontsize=6.7,frameon=False,borderpad=.3,handlelength=1.5,columnspacing=.95,handletextpad=.6,alignment='left');g.set_zorder(30)
    w=50/(111.32*np.cos(np.radians(14.6)));a.plot([30.48,30.48+w],[14.52]*2,color='#111',lw=2,solid_capstyle='butt',zorder=20);a.text(30.48+w/2,14.56,'50 km',ha='center',fontsize=6.8,zorder=20)
    a.annotate('N',xy=(35.12,17.28),xytext=(35.12,16.98),ha='center',va='center',fontsize=8,fontweight='bold',arrowprops=dict(arrowstyle='-|>',color='#111',lw=1),zorder=20);return tot
def bars(fig,box,series,title):
    a=fig.add_axes(box);k=sorted(series[0][1],key=series[0][1].get);h=.8/len(series);m=max(max(s[1].values()) for s in series)
    for j,(n,v,c) in enumerate(series):
        yy=np.arange(len(k))+(.5*(len(series)-1)-j)*h;a.barh(yy,[v[i] for i in k],height=h*.92,color=c,label=n)
        for i,z in zip(yy,k):a.text(v[z]+m*.02,i,f'{v[z]:,.0f}',va='center',fontsize=6.4,color='#3d3c39')
    a.set_yticks(range(len(k)));a.set_yticklabels(k,fontsize=7);a.tick_params(length=0);a.set_xticks([]);a.set_xlim(0,m*1.42)
    for s in a.spines.values():s.set_visible(False)
    a.set_title(title,loc='left',fontsize=8,fontweight='bold',pad=3,x=-.45)
    if len(series)>1:a.legend(fontsize=6.6,frameon=False,loc='lower right',bbox_to_anchor=(1.03,-.02),handlelength=1)
fig=plt.figure(figsize=(7.4,8.35))
red=['#f3a58c','#ec6f4d','#d43a24','#a3151a','#5b0a10'];blu=['#9cc3e2','#5b9fd2','#2b77b8','#15508c','#0a2a52']
rest=lambda T,used:[k for k in next(iter(T.values())) if k not in used and k!='Khartoum']
OD={'North Kordofan':(30.95,15.52,'b',.10,['North Kordofan']),'North Darfur':(30.72,16.08,'t',.10,['North Darfur']),'West Kordofan':(31.05,14.95,'b',-.10,['West Kordofan']),'South Kordofan':(32.0,14.66,'l',-.12,['South Kordofan']),'Aj Jazirah':(33.62,14.80,'r',.12,['Aj Jazirah'])}
OD['Other states']=(32.86,14.62,'r',.06,rest(D,[n for v in OD.values() for n in v[4]]))
OR={'River Nile':(33.65,16.98,'r',-.10,['River Nile']),'Northern':(32.15,17.12,'l',.10,['Northern']),'From abroad':(32.85,17.12,'t',.06,['Returned from outside Sudan']),'Red Sea':(34.60,16.80,'t',-.10,['Red Sea']),'Kassala':(34.80,15.85,'b',-.12,['Kassala']),'Gedaref':(34.62,15.10,'b',.12,['Gedaref']),'Aj Jazirah':(33.55,14.86,'b',.10,['Aj Jazirah']),'White Nile':(32.35,14.70,'l',.10,['White Nile'])}
OR['Other states']=(30.95,15.20,'b',.10,rest(RT,[n for v in OR.values() for n in v[4]]))
t1=panel(fig,.545,.425,D,OD,red,[1000,5000,15000,30000],[.5,1.1,2.2,3.8,6.2],'#f0954a','(a) Displacement: IDPs in each locality and where they came from, 27 October 2026',['500–1,000','1,000–5,000','5,000–15,000','15,000–30,000','> 30,000'],'IDPs per line',500)
t2=panel(fig,.050,.425,RT,OR,blu,[10000,20000,50000,100000],[.5,1.0,2.0,3.6,6.2],'#58a6dd','(b) Return: returnees in each locality and where they came from, 27 October 2026',['5,000–10,000','10,000–20,000','20,000–50,000','50,000–100,000','> 100,000'],'Returnees per line',5000)
print(t1,t2);assert (t1,t2)==(462271,2884725)
old={'Karrari':19260,'Um Bada':8779,'Um Durman':10336,'Bahri':30517,'Sharg An Neel':20853,'Khartoum':6651,'Jebel Awlia':12152}
bars(fig,[.845,.565,.15,.375],[('Oct 2026',{l:sum(v.values()) for l,v in D.items()},'#d43a24'),('2024 mean',old,'#f3b9a0')],'IDPs by locality')
nov={'Bahri':423793,'Sharg An Neel':233763,'Um Bada':199200,'Jebel Awlia':248609,'Um Durman':173114,'Khartoum':67421,'Karrari':51590}
bars(fig,[.845,.070,.15,.375],[('Oct 2026',{l:sum(v.values()) for l,v in RT.items()},'#2b77b8'),('Nov 2025',nov,'#b9d6ec')],'Returnees by locality')
exec(open('scripts/locator.py').read());locator(fig,3.98,7.02,.95,{'Khartoum':('#c21f1f',None)});save(fig,'mState')
