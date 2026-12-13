"""Đánh giá nội bộ theo cụm. Chỉ dùng xác suất ngoài phần khớp."""
from paths import REPORT,FIGURES,ROOT
import numpy as np
import pandas as pd
from scipy.stats import t,f,norm
from scipy.special import expit
from verify import cc,raw,X,y,w,beta,inv,meat,totals
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
OUT=REPORT/"tables"
FIGURES.mkdir(exist_ok=True,parents=True)
rng=np.random.default_rng(42)
psu=cc.groupby(["SDMVSTRA","SDMVPSU"]).ngroup().to_numpy()
df=len(totals)-cc.SDMVSTRA.nunique()
idx=[raw.columns.get_loc("wcs_cat"+g) for g in ["neg","mid","high"]]
C=(inv@meat@inv.T)[np.ix_(idx,idx)]
F=beta[idx]@np.linalg.solve(C,beta[idx])/3
pval=f.sf(F,3,df)
assert abs(pval-pd.read_csv(OUT/"wald.csv").iloc[1].p)<1e-4
print(f"Wald độc lập F(3,{df})={F:.5f}, p={pval:.6f}")
# Không dùng nút spline ước lượng từ tập kiểm tra.
def fit_predict(train):
    Z=X.copy()
    age=cc.age.to_numpy()
    order=np.flatnonzero(train)[np.argsort(age[train])]
    a,b,c=age[order[np.searchsorted(w[order].cumsum(),np.array([.1,.5,.9])*w[order].sum())]]
    def h(k): return np.maximum(age-k,0)**3
    Z[:,raw.columns.get_loc("age_nonlin")]=(h(a)-(c-a)/(c-b)*h(b)+(b-a)/(c-b)*h(c))/(c-a)**3
    A=Z[train]
    B=np.zeros(A.shape[1])
    for _ in range(60):
        prob=expit(A@B)
        step=np.linalg.solve(A.T@((w[train]*prob*(1-prob))[:,None]*A),A.T@(w[train]*(y[train]-prob)))
        B+=step
        if abs(step).max()<1e-9: return expit(Z[~train]@B)
    raise ArithmeticError("Không hội tụ")
fold=rng.permutation(psu.max()+1)[psu]%5
pred=np.full(len(y),np.nan)
for k in range(5): pred[fold==k]=fit_predict(fold!=k)
assert np.isfinite(pred).all()
def metrics(mask):
    ix=np.where(mask)[0]
    ix=ix[np.argsort(pred[ix])]
    z=y[ix]
    err=(z-pred[ix])**2
    _,bins=np.unique(pred[ix],return_inverse=True)
    def score(weights):
        pos=np.bincount(bins,weights*z)
        neg=np.bincount(bins,weights*(1-z))
        auc=pos@(neg.cumsum()-.5*neg)/(pos.sum()*neg.sum())
        return [auc,np.average(err,weights=weights)]
    est=score(w[ix])
    draws=[]
    for mul in factors: draws.append(score(w[ix]*mul[psu[ix]]))
    lo,hi=np.quantile(draws,[.025,.975],axis=0)
    return [len(z),int(z.sum()),est[0],lo[0],hi[0],est[1],lo[1],hi[1]]
# Bootstrap phân tầng Rao-Wu: lấy m-1 PSU có hoàn lại trong mỗi tầng.
factors=np.zeros((500,psu.max()+1))
for _,block in cc.assign(cluster=psu).groupby("SDMVSTRA"):
    ids=block.cluster.unique()
    m=len(ids)
    assert m>=2
    for row in factors:
        row[ids]=np.bincount(rng.integers(0,m,m-1),minlength=m)*m/(m-1)
