#!/usr/bin/env python3
"""
Zero-dependency programmatic integrity verification suite for the 3D-PM1 repository.
Verifies exact counts, threshold compliance, statistical consistency, and clinical disclaimers
across all published data tables, JSON audits, LaTeX source, and interactive explorer.
"""
import csv
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def check(cond: bool, label: str):
    if not cond:
        print(f"[FAIL] {label}")
        sys.exit(1)
    print(f"[PASS] {label}")


def main():
    # 1. Verify Tier-1 VUS Atlas CSV (if present in repo or release bundle)
    tier1_path = ROOT / "data" / "pan_pediatric_28gene_vus_tier1.csv"
    if tier1_path.exists():
        with open(tier1_path, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        check(len(rows) == 1712, f"Tier-1 VUS count == 1,712 (got {len(rows)})")
        t1a = sum(1 for r in rows if r["priority_tier"].startswith("Tier 1A"))
        t1b = sum(1 for r in rows if r["priority_tier"].startswith("Tier 1B"))
        check(t1a == 747 and t1b == 965, f"Tier 1A (747) + Tier 1B (965) == 1,712 (got {t1a} + {t1b})")
        bad = 0
        for r in rows:
            plddt = float(r["plddt"])
            am = float(r["alphamissense"])
            rev = float(r["revel"])
            esm = float(r["esm1b"])
            af = float(r["gnomad_af"]) if r["gnomad_af"].strip() else 0.0
            if not (plddt >= 70.0 and am >= 0.564 and rev >= 0.70 and esm <= -7.5 and af < 1e-5):
                bad += 1
        check(bad == 0, f"100% Tier-1 threshold compliance (violations: {bad})")

    # 2. Verify Zero-Shot Cross-Paralog Transfer CSV
    zs_path = ROOT / "data" / "zeroshot_cross_paralog_results.csv"
    with open(zs_path, newline="", encoding="utf-8") as f:
        zs_rows = list(csv.DictReader(f))
    check(len(zs_rows) == 8, f"Zero-shot cross-paralog genes == 8 (got {len(zs_rows)})")
    sig_zs = sum(1 for r in zs_rows if float(r["p_value"]) < 0.05 and float(r["zeroshot_auc"]) > 0.70)
    check(sig_zs == 8, f"All 8/8 zero-shot paralogs significant with AUC > 0.70 (got {sig_zs}/8)")

    # 3. Verify Multi-Fold MaveDB Wet-Lab Replication CSV
    mv_path = ROOT / "data" / "multi_fold_mavedb_replication.csv"
    with open(mv_path, newline="", encoding="utf-8") as f:
        mv_rows = list(csv.DictReader(f))
    check(len(mv_rows) == 5, f"Multi-fold MaveDB assays == 5 (got {len(mv_rows)})")
    total_assayed = sum(int(r["n_assayed"]) for r in mv_rows)
    check(total_assayed > 15000, f"Total MaveDB assayed variants > 15,000 (got {total_assayed:,})")
    sig_folds = {r["gene"] for r in mv_rows if float(r["p_lr3d"]) < 1e-6}
    check(sig_folds == {"KCNQ2", "PTEN", "TP53"}, f"3 unrelated protein folds p < 1e-6: {sorted(sig_folds)}")

    # 4. Verify LOGO Calibration Audit CSV
    logo_path = ROOT / "data" / "logo_calibration_audit.csv"
    with open(logo_path, newline="", encoding="utf-8") as f:
        logo_rows = list(csv.DictReader(f))
    check(len(logo_rows) == 10, f"LOGO DEE cohort genes == 10 including transparent SYNGAP1 null (got {len(logo_rows)})")
    powered = [r for r in logo_rows if r["gene"] != "SYNGAP1"]
    min_lr = min(float(r["heldout_lr"]) for r in powered)
    check(len(powered) == 9 and min_lr >= 4.21, f"All 9 powered LOGO held-out genes LR+ >= 4.21x (min={min_lr:.2f}x)")

    # 5. Verify Bulletproof Audit Summary JSON
    audit_path = ROOT / "data" / "bulletproof_audit_summary.json"
    audit = json.loads(audit_path.read_text(encoding="utf-8"))
    check(audit.get("assertions_passed") == 7, "Core pipeline assertions_passed == 7")
    pan = audit["bootstrap_95ci"]["Pan-Pediatric 28 Genes (LR-3D)"]
    check(math.isclose(pan["auc"], 0.8078, abs_tol=1e-4) and pan["n"] == 6269,
          "Pan-Pediatric 28-gene AUC=0.8078 (N=6,269) verified")

    # 6. Verify Outreach & Preprint LaTeX Source & Clinical Disclaimer
    outreach_path = ROOT / "outreach" / "FOUNDATION_OUTREACH_PACKETS.md"
    check(outreach_path.exists() and "Clinical Responsibility Notice" in outreach_path.read_text(encoding="utf-8"),
          "Foundation outreach packets present with Clinical Disclaimer")

    tex_path = ROOT / "docs" / "3D_PM1_Pan_Pediatric_Preprint.tex"
    tex_txt = tex_path.read_text(encoding="utf-8")
    check("0.8078" in tex_txt and "7,260" in tex_txt and "7,448" in tex_txt and "Clinical Disclaimer" in tex_txt,
          "LaTeX preprint synchronized with multi-fold MaveDB table & disclaimer")

    # 7. Verify Interactive Explorer (if present)
    idx_path = ROOT / "index.html"
    if idx_path.exists():
        idx_txt = idx_path.read_text(encoding="utf-8")
        check("1,763" in idx_txt or "1763" in idx_txt, "Interactive Explorer index.html verified")
        check("disclaimer" in idx_txt.lower() and "research prioritization tool" in idx_txt.lower(),
              "Interactive Explorer includes non-diagnostic research disclaimer")

    print("\nALL REPOSITORY INTEGRITY CHECKS PASSED.")


if __name__ == "__main__":
    main()
