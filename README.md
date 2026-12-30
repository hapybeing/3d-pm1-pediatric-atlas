# 3D-PM1: Calibrated Long-Range 3D Spatial Hotspots for Pan-Pediatric Variant Interpretation

[![3D-PM1 Integrity Audit](https://github.com/hapybeing/3d-pm1-pediatric-atlas/actions/workflows/audit.yml/badge.svg)](https://github.com/hapybeing/3d-pm1-pediatric-atlas/actions/workflows/audit.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-teal.svg)](LICENSE)

An open-source, zero-leakage computational genetics framework and interactive clinician lookup tool mapping **28,309 sequence-verified ClinVar missense variants** (**18,371 unresolved VUS**) across **28 pediatric rare disease genes** (Neuro/DEE, Cardiac/Arrhythmia, and Metabolic/Lysosomal) onto AlphaFold 3D structures and experimental human Cryo-EM homotetramers.

## Key Verified Findings

| Benchmark / Stress Test | Cohort / Dataset | Result | Significance |
| :--- | :--- | :--- | :--- |
| **Pan-Pediatric 28-Gene LR-3D** | 5,403 P/LP vs. 866 B/LB (3 organ classes) | **AUC = 0.8078** [95% CI 0.796–0.821] | $p = 4.5\times 10^{-189}$; **LR+ = 26.12× (`PM1_Strong`)** |
| **Pediatric DEE 10-Gene LR-3D** | 2,681 P/LP vs. 634 B/LB | **AUC = 0.8658** [95% CI 0.852–0.879] | $p = 3.0\times 10^{-183}$; **LR+ = 29.19× (`PM1_Strong`)** |
| **Burial + UniProt Domain Orthogonality** | DEE ($N=2,923$) / Pan-Ped ($N=5,740$) | **LRT $\chi^2 = 14.51$** (OR = 2.07) / **$\chi^2 = 13.10$** | $p = 1.39\times 10^{-4}$ / $p = 2.96\times 10^{-4}$ strictly above 4 VEPs + 1D + Burial |
| **Strict Temporal Holdout (2023–2026)** | Train $\le 2022 \to$ Test $\ge 2023$ ($N=1,288$) | **AUC = 0.8431** | $p = 5.36\times 10^{-84}$; **LR+ = 16.73×** (240 P/LP vs. 5 B/LB) |
| **gnomAD Population Control Swap** | 2,681 P/LP vs. 193 gnomAD ($\text{AF}>5\times 10^{-5}$) | **AUC = 0.8717** | $p = 3.69\times 10^{-67}$; **LR+ = 17.96×** (1,117 vs. 4) |
| **Leave-One-Gene-Out Calibration** | 9 powered unseen genes (+ transparent `SYNGAP1` null) | **Held-out LR+ 4.21×–114.14×** | **Median LR+ = 14.55×** (`PM1_Moderate`–`Strong`) |
| **Zero-Shot Cross-Paralog 3D Transfer** | 8/8 genes with **0% target labels** | **AUC 0.722–0.927** | Includes cross-organ **Brain↔Heart** (`SCN5A` 0.845, `KCNQ2` 0.812) |
| **3D GoF vs. LoF Separation (`KCNQ2`)** | 41 GoF vs. 170 LoF (MaveDB patch-clamp) | **LOO Full-3D AUC = 0.8123** | $p = 5.53\times 10^{-10}$ (LR-3D AUC = 0.7562, $p = 3.47\times 10^{-7}$) |
| **Cryo-EM Quaternary Interfaces** | `PDB:7CR0` (`KCNQ2`), `PDB:6UZZ` (`KCNQ1`) | **64.5% / 59.3% P/LP at interfaces** | Rescues **97 trans-subunit VUS** missed by monomers |

### Multi-Fold Live Wet-Lab MaveDB Replication (>20,000 Assayed Measurements)

| Gene | Protein Fold / Disease | MaveDB URN & Experimental Assay | Assayed ($n$) | LR-3D Spearman $\rho$ | $p$-value |
| :--- | :--- | :--- | ---: | ---: | ---: |
| **KCNQ2** | Voltage-gated $K^+$ channel (DEE7) | `urn:mavedb:00000664-a-1` (Automated patch-clamp +40 mV) | 301 | **−0.316** | $2.17\times 10^{-8}$ |
| **PTEN** | Lipid phosphatase (Pediatric PHTS/Autism) | `urn:mavedb:00000054-a-1` (Lipid phosphatase activity DMS) | 7,260 | **−0.264** | $1.17\times 10^{-115}$ |
| **PTEN** | Lipid phosphatase (Cellular abundance) | `urn:mavedb:00000102-0-1` (VAMP-seq combined) | 5,083 | **−0.267** | $1.01\times 10^{-83}$ |
| **TP53** | Transcription factor (Li-Fraumeni) | `urn:mavedb:00000068-0-1` (Tri-assay saturation screen) | 7,448 | **+0.569** | $< 10^{-300}$ |
| **SCN5A** | Cardiac $Na^+$ channel (Brugada/LQT3) | `urn:mavedb:00001233-a-1` (Automated patch-clamp HEK293T) | 32 | −0.286 | 0.113 (underpowered) |

## Repository Structure
- `docs/3D_PM1_Pan_Pediatric_Preprint.tex` — Complete bioRxiv-ready LaTeX manuscript source.
- `data/` — Verified benchmark tables, LOGO calibration audit, zero-shot cross-paralog results, multi-fold MaveDB replication, and JSON audit logs.
- `outreach/FOUNDATION_OUTREACH_PACKETS.md` — Ready-to-send Tier-1A VUS shortlists for KCNQ2, STXBP1, SCN1A (Dravet), and CDKL5 foundations.
- `scripts/` — Reproducible Python ingestion, zero-drift Empirical Bayes calibration, multi-fold MaveDB replication, and zero-dependency integrity verification (`scripts/verify_integrity.py`).
- `.github/workflows/audit.yml` — Continuous GitHub Actions verification suite.
- *Full Release Archive (`3D_PM1_Complete_Release_Bundle.zip`)* — Includes the compiled PDF preprint, the 1,763-VUS interactive Clinician Variant Explorer (`index.html`), and the complete 18,371-VUS CSV atlas.

## Reproducibility & Automated Verification
```bash
python3 scripts/verify_integrity.py
```
All committed tables, multi-fold MaveDB assays, LOGO calibration bounds, and clinical disclaimers are continuously verified on every push by GitHub Actions (`.github/workflows/audit.yml`).

## Clinical Disclaimer
All 3D-PM1 scores and prioritized VUS shortlists are **research-grade computational evidence** designed to prioritize functional assays and assist ClinGen Variant Curation Expert Panels. They must **not** be used as standalone clinical diagnoses or treatment directives.
