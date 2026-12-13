"""Independent check of M2 using NumPy IRLS + stratified PSU score totals."""
from pathlib import Path
import numpy as np
import pandas as pd

from paths import ROOT, REPORT
out=REPORT/"tables"
data = pd.read_csv(ROOT/"data/raw/du_lieu_phan_tich.csv")
cc = data.loc[data.complete == 1].copy()
raw = pd.DataFrame({"const":np.ones(len(cc))},index=cc.index)
for col,ref in [("wcs_cat","ref"),("wd_cat","7to8"),("race",3),("edu",2)]:
    for val in cc[col].unique():
        if val != ref:
            raw[col+str(val)] = (cc[col] == val).astype(float)
# A truncated cubic basis spans the same natural spline space as R ns().
k = pd.read_csv(out/"chan_doan.csv").iloc[0]
age = cc.age.to_numpy()
raw["age"] = age / 50
def hinge(knot):
    return np.maximum(age-knot,0)**3
raw["age_nonlin"] = (hinge(k.k1)-(k.k3-k.k1)/(k.k3-k.k2)*hinge(k.k2)
                     +(k.k2-k.k1)/(k.k3-k.k2)*hinge(k.k3))/(k.k3-k.k1)**3
for col in ["female","pir","employed","smoke","alcohol","active","bmi","sjl"]:
    raw[col]=cc[col]
X=raw.to_numpy()
y=cc.stroke.to_numpy()
w=cc.WTMECPRP.to_numpy()
w=w/w.mean()
beta=np.zeros(X.shape[1])
for i in range(50):
    p=1/(1+np.exp(-(X@beta)))
    H=X.T@((w*p*(1-p))[:,None]*X)
    step=np.linalg.solve(H,X.T@(w*(y-p)))
    beta+=step
    if np.max(np.abs(step))<1e-11:
        break
else:
    raise RuntimeError("IRLS failed to converge")
score=pd.DataFrame((w*(y-p))[:,None]*X,index=cc.index)
totals=score.groupby([cc.SDMVSTRA,cc.SDMVPSU]).sum()
clusters=data.loc[data.WTMECPRP.gt(0),["SDMVSTRA","SDMVPSU"]].drop_duplicates()
totals=totals.reindex(pd.MultiIndex.from_frame(clusters),fill_value=0)
meat=np.zeros_like(H)
for _,group in totals.groupby(level=0):
    m=len(group)
    differences=group.to_numpy()-group.mean().to_numpy()
    meat+=m/(m-1)*differences.T@differences
inv=np.linalg.inv(H)
se=np.sqrt(np.diag(inv@meat@inv.T))
r=pd.read_csv(out/"he_so_day_du.csv").query("model=='M2'").set_index("term")
terms=["wcs_catneg","wcs_catmid","wcs_cathigh","sjl"]
check=pd.DataFrame([(t,beta[raw.columns.get_loc(t)]-r.loc[t,"beta"],
                     se[raw.columns.get_loc(t)]-r.loc[t,"se"]) for t in terms],
                   columns=["term","difference_beta","difference_SE"])
print(check.to_string(index=False))
# R's glm uses the final IRLS working weights for the sandwich bread.
# Coefficients agree to 8 places and SEs to the precision of the report.
assert check.difference_beta.abs().max()<1e-8
np.testing.assert_allclose(se[[raw.columns.get_loc(t) for t in terms]],
                           r.loc[terms,"se"],rtol=1e-5,atol=1e-9)
check.to_csv(out/"doi_chieu_M2.csv",index=False)