groups={"Chung":y>=0,"Nam":cc.female==0,"Nữ":cc.female==1,"20–59":cc.age<60,"60+":cc.age>=60}
scores=pd.DataFrame([metrics(mask) for mask in groups.values()],index=groups.keys(),columns="n cases auc auc_lo auc_hi brier brier_lo brier_hi".split())
scores.to_csv(OUT/"validation.csv",float_format="%.7f",index_label="group")
print(scores.round(4).to_string())
cal=[]
for k in range(5):
    i=pd.qcut(pred,5,labels=False)==k
    draws=np.array([np.average(y[i],weights=w[i]*mul[psu[i]]) for mul in factors])
    cal.append([i.sum(),np.average(pred[i],weights=w[i]),np.average(y[i],weights=w[i]),*np.quantile(draws,[.025,.975])])
cal=pd.DataFrame(cal,columns=["n","predicted","observed","lo","hi"])
cal.to_csv(OUT/"calibration.csv",index=False,float_format="%.7f")
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":"#becad0","text.color":"#153049","xtick.color":"#153049","ytick.color":"#153049","axes.labelcolor":"#153049"})
teal="#00796e"
def save(name):
    plt.tight_layout(pad=1.1)
    plt.savefig(FIGURES/(name+".png"),dpi=165,facecolor="white")
    plt.close()
def fmt(a,n=2):return f"{a:.{n}f}".replace(".",",")
fig,ax=plt.subplots(figsize=(8,4.6))
lim=max(cal.hi.max(),cal.predicted.max())*110
ax.plot([0,lim],[0,lim],"--",color="#8497a1",label="Khớp hoàn toàn")
ax.errorbar(100*cal.predicted,100*cal.observed,yerr=100*np.array([cal.observed-cal.lo,cal.hi-cal.observed]),capsize=5,lw=2,fmt="o",color=teal,label="5 nhóm xác suất và KTC 95%")
ax.set(xlabel="Xác suất ước tính (%)",ylabel="Tỷ lệ quan sát (%)",xlim=(0,lim),ylim=(0,lim))
ax.legend(frameon=False,loc="upper left",fontsize=11)
save("hieu_chuan")
names=["< 0 giờ","0 đến < 1 giờ","1 đến < 2 giờ","≥ 2 giờ"]
d=pd.read_csv(OUT/"mo_ta.csv").query("term=='stroke'").set_index("group").loc[["neg","ref","mid","high"]]*100
fig,ax=plt.subplots(figsize=(9,4.5))
ax.barh(names,d["mean"],height=.52,color=["#7e9aad","#234761",teal,"#7e9aad"])
ax.errorbar(d["mean"],names,xerr=[d["mean"]-d.lo,d.hi-d["mean"]],capsize=6,fmt="none",color="#17283f")
for i,row in enumerate(d.itertuples()):ax.text(row.hi+.12,i,fmt(row.mean)+"%",va="center",fontweight="bold")
ax.invert_yaxis()
ax.set(xlim=(0,7.2),xlabel="Tỷ lệ có trọng số và KTC 95%")
save("ty_le")
a=pd.read_csv(OUT/"he_so_day_du.csv").query("model=='M2'").set_index("term").loc[["wcs_catneg","wcs_catmid","wcs_cathigh"]]
fig,ax=plt.subplots(figsize=(10,4))
ax.axvline(1,color="#7e9aad",ls="--")
for i,row in enumerate(a.itertuples()):
    ax.plot([row.lo,row.hi],[i,i],color=teal,lw=3)
    ax.scatter([row.OR],[i],s=100,color=teal)
    ax.text(2.13,i,f"{fmt(row.OR)}  ({fmt(row.lo)}–{fmt(row.hi)})",va="center",fontsize=13)
ax.set_xscale("log")
ax.set(yticks=[0,1,2],yticklabels=[names[0],*names[2:]],xlim=(.24,5.5),ylim=(2.6,-.6),xlabel="OR hiệu chỉnh và KTC 95% so với nhóm 0 đến < 1 giờ")
ax.set_xticks([.25,.5,1,2],["0,25","0,5","1","2"])
ax.xaxis.set_minor_locator(mt.NullLocator())
save("forest")
