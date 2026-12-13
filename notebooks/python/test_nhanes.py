"""Kiểm tra các liên kết và kết quả cốt lõi sau khi đổi bố cục."""
from pathlib import Path
import csv
import re
import nbformat
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
TABLES = ROOT / 'reports/tables'

def test_structure():
    for name in 'docs data notebooks prompts claims reports releases'.split():
        assert (ROOT/name).is_dir()
    assert (ROOT/'README.md').is_file()

def test_links():
    for folder in ['docs','reports','data','claims','prompts','releases','notebooks']:
        for source in (ROOT/folder).rglob('*.md'):
            check_links(source)
    check_links(ROOT/'README.md')

def check_links(source):
    for path in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)',source.read_text(encoding='utf8')):
        if not path.startswith(('http://','https://')):
            assert (source.parent/path).exists(), (source,path)

def test_notebooks():
    books=sorted((ROOT/'notebooks').glob('*.ipynb'))
    assert [p.name[:2] for p in books]==['01','02','03']
    for p in books:
        nb=nbformat.read(p,as_version=4)
        nbformat.validate(nb)
        for cell in nb.cells:
            if cell.cell_type=='code':
                compile(cell.source,str(p),'exec')
                assert 'src/' not in cell.source

def test_counts():
    counts=pd.read_csv(ROOT/'data/processed/wcs.csv')
    assert counts.wcs_cat.is_unique
    assert counts['size'].sum()==6661 and counts['sum'].sum()==323
    flow=pd.read_csv(TABLES/'chon_mau.csv')
    assert flow.n.tolist()==[15560,14300,8544,8529,8347,8313,6661]
    assert all(flow.n.diff().dropna()==-flow.removed.iloc[1:])

def test_effect():
    model=pd.read_csv(TABLES/'he_so_day_du.csv')
    row=model.query("model=='M2' and term=='wcs_catmid'").iloc[0]
    assert np.isclose(row.OR,np.exp(row.beta))
    assert np.allclose([row.OR,row.lo,row.hi],[.59,.32,1.12],atol=.005)
    wald=pd.read_csv(TABLES/'wald.csv').set_index('model')
    assert round(wald.loc['M2','p'],3)==.330

def test_evidence():
    with open(ROOT/'claims/claim_register.csv',encoding='utf-8-sig') as f:
        rows=list(csv.DictReader(f))
    assert rows
    for row in rows:
        assert (ROOT/row['evidence_path'].split('#')[0]).is_file()
