"""Tạo miền phân tích trên toàn khung MEC. Không xuất dữ liệu cá nhân ra Git."""
from pathlib import Path
import re
import pandas as pd
import numpy as np
from paths import ROOT, REPORT
OUT=REPORT/"tables"
RAW=ROOT/"data/raw"
cols = """SEQN WTMECPRP SDMVSTRA SDMVPSU RIDAGEYR MCQ160F SLQ300 SLQ310
SLQ320 SLQ330 SLD012 SLD013 RIAGENDR RIDRETH1 DMDEDUC2 INDFMPIR OCD150
SMQ020 ALQ111 PAQ605 PAQ620 PAQ635 PAQ650 PAQ665 BMXBMI BPQ020 DIQ010
SLQ030 SLQ040""".split()
x=None
for key in 'DEMO MCQ SLQ BMX BPQ DIQ OCQ SMQ ALQ PAQ'.split():
    frame=pd.read_sas(RAW/f'P_{key}.xpt', encoding="latin1")
    frame=frame.loc[:,frame.columns.intersection(cols)]
    if x is not None:
        assert frame.SEQN.isin(x.SEQN).all()
        x=x.merge(frame,on="SEQN",how="left",validate="one_to_one")
    else:
        x=frame
x=x[cols].copy()
# pandas.read_sas có thể giải mã số 0 của XPORT thành 2**(-260).
# Không có phép đo NHANES nào trong danh sách đạt độ nhỏ này.
for column in x.select_dtypes(include="number"):
    x.loc[x[column].abs() < 1e-65,column]=0
x.isna().sum().rename("missing").to_frame().assign(percent=lambda df:100*df.missing/len(x)).to_csv(OUT/"missing_raw.csv",index_label="column")

assert x.SEQN.is_unique and x.SEQN.notna().all()
d = x[["SEQN","WTMECPRP","SDMVSTRA","SDMVPSU"]].copy()
d["age"] = x.RIDAGEYR
def clock(value):
    if pd.isna(value) or str(value).strip() in {"","77777","99999","77777.0","99999.0"}:
        return np.nan
    m = re.fullmatch(r"(\d{1,2}):(\d{2})(?::00)?", str(value).strip())
    if m and int(m[1]) < 24 and int(m[2]) < 60:
        return int(m[1])*60 + int(m[2])
    raise ValueError(f"Unrecognized clock value {value!r}")

def yesno(column):
    return x[column].map({1:1, 2:0})

a,b,c,e = [x[n].map(clock) for n in ["SLQ300","SLQ310","SLQ320","SLQ330"]]
wd, we = (b-a)%1440, (e-c)%1440
d["wd"], d["we"] = wd/60, we/60
d["wcs"] = (we-wd)/60
signed = ((c+we/2-a-wd/2+720)%1440-720)/60
d["sjl"] = abs(signed)
d["wcs_cat"] = pd.cut(d.wcs,[-np.inf,0,1,2,np.inf],right=False,labels=["neg","ref","mid","high"])
d["wd_cat"] = pd.cut(d.wd,[-np.inf,6,7,8,np.inf],right=False,labels=["lt6","6to7","7to8","ge8"])
d["stroke"], d["htn"] = yesno("MCQ160F"),yesno("BPQ020")
d["diabetes"] = x.DIQ010.map({1:1,2:0,3:0})
d["female"] = x.RIAGENDR.map({1:0,2:1})
d["race"] = x.RIDRETH1.where(x.RIDRETH1.isin([1,2,3,4,5]))
d["edu"] = x.DMDEDUC2.map({1:1,2:1,3:2,4:3,5:3})
d["pir"] = x.INDFMPIR.where(x.INDFMPIR.between(0,5))
d["employed"] = x.OCD150.map({1:1,2:1,3:0,4:0})
d["smoke"], d["alcohol"] = yesno("SMQ020"), yesno("ALQ111")
pa=x[["PAQ605","PAQ620","PAQ635","PAQ650","PAQ665"]]
d["active"] = np.select([pa.eq(1).any(axis=1),pa.eq(2).all(axis=1)],[1,0],default=np.nan)
d["bmi"] = x.BMXBMI.where(x.BMXBMI.gt(0))
for target,col in [("snore","SLQ030"),("apnea","SLQ040")]:
    d[target] = x[col].map({0:0,1:0,2:1,3:1})
