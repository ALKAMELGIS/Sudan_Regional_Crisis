# Change of each variable from the pre-war reference, May-October of 2013-2026 (Fig. 9)
exec(open('scripts/monthly_pages.py').read().split("if __name__=='__main__':")[0]);exec(open('scripts/index_colors.py').read())
CR=Z['cropland']; REF=ex('2013-04','2023-03')
def anomaly(X,ks):             # value minus the mean of the same calendar month in the ten reference years (at least three valid)
    p=pd.PeriodIndex(ks,freq='M');A=np.full(X.shape,np.nan,'f4')
    for m in range(1,13):
        q=np.asarray(p.month==m);r=q&np.asarray(p.isin(REF));c=np.nanmean(X[r].astype('f4'),0);c[np.isfinite(X[r]).sum(0)<3]=np.nan;A[q]=X[q]-c
    return A,p
def season(A,p,y):q=np.asarray((p.year==y)&(p.month>=5)&(p.month<=10));a=np.nanmean(A[q],0);a[np.isfinite(A[q]).sum(0)<3]=np.nan;return a
CH={};ROWS=[]
A,p=anomaly(RG,RK)
for y in YS:
    a=season(A,p,y);CH['RAIN',y]=a;ROWS.append(('RAIN',y,np.nanmean(a[ii,jj][IN]),np.nan))
    for v in('NDVI','NDMI','NDWI','LST'):a=(LZ['D_LST'] if v=='LST' else Z['D_'+v])[y-2013].astype('f4');CH[v,y]=a;ROWS.append((v,y,np.nanmean(a[IN1]),np.nanmean(a[CR])))
AN=pd.DataFrame(ROWS,columns=['index','year','state_change','cropland_change']);AN.round(4).to_csv('data/change_may_oct_2013_2026.csv',index=False);AN=AN.set_index(['index','year'])
if __name__=='__main__':
    print(AN.unstack(0).round(3).to_string())
    K=[-.05,-.03,-.015,-.005,.005,.015,.03,.05];ROW=[('RAIN','Rainfall','mm per month',[-30,-20,-10,-3,3,10,20,30]),('NDVI','NDVI','green vegetation',K),('NDMI','NDMI','moisture',K),('NDWI','NDWI','open water',K),('LST','Daytime LST','°C',[-4,-3,-2,-1,1,2,3,4])]
    FW,FH=7.6,5.75;fig=plt.figure(figsize=(FW,FH));x0,px,w=.80,.452,.446;h=w/1.706;bh=.50;py=1.02;top=FH-.62;T=lambda x,y,s,**k:fig.text(x/FW,y/FH,s,**k)
    T(FW/2,FH-.01,'Change from the ten years before the war, May–October',ha='center',va='top',fontsize=11,fontweight='bold');T(x0+5*px,FH-.33,'Before the war: normal variation',ha='center',va='center',fontsize=7.2);T(x0+12*px,FH-.33,'After the war began',ha='center',va='center',fontsize=7.2,color='#a3151a')
    for j,y in enumerate(YS):T(x0+j*px+w/2,FH-.50,str(y),ha='center',va='center',fontsize=8,fontweight='bold',color='#a3151a' if y>=2023 else '#1a1a19')
    for i,(v,n,s,br) in enumerate(ROW):
        yb=top-i*py-h;cols=DIV[v];mc=MAIN[v];T(.02,yb+h*.72,n,va='center',fontsize=8,fontweight='bold',color=mc);T(.02,yb+h*.22,s,va='center',fontsize=6,color='#52514e')
        for j,y in enumerate(YS):
            a=CH[v,y];x=cls(a[ii,jj] if v=='RAIN' else a,br);x[~(IN if v=='RAIN' else IN1)]=0;tile(fig,[(x0+j*px)/FW,yb/FH,w/FW,h/FH],x,cols,y>=2023,nod='#dcdcdc',lw=.5)
        sv=[AN.state_change[v,y] for y in YS];cv=None if v=='RAIN' else [AN.cropland_change[v,y] for y in YS];al=sv+(cv or []);a=fig.add_axes([x0/FW,(yb-.06-bh)/FH,14*px/FW,bh/FH]);lim=max(map(abs,al))*1.12
        a.axhline(0,color='#6b6a66',lw=.6);a.set_xlim(0,14);a.set_ylim(-lim,lim);xx=np.arange(14)+.5*w/px
        if cv is None:a.bar(xx,sv,width=.4,color=mc)
        else:a.bar(xx-.19,sv,width=.34,color='#b5b3ab');a.bar(xx+.19,cv,width=.34,color=mc)
        t={'RAIN':[-20,0,20],'LST':[-2,0,2]}.get(v,[-.04,0,.04]);a.set_yticks(t);a.set_yticklabels([f'{q:+g}'.replace('-','−').replace('+0','0') if q else '0' for q in t],fontsize=5.6);a.set_xticks([]);a.tick_params(length=1.5,pad=1);[a.spines[z].set_visible(False) for z in('top','right','bottom')];a.grid(axis='y',color='#e8e6e0',lw=.4);a.set_axisbelow(True)
        for k,(lb,c) in enumerate((('State','#b5b3ab' if cv else mc),)+((('Cropland',mc),) if cv else ())):fig.add_artist(plt.Rectangle((.02/FW,(yb-.22-k*.14)/FH),.07/FW,.07/FH,fc=c,transform=fig.transFigure));T(.12,yb-.185-k*.14,lb,fontsize=6,va='center')
        c=fig.add_axes([(x0+14*px+.05)/FW,(yb-.52)/FH,.07/FW,(h+.50)/FH]);q=mpl.colorbar.ColorbarBase(c,cmap=ListedColormap(cols),norm=BoundaryNorm(range(10),9),orientation='vertical',ticks=range(1,9));q.set_ticklabels([f'{b:+g}'.replace('-','−') for b in br]);c.tick_params(labelsize=5,length=1.4,pad=1);q.outline.set_linewidth(.4)
    fig.add_artist(mpl.lines.Line2D([(x0+10*px-.003)/FW]*2,[(top-4*py-h-.06-bh)/FH,(FH-.40)/FH],color='#c2101a',lw=.9))
    locator(fig,.02,FH-.56,.55,{'Khartoum':('#c21f1f',None)},fs=3);save(fig,'mComp')
