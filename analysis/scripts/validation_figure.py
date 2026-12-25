# Fig. S9: examples of the points read from Sentinel-2 images (chips at 10 m, false color; data/validation_chips.npy: 200 points x 6 periods, 41 x 41 pixels)
import numpy as np,pandas as pd,matplotlib as mpl,matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
mpl.rcParams.update({'font.family':'Liberation Sans','font.size':7,'savefig.dpi':300})
A=np.load('data/validation_chips.npy');d=pd.read_csv('data/validation_points.csv');G=[('Lost',[53,113]),('Kept',[200,160]),('Not active',[122,171]),('Map and\nreading differ',[23,159])]
P=[(g,i) for g,k in G for i in k];Y=['2022_23','2023_24','2024_25'];col=['10 Dec–15 Jan','25 Jan–28 Feb']*3;nm={'A':'active','F':'not active','N':'not farmland'}
fig,ax=plt.subplots(len(P),6,figsize=(6.3,len(P)*1.17),gridspec_kw=dict(wspace=.04,hspace=.24))
for r,(g,i) in enumerate(P):
    for k in range(6):
        a=ax[r,k];a.imshow(A[(i-1)*41:i*41,k*41:(k+1)*41],interpolation='bicubic');a.add_patch(Rectangle((15,15),10,10,fill=False,ec='#ffe600',lw=1.1));a.set_xticks([]);a.set_yticks([]);[s.set_visible(False) for s in a.spines.values()]
        if r==0:a.set_title(('Winter '+Y[k//2].replace('_','/')+'\n' if k%2==0 else '\n')+col[k],fontsize=6.8,loc='left')
        if k%2==0:
            y=Y[k//2];x=d.iloc[i-1];a.set_xlabel(f"Reading: {nm[x['ref_'+y]]}. Map NDVI {x['l8_'+y]:.2f}",fontsize=6.2,loc='left',labelpad=1.5)
    ax[r,0].set_ylabel(('%s\nPoint %d'%(g,i)),fontsize=7,rotation=0,ha='right',va='center',labelpad=4)
fig.savefig('fig/fS9.png',bbox_inches='tight',facecolor='white')
