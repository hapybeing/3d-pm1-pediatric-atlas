# 3D-PM1: Calibrated Long-Range 3D Spatial Hotspots for Pan-Pediatric Variant Interpretation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25804056.svg)](https://doi.org/10.5281/zenodo.25804056)
[![Live Variant Explorer](https://img.shields.io/badge/Live_Explorer-3D--PM1_Vercel-14b8a6?style=flat&logo=vercel)](https://3d-pm1-pediatric-atlas-rho.vercel.app)
[![3D-PM1 Integrity Audit](https://github.com/hapybeing/3d-pm1-pediatric-atlas/actions/workflows/audit.yml/badge.svg)](https://github.com/hapybeing/3d-pm1-pediatric-atlas/actions/workflows/audit.yml)

An open-source, zero-leakage computational genetics framework and interactive clinician lookup tool mapping **28,309 sequence-verified ClinVar missense variants** (**18,371 unresolved VUS**) across **28 pediatric rare disease genes** (Neuro/DEE, Cardiac/Arrhythmia, and Metabolic/Lysosomal) onto AlphaFold 3D structures and experimental human Cryo-EM homotetramers.

> **Interactive Clinician Explorer (Live):** Open **[3d-pm1-pediatric-atlas-rho.vercel.app](https://3d-pm1-pediatric-atlas-rho.vercel.app)** to search all **1,763 prioritized pediatric VUS** (747 Tier 1A, 965 Tier 1B, 51 Cold-Spot Benign) and generate one-click ClinGen PM1 Evidence Cards.

## Key Verified Findings

| Benchmark / Stress Test | Cohort / Dataset | Result | Significance |
| :--- | :--- | :--- | :--- |
| **Pan-Pediatric 28-Gene LR-3D** | 5,403 P/LP vs. 866 B/LB (3 organ classes) | **AUC = 0.8078** [95% CI 0.796–0.821] | $p = 4.5\times 10^{-189}$; **LR+ = 26.12× (`PM1_Strong`)** |
| **Pediatric DEE 10-Gene LR-3D** | 2,681 P/LP vs. 634 B/LB | **AUC = 0.8658** [95% CI 0.852–0.879] | $p = 3.0\times 10^{-183}$; **LR+ = 29.19× (`PM1_Strong`)** |
| **Burial + UniProt Domain Orthogonality** | DEE ($N=2,923$) / Pan-Ped ($N=5,740$) | **LRT $\chi^2 = 14.51$** (OR = 2.07) / **$\chi^2 = 13.10$** | $p = 1.39\times 10^{-4}$ / $p = 2.96\times 10^{-4}$ strictly above 4 VEPs + 1D + Burial |
| **Strict Temporal Holdout (2023–2026)** | Train $\le 2022 \to$ Test $\ge 2023$ ($N=1,288$) | **AUC = 0.8431** | $p = 5.36\times 10^{-84}$; **LR+ = 16.73×** (240 P/LP vs. 5 B/LB) |
| **gnomAD Population Control Swap** | 2,681 P/LP vs. 193 gnomAD ($\text{AF}>5\times 10^{-5}$) | **AUC = 0.8717** | $p = 3.69\times 10^{-67}$; **LR+ = 17.96×** (1,117 vs. 4) |
| **Leave-One-Gene-Out Calibration** | 9 powered unseen genes | **Held-out LR+ 4.21×–114.14×** | **Median LR+ = 14.55×** (`PM1_Moderate`–`Strong`) |
| **Zero-Shot Cross-Paralog 3D Transfer** | 8/8 genes with **0% target labels** | **AUC 0.722–0.927** | Includes cross-organ **Brain↔Heart** (`SCN5A` 0.845, `KCNQ2` 0.812) |
| **3D GoF vs. LoF Separation (`KCNQ2`)** | 41 GoF vs. 170 LoF (MaveDB patch-clamp) | **LOO Full-3D AUC = 0.8123** | $p = 5.53\times 10^{-10}$ (LR-3D AUC = 0.7562, $p = 3.47\times 10^{-7}$) |
| **Cryo-EM Quaternary Interfaces** | `PDB:7CR0` (`KCNQ2`), `PDB:6UZZ` (`KCNQ1`) | **64.5% / 59.3% P/LP at interfaces** | Rescues **97 trans-subunit VUS** missed by monomers |

### Multi-Fold Live Wet-Lab MaveDB Replication (>20,000 Assayed Variants)

| Gene | Protein Fold / Disease | MaveDB URN & Experimental Assay | Assayed ($n$) | LR-3D Spearman $\rho$ | $p$-value |
| :--- | :--- | :--- | ---: | ---: | ---: |
| **KCNQ2** | Voltage-gated $K^+$ channel (DEE7) | `urn:mavedb:00000664-a-1` (Automated patch-clamp +40 mV) | 301 | **−0.316** | $2.17\times 10^{-8}$ |
| **PTEN** | Lipid phosphatase (Pediatric PHTS/Autism) | `urn:mavedb:00000054-a-1` (Lipid phosphatase activity DMS) | 7,260 | **−0.264** | $1.17\times 10^{-115}$ |
| **PTEN** | Lipid phosphatase (Cellular abundance) | `urn:mavedb:00000102-0-1` (VAMP-seq combined) | 5,083 | **−0.267** | $1.01\times 10^{-83}$ |
| **TP53** | Transcription factor (Li-Fraumeni) | `urn:mavedb:00000068-0-1` (Tri-assay saturation screen) | 7,448 | **+0.569** | $< 10^{-300}$ |

*(A smaller cardiac `SCN5A` patch-clamp set, `urn:mavedb:00001233-a-1`, $n=32$, showed a consistent directional trend $\rho = -0.286, p = 0.113$.)*

## Repository Contents
- `index.html` + `data/vus_p1.tsv`–`p4.tsv` — Zero-install interactive **3D-PM1 Pan-Pediatric Clinician Variant Explorer** (live on [Vercel](https://3d-pm1-pediatric-atlas-rho.vercel.app)).
- `docs/3D_PM1_Pan_Pediatric_Preprint.tex` — Complete synchronized LaTeX preprint manuscript.
- `data/zeroshot_cross_paralog_results.csv` — Complete 8-gene zero-shot cross-paralog transfer audit.
- `data/multi_fold_mavedb_replication.csv` — Multi-fold live MaveDB wet-lab replication table.
- `outreach/FOUNDATION_OUTREACH_PACKETS.md` — Ready-to-send VUS shortlists for KCNQ2, STXBP1, SCN1A (Dravet), and CDKL5 foundations.
- `scripts/` — Full reproducible Python ingestion, zero-drift Empirical Bayes calibration, hardening, and zero-gap assertion audit suite.

## Reproducibility & Automated Verification
```bash
python3 scripts/verify_integrity.py
```
All committed tables, thresholds, multi-fold MaveDB assays, and disclaimers are continuously verified by GitHub Actions (`.github/workflows/audit.yml`).

## Citation
If you use 3D-PM1 or the Pan-Pediatric VUS Prioritization Atlas, please cite the Zenodo archive:
- **Version `v1.1.0` DOI:** [10.5281/zenodo.25804056](https://doi.org/10.5281/zenodo.25804056)
- **All-Versions Concept DOI:** [10.5281/zenodo.25803986](https://doi.org/10.5281/zenodo.25803986)

## Clinical Disclaimer
All 3D-PM1 scores and prioritized VUS shortlists are **research-grade computational evidence** designed to prioritize functional assays and assist ClinGen Variant Curation Expert Panels. They must **not** be used as standalone clinical diagnoses or treatment directives.
