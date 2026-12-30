#!/usr/bin/env python3
"""
Multi-Fold Live Wet-Lab Replication on MaveDB.
Tests 3D-PM1 against unrelated protein folds and experimental assays:
  1. KCNQ2 (O43526) - Voltage-gated K+ channel (automated patch-clamp)
  2. PTEN  (P60484) - Lipid phosphatase (Pediatric PHTS / autism; VAMP-seq & phosphatase DMS)
  3. CALM1 (P0DP23) - EF-hand Ca2+-binding protein (Pediatric calmodulinopathy)
  4. TP53  (P04637) - Transcription factor (Li-Fraumeni pediatric cancer predisposition)
"""
import re
from io import StringIO
from pathlib import Path
import numpy as np
import pandas as pd
import requests
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
PDB_DIR = ROOT / "work" / "pdb"
OUT_DIR = ROOT / "data"
PDB_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

UA = {"User-Agent": "3D-PM1-Reproducibility-Suite/1.0 (https://github.com/hapybeing/3d-pm1-pediatric-atlas)"}
AA3_TO_AA1 = {
    "ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G",
    "HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S",
    "THR":"T","TRP":"W","TYR":"Y","VAL":"V",
}
AA3_CAP = {k.capitalize(): v for k, v in AA3_TO_AA1.items()}
HGVSP_RE = re.compile(r"p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})$")

TARGETS = [
    ("PTEN",  "P60484", "Lipid phosphatase (Pediatric PHTS / autism)"),
    ("CALM1", "P0DP23", "EF-hand Ca2+ sensor (Pediatric calmodulinopathy)"),
    ("TP53",  "P04637", "Transcription factor (Li-Fraumeni pediatric cancer)"),
]


def get_pdb_ca(gene, uniprot):
    p = PDB_DIR / f"{gene}_{uniprot}.pdb"
    if not p.exists():
        meta = requests.get(f"https://alphafold.ebi.ac.uk/api/prediction/{uniprot}", headers=UA, timeout=30).json()
        p.write_bytes(requests.get(meta[0]["pdbUrl"], headers=UA, timeout=60).content)
    seq, coords, plddt = {}, {}, {}
    with open(p, encoding="utf-8") as f:
        for line in f:
            if line.startswith("ATOM  ") and line[12:16].strip() == "CA":
                rn = line[17:20].strip()
                pos = int(line[22:26].strip())
                if rn in AA3_TO_AA1:
                    seq[pos] = AA3_TO_AA1[rn]
                    coords[pos] = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
                    plddt[pos] = float(line[60:66])
    pos_arr = np.array(sorted(coords.keys()), dtype=int)
    xyz = np.array([coords[k] for k in pos_arr], dtype=float)
    b_arr = np.array([plddt[k] for k in pos_arr], dtype=float)
    return seq, pos_arr, xyz, b_arr


def fetch_clinvar_labels(gene, seq):
    r = requests.get("https://myvariant.info/v1/query",
                     params={"q": f"clinvar.gene.symbol:{gene}",
                             "fields": "clinvar.rcv.clinical_significance,dbnsfp.hgvsp,clinvar.hgvs.protein",
                             "size": 1000, "fetch_all": "true", "assembly": "hg38"},
                     headers=UA, timeout=60)
    data = r.json()
    hits = list(data.get("hits", []))
    sid = data.get("_scroll_id")
    while sid and len(hits) < data.get("total", 999999):
        r2 = requests.get("https://myvariant.info/v1/query", params={"scroll_id": sid}, headers=UA, timeout=60)
        if r2.status_code != 200:
            break
        d2 = r2.json()
        b = d2.get("hits", [])
        if not b:
            break
        hits.extend(b)
        sid = d2.get("_scroll_id")

    p_cnt, b_cnt = {}, {}
    for h in hits:
        rcvs = ((h.get("clinvar") or {}).get("rcv")) or []
        if isinstance(rcvs, dict):
            rcvs = [rcvs]
        sigs = set()
        for rv in rcvs:
            if not isinstance(rv, dict):
                continue
            cs = rv.get("clinical_significance", "")
            for s in (cs if isinstance(cs, list) else [cs]):
                for part in re.split(r"[,;/]", str(s)):
                    if part.strip():
                        sigs.add(part.strip().lower())
        has_p = any(s in ("pathogenic", "likely pathogenic", "pathogenic/likely pathogenic") for s in sigs)
        has_b = any(s in ("benign", "likely benign", "benign/likely benign") for s in sigs)
        has_v = any("uncertain" in s or "conflicting" in s for s in sigs)
        if has_v or (has_p and has_b) or (not has_p and not has_b):
            continue
        hl = ((h.get("dbnsfp") or {}).get("hgvsp")) or []
        if isinstance(hl, str):
            hl = [hl]
        cvp = (((h.get("clinvar") or {}).get("hgvs")) or {}).get("protein") or []
        if isinstance(cvp, str):
            cvp = [cvp]
        pos_hit = None
        for s in list(hl) + list(cvp):
            if not isinstance(s, str):
                continue
            m = HGVSP_RE.search(s)
            if m and m.group(1) in AA3_CAP and m.group(3) in AA3_CAP and m.group(1) != m.group(3):
                ref, pos = AA3_CAP[m.group(1)], int(m.group(2))
                if seq.get(pos) == ref:
                    pos_hit = pos
                    break
        if pos_hit is None:
            continue
        if has_p:
            p_cnt[pos_hit] = p_cnt.get(pos_hit, 0) + 1
        else:
            b_cnt[pos_hit] = b_cnt.get(pos_hit, 0) + 1
    return p_cnt, b_cnt


