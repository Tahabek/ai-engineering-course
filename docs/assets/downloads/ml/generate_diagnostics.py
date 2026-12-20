"""Generate reproducible diagrams for the SVM and PCA diagnostics.
Run: python generate_diagnostics.py ./figures
Requires numpy, matplotlib, scikit-learn.
"""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from sklearn.datasets import make_moons
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.svm import SVC
from sklearn.decomposition import PCA
from sklearn.metrics import mean_squared_error

out = Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd()/'figures'
out.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#24394d','text.color':'#122a40','axes.titleweight':'bold'})
bg=ListedColormap(['#dcecfb','#f9e3ce']); dots=ListedColormap(['#2869ba','#b65b24'])
X,y=make_moons(n_samples=80,noise=.27,random_state=8)
V,v=make_moons(n_samples=240,noise=.27,random_state=28)
y[[3,12,25,48,66]]=1-y[[3,12,25,48,66]]
xx,yy=np.meshgrid(np.linspace(-1.6,2.6,350),np.linspace(-1.25,1.8,280))
grid=np.c_[xx.ravel(),yy.ravel()]
configs=[('Sous-apprentissage',.01,.05),('Bon compromis',3,1),('Surapprentissage',100,60)]
fig,axes=plt.subplots(1,3,figsize=(14.6,5.25),sharey=True,layout='constrained')
fig.suptitle("SVM RBF — trois frontières, mêmes données",fontweight='bold',fontsize=20)
for ax,(title,C,gamma) in zip(axes,configs):
    model=make_pipeline(StandardScaler(),SVC(C=C,gamma=gamma)).fit(X,y)
    tr,va=model.score(X,y),model.score(V,v)
    print(title,C,gamma,round(tr*100,1),round(va*100,1))
    z=model.predict(grid).reshape(xx.shape)
    ax.contourf(xx,yy,z,levels=[-.5,.5,1.5],cmap=bg)
    ax.contour(xx,yy,model.decision_function(grid).reshape(xx.shape),levels=[0],colors=['#25394b'],linewidths=1.6)
    ax.scatter(*X.T,c=y,cmap=dots,s=30,edgecolors='white',linewidth=.6,zorder=3)
    ax.set(title=f"{title}\nC={C:g}, γ={gamma:g}",xlabel=f"Train : {tr:.1%}   |   Validation : {va:.1%}")
    ax.set_xticks([]);ax.set_yticks([]);ax.set_aspect('equal')
fig.savefig(out/'svm-trois-regimes.png',dpi=180,facecolor='white');plt.close(fig)

rng=np.random.default_rng(42)
# Trois signaux latents structurés et trois dimensions bruitées ; validation indépendante.
def sample(n):
    z=rng.normal(size=(n,2))
    x=np.column_stack([z[:,0],z[:,0]+.1*rng.normal(size=n),z[:,1],z[:,1]+.1*rng.normal(size=n),.22*rng.normal(size=n),.22*rng.normal(size=n)])
    return x
X,V=sample(100),sample(180)
dims=np.arange(1,7);ev=[];tr=[];va=[]
for k in dims:
    m=PCA(n_components=k).fit(X)
    ev.append(m.explained_variance_ratio_.sum())
    tr.append(mean_squared_error(X,m.inverse_transform(m.transform(X))))
    va.append(mean_squared_error(V,m.inverse_transform(m.transform(V))))
print('PCA',[(int(k),round(e,4),round(t,4),round(a,4)) for k,e,t,a in zip(dims,ev,tr,va)])
fig,ax=plt.subplots(1,2,figsize=(12.8,5.1),layout='constrained')
fig.suptitle('PCA — variance conservée et erreur de reconstruction',fontsize=18,fontweight='bold')
ax[0].plot(dims,np.array(ev)*100,'o-',color='#087e80',linewidth=2);ax[0].set(xlabel='Composantes conservées',ylabel='Variance expliquée cumulée (%)',xticks=dims,ylim=(0,105))
ax[1].plot(dims,tr,'o-',label='Train',color='#2869ba');ax[1].plot(dims,va,'s--',label='Validation',color='#b65b24');ax[1].set(xlabel='Composantes conservées',ylabel='MSE de reconstruction',xticks=dims);ax[1].legend()
for a in ax:a.grid(alpha=.22);a.axvline(2,color='#087e80',alpha=.6,ls=':')
fig.savefig(out/'pca-reconstruction.png',dpi=180,facecolor='white');plt.close(fig)
