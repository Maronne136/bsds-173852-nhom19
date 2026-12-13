"""Chỉ tải tệp công khai của NCHS, lưu cục bộ ngoài Git."""
import hashlib, time, urllib.request, os, shutil
from pathlib import Path
import pandas as pd
root = Path(__file__).resolve().parents[2]
folder=root/'data/raw'
folder.mkdir(exist_ok=True,parents=True)
link="https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/"
record=[]
for key in "DEMO MCQ SLQ BMX BPQ DIQ OCQ SMQ ALQ PAQ".split():
    p=folder/f"P_{key}.xpt"
    if not p.exists() and os.getenv("NHANES_XPT"):
        shutil.copyfile(Path(os.environ["NHANES_XPT"])/p.name,p)
    if not p.exists():
        for i in range(3):
            try:
                with urllib.request.urlopen(link+p.name,timeout=80) as response:
                    content=response.read()
                if not content.startswith(b'HEADER RECORD'): raise ValueError(p.name+' không phải XPT')
                p.write_bytes(content)
                break
            except Exception:
                if i==2: raise
                time.sleep(2**i)
    h=hashlib.sha256(p.read_bytes()).hexdigest()
    frame=pd.read_sas(p,encoding='latin1')
    assert frame.SEQN.notna().all() and frame.SEQN.is_unique
    print(p.name,frame.shape,flush=True)
    record.append(dict(file=p.name,rows=len(frame),columns=len(frame.columns),bytes=p.stat().st_size,sha256=h))
csv=root/'reports/tables/inventory.csv'
csv.parent.mkdir(exist_ok=True,parents=True)
df=pd.DataFrame(record)
if csv.exists() and not df.equals(pd.read_csv(csv)):
    raise ValueError('Nguồn đã thay đổi. Đối chiếu inventory.csv trước khi phân tích.')
df.to_csv(csv,index=False)