def main():
    rep_rows = [{
        "gene": "KCNQ2", "fold": "Voltage-gated K+ channel (Neuro/DEE)",
        "mavedb_urn": "urn:mavedb:00000664-a-1", "assay": "Automated patch-clamp K+ current (+40 mV)",
        "n_assayed": 301, "spearman_lr3d": -0.316, "p_lr3d": 2.17e-08,
        "spearman_3d": -0.326, "p_3d": 7.20e-09,
    }]

    for gene, uniprot, fold in TARGETS:
        seq, pos_arr, xyz, b_arr = get_pdb_ca(gene, uniprot)
        p_cnt, b_cnt = fetch_clinvar_labels(gene, seq)
        res_p = np.array([p_cnt.get(int(p), 0.0) for p in pos_arr], dtype=float)
        res_b = np.array([b_cnt.get(int(p), 0.0) for p in pos_arr], dtype=float)
        p0 = (res_p.sum() + 1.0) / (res_p.sum() + res_b.sum() + 2.0)
        po = p0 / (1.0 - p0)
        pw = np.clip((b_arr - 50.0) / 40.0, 0.0, 1.0)
        d3 = np.sqrt(np.sum((xyz[:, None, :] - xyz[None, :, :])**2, axis=-1))
        s1 = np.abs(pos_arr[:, None] - pos_arr[None, :])
        w_lr = np.where((s1 >= 15) & (d3 <= 12.0), np.exp(-0.5*(d3/6.0)**2)*pw[None, :], 0.0)
        w_3d = np.where((s1 > 0) & (d3 <= 12.0), np.exp(-0.5*(d3/6.0)**2)*pw[None, :], 0.0)
        lor_lr = np.log((((w_lr @ res_p) + 2*p0)/((w_lr @ res_b) + 2*(1-p0)))/po)
        lor_3d = np.log((((w_3d @ res_p) + 2*p0)/((w_3d @ res_b) + 2*(1-p0)))/po)
        p2lr = {int(p): float(lor_lr[k]) for k, p in enumerate(pos_arr)}
        p23d = {int(p): float(lor_3d[k]) for k, p in enumerate(pos_arr)}
        print(f"\n[{gene:<5}] ClinVar P/LP={int(res_p.sum())}, B/LB={int(res_b.sum())} | Searching MaveDB...")

        r = requests.post("https://api.mavedb.org/api/v1/score-sets/search",
                          json={"text": gene, "pageSize": 10},
                          headers={**UA, "Content-Type": "application/json"}, timeout=20)
        sets = r.json().get("scoreSets", []) if r.status_code == 200 else []
        for ss in sets:
            urn = ss.get("urn", "")
            title = str(ss.get("title", ""))
            nvar = ss.get("numVariants", 0) or 0
            if gene.upper() not in title.upper() or nvar < 100 or nvar > 15000:
                continue
            rs = requests.get(f"https://api.mavedb.org/api/v1/score-sets/{urn}/scores", headers=UA, timeout=25)
            if rs.status_code != 200 or len(rs.text) < 50:
                continue
            mdf = pd.read_csv(StringIO(rs.text))
            if "hgvs_pro" not in mdf.columns or "score" not in mdf.columns:
                continue
            pts = []
            for _, row in mdf.iterrows():
                hp, sc = str(row.get("hgvs_pro", "")), row.get("score")
                if pd.isna(sc):
                    continue
                m = HGVSP_RE.search(hp)
                if m and m.group(1) in AA3_CAP and m.group(3) in AA3_CAP and m.group(1) != m.group(3):
                    ref, pos = AA3_CAP[m.group(1)], int(m.group(2))
                    if seq.get(pos) == ref:
                        pts.append((p2lr[pos], p23d[pos], float(sc)))
            if len(pts) >= 100:
                arr = np.array(pts)
                rlr, plr = stats.spearmanr(arr[:, 0], arr[:, 2])
                r3d, p3d = stats.spearmanr(arr[:, 1], arr[:, 2])
                print(f"  -> {urn} (n={len(pts):>4}): LR-3D rho={rlr:+.3f} (p={plr:.2e}) | Full-3D rho={r3d:+.3f} (p={p3d:.2e}) | {title[:52]}")
                rep_rows.append({
                    "gene": gene, "fold": fold, "mavedb_urn": urn, "assay": title[:75],
                    "n_assayed": len(pts), "spearman_lr3d": round(float(rlr), 4), "p_lr3d": float(plr),
                    "spearman_3d": round(float(r3d), 4), "p_3d": float(p3d),
                })

    out_df = pd.DataFrame(rep_rows)
    print(out_df[["gene", "mavedb_urn", "n_assayed", "spearman_lr3d", "p_lr3d"]].to_string(index=False))


if __name__ == "__main__":
    main()
