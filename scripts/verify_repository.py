"""Offline checks for the reviewer source package (not the full Kaggle rerun)."""
from pathlib import Path
import ast, hashlib, json, tempfile, re, zipfile

ROOT = Path(__file__).resolve().parents[1]
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def code_cells(path):
    doc = json.loads(path.read_text())
    assert doc["nbformat"] == 4
    ids = set()
    for c in doc["cells"]:
        assert c["id"] not in ids
        ids.add(c["id"])
        if c["cell_type"] == "code":
            assert c["outputs"] == [] and c["execution_count"] is None
            yield "".join(c["source"])

def load_defs(src, names, context):
    tree = ast.parse(src)
    if len(tree.body) == 1 and isinstance(tree.body[0], ast.If):
        tree = ast.Module(body=tree.body[0].body, type_ignores=[])
    mod = ast.Module(body=[node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in names], type_ignores=[])
    assert len(mod.body) == len(names)
    exec(compile(mod, "<notebook functions>", "exec"), context)

def verify():
    notebooks = sorted((ROOT / "notebooks").glob("*.ipynb"))
    assert len(notebooks) == 3
    cells = [list(code_cells(n)) for n in notebooks]
    for group in cells:
        for src in group:
            ast.parse(src)
            assert not re.search(r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}", src)
            assert "GITHUB_TOKEN" not in src and "kaggle_secrets" not in src
    assert any("def train_cnn(" in src for src in cells[2])
    print("Notebook JSON, code syntax, cleared outputs and credential-pattern checks: PASS", [len(g) for g in cells])
    expected = {}
    for filename in ("research_master_manifest.json","phase03_final_manifest.json","phase04_final_manifest.json"):
        m = json.loads((ROOT / "manifests" / filename).read_text())
        for item in m["files"]:
            path = item["path"].replace("results/classical_v1/","results/classical/").replace("results/cnn_v1/","results/cnn/")
            if (ROOT / path).is_file():
                assert path not in expected or expected[path] == item["sha256"]
                expected[path] = item["sha256"]
    tracked = {p.relative_to(ROOT).as_posix() for dir in ("results","publication")
               for p in (ROOT / dir).rglob("*") if p.is_file()}
    assert tracked == set(expected) and len(expected) == 138
    for p,h in expected.items():
        assert sha(ROOT / p) == h, p
    print("138 historical result/publication artifact checksums: PASS")
    from PIL import Image
    for p in (ROOT/"publication/figures").glob("*.png"):
        with Image.open(p) as img:
            assert img.format == "PNG" and img.info.get("dpi",(0,0))[0] >= 299
            img.verify()
    pdfs = list((ROOT/"publication/figures").glob("*.pdf"))
    assert len(pdfs) == 9
    assert all(p.read_bytes().startswith(b"%PDF-") for p in pdfs)
    print("9 PNG files (300 dpi) and 9 PDF headers: PASS")
    import numpy as np
    import pandas as pd
    from scipy import sparse
    from itertools import product
    from sklearn.feature_extraction.text import CountVectorizer
    from sklearn.preprocessing import normalize
    from sklearn.metrics import f1_score
    context = dict(np=np,pd=pd,sparse=sparse,product=product,CountVectorizer=CountVectorizer,normalize=normalize)
    load_defs(next(x for x in cells[1] if "def build_vectorizer(" in x),
              {"build_vectorizer","extract_kmers"},context)
    for alphabet, seq, k, counts in [("ACGT","ATGCATGC",2,{"AT":2,"TG":2,"GC":2,"CA":1}),
                                     ("ACDEFGHIKLMNPQRSTVWY","ACACA",2,{"AC":2,"CA":2})]:
        vec,vocab=context["build_vectorizer"](alphabet,k)
        x=context["extract_kmers"](pd.Series([seq]),vec,k).toarray()[0]
        for word,n in counts.items():
            assert np.isclose(x[vocab[word]], n/(len(seq)-k+1))
        assert np.isclose(x.sum(),1)
    print("DNA and protein k-mer numerical smoke tests: PASS")
    ctx=dict(np=np,f1_score=f1_score,BOOTSTRAP_ROUNDS=100,PERMUTATION_ROUNDS=99,BATCH_SIZE=16)
    load_defs(next(x for x in cells[2] if "def paired_cluster_statistics(" in x),
              {"macro_f1_from_counts","paired_cluster_statistics"},ctx)
    y=np.array([0,0,1,1,0,1,0,1])
    a=np.array([0,1,1,0,0,1,1,1])
    b=y.copy()
    stats=ctx["paired_cluster_statistics"](y,a,b,np.array([0,0,1,1,2,2,3,3]),2,42)
    assert np.isclose(stats["delta_f1"],1-f1_score(y,a,average="macro"))
    assert 0 < stats["p_raw"] <= 1
    print("Paired cluster statistics synthetic smoke test: PASS")
    # Check that the retained output tables agree on the primary comparisons.
    stats=pd.read_csv(ROOT/"results/final_evaluation_v1/paired_cluster_statistical_analysis.csv")
    final=pd.read_csv(ROOT/"results/final_evaluation_v1/final_test_results.csv")
    assert len(final)==30 and final.run_id.is_unique
    for row in stats.itertuples():
        subset=final[(final.dataset==row.dataset)&(final.primary_comparison==True)]
        assert len(subset)==2
        a=subset.loc[subset.model==row.classical_model,"macro_f1"].iloc[0]
        b=subset.loc[subset.model=="CNN","macro_f1"].iloc[0]
        assert np.isclose(b-a,row.delta_f1,atol=1e-8)
    print("30 recorded evaluations and paired score consistency: PASS")
    print("Full data/model/GPU reproduction: NOT RUN (external binary evidence required).")

if __name__=="__main__":
    verify()
