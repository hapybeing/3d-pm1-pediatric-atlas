# 3D-PM1: Calibrated Long-Range 3D Spatial Hotspots for Pan-Pediatric Variant Interpretation

An open-source, zero-leakage computational genetics framework mapping **28,309 sequence-verified ClinVar missense variants** (**18,371 unresolved VUS**) across **28 pediatric rare disease genes** (Neuro/DEE, Cardiac/Arrhythmia, and Metabolic/Lysosomal) onto AlphaFold 3D structures and experimental human Cryo-EM homotetramers.

## Key Verified Findings

| Benchmark / Stress Test | Cohort / Dataset | Result | Significance |
| :--- | :--- | :--- | :--- |
| **Pan-Pediatric 28-Gene LR-3D** | 5,403 P/LP vs. 866 B/LB (3 organ classes) | **AUC = 0.8078** [95% CI 0.796–0.821] | p = 4.5e-189; **LR+ = 26.12x (PM1_Strong)** |
| **Pediatric DEE 10-Gene LR-3D** | 2,681 P/LP vs. 634 B/LB | **AUC = 0.8658** [95% CI 0.852–0.879] | p = 3.0e-183; **LR+ = 29.19x (PM1_Strong)** |
| **Burial + UniProt Domain Orthogonality** | DEE (N=2,923) / Pan-Ped (N=5,740) | **LRT chi2 = 14.51** (OR=2.07) / **13.10** | p = 1.39e-4 / p = 2.96e-4 strictly above 4 VEPs + 1D + Burial |
| **Strict Temporal Holdout (2023–2026)** | Train <= 2022 -> Test >= 2023 (N=1,288) | **AUC = 0.8431** | p = 5.36e-84; **LR+ = 16.73x** (240 P/LP vs. 5 B/LB) |
| **gnomAD Population Control Swap** | 2,681 P/LP vs. 193 gnomAD (AF > 5e-5) | **AUC = 0.8717** | p = 3.69e-67; **LR+ = 17.96x** (1,117 vs. 4) |
| **Leave-One-Gene-Out Calibration** | 9 powered unseen genes | **Held-out LR+ 4.21x–114.14x** | **Median LR+ = 14.55x** (PM1_Moderate–Strong) |
| **Zero-Shot Cross-Paralog 3D Transfer** | 8/8 genes with **0% target labels** | **AUC 0.722–0.927** | Cross-organ **Brain<->Heart** (SCN5A 0.845, KCNQ2 0.812) |
| **3D GoF vs. LoF Separation (KCNQ2)** | 41 GoF vs. 170 LoF (MaveDB patch-clamp) | **LOO Full-3D AUC = 0.8123** | p = 5.53e-10 (LR-3D AUC = 0.7562, p = 3.47e-7) |
| **Cryo-EM Quaternary Interfaces** | PDB:7CR0 (KCNQ2), PDB:6UZZ (KCNQ1) | **64.5% / 59.3% P/LP at interfaces** | Rescues **97 trans-subunit VUS** missed by monomers |

### Multi-Fold Live Wet-Lab MaveDB Replication (>15,000 Assayed Variants)

| Gene | Protein Fold / Pediatric Disease | MaveDB URN & Experimental Assay | Assayed (n) | LR-3D Spearman rho | p-value |
| :--- | :--- | :--- | ---: | ---: | ---: |
| **KCNQ2** | Voltage-gated K+ channel (DEE7) | `urn:mavedb:00000664-a-1` (Automated patch-clamp +40 mV) | 301 | **-0.316** | 2.17e-8 |
| **PTEN** | Lipid phosphatase (Pediatric PHTS/Autism) | `urn:mavedb:00000054-a-1` (Lipid phosphatase activity DMS) | 7,260 | **-0.264** | 1.17e-115 |
| **PTEN** | Lipid phosphatase (Cellular abundance) | `urn:mavedb:00000102-0-1` (VAMP-seq combined) | 5,083 | **-0.267** | 1.01e-83 |
| **TP53** | Transcription factor (Li-Fraumeni) | `urn:mavedb:00000068-0-1` (Tri-assay saturation screen) | 7,448 | **+0.569** | < 1e-300 |

*(A smaller cardiac `SCN5A` patch-clamp set, `urn:mavedb:00001233-a-1`, n=32, showed a consistent negative directional trend rho = -0.286, p = 0.113.)*

## Clinical Disclaimer
All 3D-PM1 scores and prioritized VUS shortlists are **research-grade computational evidence** designed to prioritize functional assays and assist ClinGen Variant Curation Expert Panels. They must **not** be used as standalone clinical diagnoses or treatment directives.