for col in ["SLD012","SLD013"]:
    d[col] = x[col].where(x[col].between(3,13.5))
cov = "female race edu pir employed smoke alcohol active bmi htn diabetes".split()
stages = [("Tất cả người tham gia", pd.Series(True,index=x.index)),("Trọng số MEC dương và đủ tầng, cụm",d.WTMECPRP.gt(0)&d.SDMVSTRA.notna()&d.SDMVPSU.notna()),("Từ 20 tuổi",d.age.ge(20)),("Có thông tin tiền sử đột quỵ",d.stroke.notna()),("Đủ bốn mốc giờ",d.wcs.notna()),("Thời lượng hai kỳ từ 3 đến dưới 14 giờ",d.wd.between(3,14,inclusive="left")&d.we.between(3,14,inclusive="left"))]
mask=pd.Series(True,index=x.index)
flow=[]
for name,flag in stages:
    mask &=flag
    flow.append([name,int(mask.sum()),int(d.stroke[mask].sum())])
d["eligible"]=mask.astype(int)
d["complete"]=(mask & d[cov].notna().all(axis=1)).astype(int)
q=d[d.complete.eq(1)]
flow.append(["Đủ biến cho M1–M3",len(q),int(q.stroke.sum())])
flow=pd.DataFrame(flow,columns=["step","n","known_strokes"])
flow["removed"]=(-flow.n.diff()).fillna(0).astype(int)
flow.to_csv(OUT/"chon_mau.csv",index=False,encoding="utf-8-sig")
d.loc[mask].isna().sum().rename("missing").to_frame().assign(percent=lambda t:100*t.missing/mask.sum()).to_csv(OUT/"thieu_bien.csv",index_label="column")
q.groupby("wcs_cat",observed=True).stroke.agg(["size","sum"]).reset_index().to_csv(ROOT/"data/processed/wcs.csv",index=False)
d.loc[mask].groupby(["female",d.age.ge(60).rename("older")]).complete.agg(["size","sum","mean"]).to_csv(OUT/"coverage.csv")
d.loc[mask,["age","wd","we","wcs","sjl","pir","bmi"]].describe().T.to_csv(OUT/"ranges.csv")
other_covariates = [col for col in cov if col != "alcohol"]
alcohol_missing = mask & d.alcohol.isna()
alcohol_summary = {
    "eligible": int(mask.sum()),
    "missing": int(alcohol_missing.sum()),
    "missing_only_alcohol": int((alcohol_missing & d[other_covariates].notna().all(axis=1)).sum()),
    "weighted_yes_pct": 100 * np.average(q.alcohol, weights=q.WTMECPRP),
}
pd.DataFrame([alcohol_summary]).to_csv(OUT/"ruou_bia.csv", index=False)
q.groupby("wcs_cat",observed=True).stroke.agg(["size","sum"]).to_csv(OUT/"so_ca.csv")
for v,s in [("wd","SLD012"),("we","SLD013")]:
    diff=(d.loc[mask,v]-d.loc[mask,s]).abs().dropna()
    print(v,"matched",len(diff),"within 15 min",int((diff<=0.2500001).sum()))
d.to_csv(RAW/"du_lieu_phan_tich.csv",index=False)
print(flow.to_string(index=False))
print(q.groupby("wcs_cat",observed=True).stroke.agg(["size","sum"]))
print("design df",q[["SDMVSTRA","SDMVPSU"]].drop_duplicates().shape[0]-q.SDMVSTRA.nunique())
