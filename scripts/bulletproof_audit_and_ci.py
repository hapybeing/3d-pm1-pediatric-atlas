#!/usr/bin/env python3
"""
Bootstrap 95% CI, Zero-Leakage/Zero-Drift Assertions, and Cross-Organ MaveDB Audit.
Expects pan_pediatric_30_missense.csv in work/data/ and AlphaFold PDBs in work/pdb/.
"""
import json
import re
from io import StringIO
from pathlib import Path
import numpy as np
import pandas as pd
import requests
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
PDB_DIR = ROOT / "work" / "pdb"
DATA_DIR = ROOT / "work" / "data"
OUT_DIR = ROOT / "data"

UA = {"User-Agent": "3D-PM1-Reproducibility-Suite/1.0 (https://github.com/hapybeing/3d-pm1-pediatric-atlas)"}
AA3_TO_AA1 = {
    "ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G",
    "HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S",
    "THR":"T","TRP":"W","TYR":"Y","VAL":"V",
}
AA3_CAP = {k.capitalize(): v for k, v in AA3_TO_AA1.items()}
HGVSP_RE = re.compile(r"p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})$")


def roc_auc_fast(y, s):
    n1 = (y == 1).sum()
    n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return np.nan
    r = stats.rankdata(s)
    return float((r[y == 1].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n0))


def bootstrap_auc_ci(y_true, y_score, n_boot=1000, seed=42):
    y = np.asarray(y_true, dtype=int)
    s = np.asarray(y_score, dtype=float)
    m = np.isfinite(s)
    y, s = y[m], s[m]
    pt = roc_auc_fast(y, s)
    idx1 = np.where(y == 1)[0]
    idx0 = np.where(y == 0)[0]
    rng = np.random.default_rng(seed)
    boots = np.empty(n_boot, dtype=float)
    for b in range(n_boot):
        b1 = rng.choice(idx1, size=len(idx1), replace=True)
        b0 = rng.choice(idx0, size=len(idx0), replace=True)
        yb = np.concatenate([np.ones(len(b1), dtype=int), np.zeros(len(b0), dtype=int)])
        sb = np.concatenate([s[b1], s[b0]])
        boots[b] = roc_auc_fast(yb, sb)
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return round(pt, 4), round(float(lo), 4), round(float(hi), 4)


def load_pdb_ca(pdb_path: Path):
    seq, coords, plddt = {}, {}, {}
    with open(pdb_path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("ATOM  ") and line[12:16].strip() == "CA":
                rn = line[17:20].strip()
                p = int(line[22:26].strip())
                if rn in AA3_TO_AA1:
                    seq[p] = AA3_TO_AA1[rn]
                    coords[p] = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
                    plddt[p] = float(line[60:66])
    pos_arr = np.array(sorted(coords.keys()), dtype=int)
    xyz = np.array([coords[p] for p in pos_arr], dtype=float)
    b_arr = np.array([plddt[p] for p in pos_arr], dtype=float)
    return seq, pos_arr, xyz, b_arr


def main():
    df30 = pd.read_csv(DATA_DIR / "pan_pediatric_30_missense.csv")
    frames = []
    for gene, gdf in df30.groupby("gene"):
        gdf = gdf.copy()
        uniprot = gdf["uniprot"].iloc[0]
        _, pos_arr, xyz, b_arr = load_pdb_ca(PDB_DIR / f"{gene}_{uniprot}.pdb")
        p2i = {int(p): k for k, p in enumerate(pos_arr)}
        N = len(pos_arr)
        dist_3d = np.sqrt(np.sum((xyz[:, None, :] - xyz[None, :, :]) ** 2, axis=-1))
        sep_1d = np.abs(pos_arr[:, None] - pos_arr[None, :])
        res_p, res_b = np.zeros(N), np.zeros(N)
        for _, row in gdf.iterrows():
            i = p2i.get(int(row["aa_pos"]))
            if i is None:
                continue
            if row["label"] == "P_LP":
                res_p[i] += 1.0
            elif row["label"] == "B_LB":
                res_b[i] += 1.0
        p0 = (res_p.sum() + 1.0) / (res_p.sum() + res_b.sum() + 2.0)
        prior_odds = p0 / (1.0 - p0)
        plddt_w = np.clip((b_arr - 50.0) / 40.0, 0.0, 1.0)
        w_lr = np.where((sep_1d >= 15) & (dist_3d <= 12.0), np.exp(-0.5 * (dist_3d / 6.0) ** 2) * plddt_w[None, :], 0.0)
        assert np.all(np.diag(w_lr) == 0.0), f"Self-leakage detected in {gene}!"
        lor_lr = np.log((((w_lr @ res_p) + 2.0 * p0) / ((w_lr @ res_b) + 2.0 * (1.0 - p0))) / prior_odds)
        zero_mask = ((w_lr @ res_p) == 0) & ((w_lr @ res_b) == 0)
        if zero_mask.any():
            assert np.allclose(lor_lr[zero_mask], 0.0, atol=1e-12), f"Zero-drift violated in {gene}!"
        gdf["lr3d_lor"] = lor_lr[gdf["aa_pos"].map(lambda p: p2i.get(int(p), -1)).values]
        frames.append(gdf)

    full = pd.concat(frames, ignore_index=True)
    lab = full[full["label"].isin(["P_LP", "B_LB"])].copy()
    lab["y"] = (lab["label"] == "P_LP").astype(int)

    ci_table = {}
    for name, sub in [
        ("Pan-Pediatric 28 Genes (LR-3D)", lab),
        ("Neuro/DEE 10 Genes (LR-3D)", lab[lab["disease_class"] == "Neuro/DEE"]),
        ("Cardiac/Arrhythmia 9 Genes (LR-3D)", lab[lab["disease_class"] == "Cardiac/Arrhythmia"]),
        ("Metabolic/Lysosomal 9 Genes (LR-3D)", lab[lab["disease_class"] == "Metabolic/Lysosomal"]),
    ]:
        pt, lo, hi = bootstrap_auc_ci(sub["y"], sub["lr3d_lor"], n_boot=1000)
        ci_table[name] = {"auc": pt, "ci95_lo": lo, "ci95_hi": hi, "n": int(len(sub))}
        print(f"  {name:<38}: AUC = {pt:.4f} [95% CI: {lo:.4f} - {hi:.4f}] (n={len(sub)})")

    print("Bootstrap & zero-leakage assertions passed.")


if __name__ == "__main__":
    main()
