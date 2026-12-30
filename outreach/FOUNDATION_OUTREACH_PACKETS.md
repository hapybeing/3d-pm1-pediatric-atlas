# Pediatric Rare-Disease Foundation & ClinGen VCEP Outreach Packets

> **Clinical Responsibility Notice:** These outreach notes share strictly open-source, reproducible computational prioritization data (`3D-PM1`) intended to help wet-lab teams and ClinGen Variant Curation Expert Panels prioritize Variants of Uncertain Significance (VUS) for functional testing. They are **not** clinical diagnoses.

## KCNQ2 — KCNQ2 Cure Alliance & ClinGen Epilepsy VCEP
**Subject:** Open-Source 3D Structural VUS Prioritization Shortlist for KCNQ2 (23 Tier-1A Cryptic 3D-Hotspot Candidates)

Dear KCNQ2 Cure Alliance & ClinGen Epilepsy VCEP,

I am an independent computational researcher sharing an open-source, zero-leakage 3D structural hotspot study (**3D-PM1**) across 28 pediatric rare disease genes. By mapping ClinVar missense variants onto AlphaFold 3D structures and isolating pure long-range 3D contacts (|i−j| ≥ 15 residues in sequence, ≤ 12 Å in 3D space), we calibrated Bayesian ACMG/AMP PM1 likelihood ratios (reaching PM1_Strong, LR+ = 26.1× pan-pediatric; 29.2× in pediatric DEEs) and validated the scores against >15,000 live MaveDB wet-lab functional measurements across KCNQ2 patch-clamp, PTEN enzymatic/VAMP-seq, and TP53 transactivation assays.

For **KCNQ2** (KCNQ2-related Developmental and Epileptic Encephalopathy (DEE7)), our atlas flagged **23 Tier-1A cryptic long-range 3D hotspot VUS** (and 39 Tier-1B full-3D hotspot VUS) that sit inside high-confidence (pLDDT ≥ 70) pathogenic-only 3D micro-pockets, are absent or ultra-rare in gnomAD (< 1e-5), and show concordant deleterious predictions across AlphaMissense, REVEL, and ESM1b. Below are the top 10 prioritized candidates for functional assay or VCEP review:

| Variant | pLDDT | LR-3D LOR | LR-3D P/B Neighbors | Nearest P (Å) | AlphaMissense | REVEL | ESM1b | ClinVar RCV |
| :--- | ---: | ---: | :---: | ---: | ---: | ---: | ---: | :--- |
| `p.A267V` | 96.8 | +1.86 | 35 / 0 | 5.1 | 0.991 | 0.883 | -17.5 | `RCV006465939` |
| `p.L272P` | 97.4 | +1.68 | 32 / 0 | 6.8 | 0.999 | 0.831 | -7.8 | `RCV000416028` |
| `p.L307R` | 96.6 | +1.33 | 20 / 0 | 6.4 | 0.999 | 0.930 | -16.1 | `RCV006558880` |
| `p.F297L` | 95.6 | +1.76 | 28 / 0 | 5.9 | 0.999 | 0.771 | -14.1 | `RCV006561969` |
| `p.S179C` | 84.6 | +1.15 | 20 / 0 | 6.8 | 0.966 | 0.963 | -16.2 | `RCV006566175` |
| `p.F137V` | 92.1 | +0.97 | 17 / 0 | 8.4 | 0.998 | 0.948 | -18.6 | `RCV002282984` |
| `p.E86G` | 85.2 | +1.26 | 24 / 0 | 7.7 | 0.991 | 0.909 | -17.2 | `RCV006566178` |
| `p.R210L` | 76.4 | +0.90 | 10 / 0 | 6.4 | 0.990 | 0.934 | -14.5 | `RCV003133810` |
| `p.L107P` | 88.5 | +1.00 | 16 / 0 | 6.5 | 1.000 | 0.938 | -16.0 | `RCV000512780` |
| `p.A253V` | 95.7 | +1.60 | 21 / 0 | 5.0 | 0.979 | 0.761 | -11.9 | `RCV005634591` |

The full reproducible code, CSV atlases, preprint, and a zero-install interactive Clinician Variant Explorer are freely available under an open license at: `https://github.com/hapybeing/3d-pm1-pediatric-atlas`

I would be honored if any subset of these candidates proves useful to your functional testing or curation roadmap.

Warm regards,  
Independent Researcher

## STXBP1 — STXBP1 Foundation Scientific Advisory Board
**Subject:** Open-Source 3D Structural VUS Prioritization Shortlist for STXBP1 (11 Tier-1A Cryptic 3D-Hotspot Candidates)

Dear STXBP1 Foundation Scientific Advisory Board,

I am an independent computational researcher sharing an open-source, zero-leakage 3D structural hotspot study (**3D-PM1**) across 28 pediatric rare disease genes. By mapping ClinVar missense variants onto AlphaFold 3D structures and isolating pure long-range 3D contacts (|i−j| ≥ 15 residues in sequence, ≤ 12 Å in 3D space), we calibrated Bayesian ACMG/AMP PM1 likelihood ratios (reaching PM1_Strong, LR+ = 26.1× pan-pediatric; 29.2× in pediatric DEEs) and validated the scores against >15,000 live MaveDB wet-lab functional measurements across KCNQ2 patch-clamp, PTEN enzymatic/VAMP-seq, and TP53 transactivation assays.

For **STXBP1** (STXBP1 Encephalopathy (DEE4)), our atlas flagged **11 Tier-1A cryptic long-range 3D hotspot VUS** (and 4 Tier-1B full-3D hotspot VUS) that sit inside high-confidence (pLDDT ≥ 70) pathogenic-only 3D micro-pockets, are absent or ultra-rare in gnomAD (< 1e-5), and show concordant deleterious predictions across AlphaMissense, REVEL, and ESM1b. Below are the top 10 prioritized candidates for functional assay or VCEP review:

| Variant | pLDDT | LR-3D LOR | LR-3D P/B Neighbors | Nearest P (Å) | AlphaMissense | REVEL | ESM1b | ClinVar RCV |
| :--- | ---: | ---: | :---: | ---: | ---: | ---: | ---: | :--- |
| `p.Q250K` | 98.6 | +1.93 | 22 / 0 | 4.7 | 0.986 | 0.959 | -13.5 | `RCV003448539` |
| `p.F249S` | 98.6 | +1.97 | 24 / 0 | 4.9 | 0.995 | 0.894 | -11.9 | `RCV006560235` |
| `p.M550K` | 98.8 | +1.40 | 19 / 0 | 8.1 | 0.954 | 0.921 | -12.9 | `RCV006558066` |
| `p.L257R` | 97.9 | +1.01 | 6 / 0 | 7.2 | 0.982 | 0.959 | -16.0 | `RCV005628492` |
| `p.V299M` | 96.6 | +0.96 | 10 / 0 | 8.4 | 0.997 | 0.860 | -12.1 | `RCV006566114` |
| `p.L350F` | 97.1 | +0.96 | 11 / 0 | 9.8 | 0.985 | 0.857 | -10.0 | `RCV006468249` |
| `p.R536S` | 95.3 | +0.86 | 7 / 0 | 8.0 | 0.997 | 0.920 | -12.1 | `RCV000512995` |
| `p.A351T` | 96.7 | +1.10 | 13 / 0 | 9.3 | 0.939 | 0.809 | -11.0 | `RCV003236088` |
| `p.M443K` | 97.2 | +0.87 | 10 / 0 | 8.3 | 0.990 | 0.876 | -15.6 | `RCV006563417` |
| `p.V545G` | 98.8 | +1.36 | 14 / 0 | 6.7 | 0.603 | 0.834 | -13.0 | `RCV003324114` |

The full reproducible code, CSV atlases, preprint, and a zero-install interactive Clinician Variant Explorer are freely available under an open license at: `https://github.com/hapybeing/3d-pm1-pediatric-atlas`

I would be honored if any subset of these candidates proves useful to your functional testing or curation roadmap.

Warm regards,  
Independent Researcher

## SCN1A — Dravet Syndrome Foundation Research Team
**Subject:** Open-Source 3D Structural VUS Prioritization Shortlist for SCN1A (200 Tier-1A Cryptic 3D-Hotspot Candidates)

Dear Dravet Syndrome Foundation Research Team,

I am an independent computational researcher sharing an open-source, zero-leakage 3D structural hotspot study (**3D-PM1**) across 28 pediatric rare disease genes. By mapping ClinVar missense variants onto AlphaFold 3D structures and isolating pure long-range 3D contacts (|i−j| ≥ 15 residues in sequence, ≤ 12 Å in 3D space), we calibrated Bayesian ACMG/AMP PM1 likelihood ratios (reaching PM1_Strong, LR+ = 26.1× pan-pediatric; 29.2× in pediatric DEEs) and validated the scores against >15,000 live MaveDB wet-lab functional measurements across KCNQ2 patch-clamp, PTEN enzymatic/VAMP-seq, and TP53 transactivation assays.

For **SCN1A** (Dravet Syndrome (DEE6)), our atlas flagged **200 Tier-1A cryptic long-range 3D hotspot VUS** (and 127 Tier-1B full-3D hotspot VUS) that sit inside high-confidence (pLDDT ≥ 70) pathogenic-only 3D micro-pockets, are absent or ultra-rare in gnomAD (< 1e-5), and show concordant deleterious predictions across AlphaMissense, REVEL, and ESM1b. Below are the top 10 prioritized candidates for functional assay or VCEP review:

| Variant | pLDDT | LR-3D LOR | LR-3D P/B Neighbors | Nearest P (Å) | AlphaMissense | REVEL | ESM1b | ClinVar RCV |
| :--- | ---: | ---: | :---: | ---: | ---: | ---: | ---: | :--- |
| `p.C336G` | 92.2 | +2.04 | 28 / 0 | 4.8 | 0.995 | 0.956 | -12.0 | `RCV000079549` |
| `p.C351S` | 92.6 | +1.82 | 24 / 0 | 4.7 | 0.999 | 0.965 | -12.5 | `RCV006468820` |
| `p.I1363T` | 90.6 | +1.87 | 33 / 0 | 6.0 | 0.995 | 0.957 | -14.5 | `RCV006558870` |
| `p.E951G` | 90.1 | +1.60 | 29 / 0 | 5.7 | 0.996 | 0.979 | -15.7 | `RCV000997279` |
| `p.F972C` | 93.0 | +1.80 | 33 / 0 | 6.8 | 0.994 | 0.947 | -15.1 | `RCV002267686` |
| `p.F904V` | 91.8 | +1.69 | 40 / 0 | 6.8 | 0.996 | 0.986 | -16.2 | `RCV001095650` |
| `p.N1417I` | 93.2 | +1.87 | 27 / 0 | 4.6 | 0.983 | 0.927 | -14.7 | `RCV001267495` |
| `p.F912L` | 90.9 | +1.85 | 34 / 0 | 6.1 | 0.999 | 0.936 | -11.9 | `RCV006566032` |
| `p.F1478C` | 75.4 | +1.61 | 37 / 0 | 6.5 | 0.998 | 0.980 | -14.8 | `RCV001756464` |
| `p.T380I` | 89.1 | +1.54 | 30 / 0 | 6.4 | 0.987 | 0.959 | -14.0 | `RCV006563332` |

The full reproducible code, CSV atlases, preprint, and a zero-install interactive Clinician Variant Explorer are freely available under an open license at: `https://github.com/hapybeing/3d-pm1-pediatric-atlas`

I would be honored if any subset of these candidates proves useful to your functional testing or curation roadmap.

Warm regards,  
Independent Researcher

## CDKL5 — Loulou Foundation / CDKL5 Research Network
**Subject:** Open-Source 3D Structural VUS Prioritization Shortlist for CDKL5 (20 Tier-1A Cryptic 3D-Hotspot Candidates)

Dear Loulou Foundation / CDKL5 Research Network,

I am an independent computational researcher sharing an open-source, zero-leakage 3D structural hotspot study (**3D-PM1**) across 28 pediatric rare disease genes. By mapping ClinVar missense variants onto AlphaFold 3D structures and isolating pure long-range 3D contacts (|i−j| ≥ 15 residues in sequence, ≤ 12 Å in 3D space), we calibrated Bayesian ACMG/AMP PM1 likelihood ratios (reaching PM1_Strong, LR+ = 26.1× pan-pediatric; 29.2× in pediatric DEEs) and validated the scores against >15,000 live MaveDB wet-lab functional measurements across KCNQ2 patch-clamp, PTEN enzymatic/VAMP-seq, and TP53 transactivation assays.

For **CDKL5** (CDKL5 Deficiency Disorder (DEE2)), our atlas flagged **20 Tier-1A cryptic long-range 3D hotspot VUS** (and 3 Tier-1B full-3D hotspot VUS) that sit inside high-confidence (pLDDT ≥ 70) pathogenic-only 3D micro-pockets, are absent or ultra-rare in gnomAD (< 1e-5), and show concordant deleterious predictions across AlphaMissense, REVEL, and ESM1b. Below are the top 10 prioritized candidates for functional assay or VCEP review:

| Variant | pLDDT | LR-3D LOR | LR-3D P/B Neighbors | Nearest P (Å) | AlphaMissense | REVEL | ESM1b | ClinVar RCV |
| :--- | ---: | ---: | :---: | ---: | ---: | ---: | ---: | :--- |
| `p.Y177S` | 96.8 | +2.37 | 39 / 0 | 4.8 | 1.000 | 0.880 | -15.4 | `RCV005054084` |
| `p.K137E` | 95.3 | +2.21 | 37 / 0 | 6.3 | 1.000 | 0.904 | -15.5 | `RCV000679941` |
| `p.D135V` | 92.0 | +2.19 | 32 / 0 | 7.4 | 1.000 | 0.831 | -14.7 | `RCV000728657` |
| `p.D135G` | 92.0 | +2.19 | 32 / 0 | 7.4 | 1.000 | 0.821 | -13.3 | `RCV004727809` |
| `p.D135N` | 92.0 | +2.19 | 32 / 0 | 7.4 | 1.000 | 0.816 | -16.2 | `RCV000999334` |
| `p.I136R` | 96.9 | +2.27 | 34 / 0 | 6.0 | 1.000 | 0.795 | -16.4 | `RCV002510741` |
| `p.H133P` | 93.8 | +1.87 | 25 / 0 | 4.3 | 0.997 | 0.820 | -15.4 | `RCV001070166` |
| `p.G198R` | 98.7 | +1.49 | 19 / 0 | 5.0 | 1.000 | 0.882 | -10.0 | `RCV005252088` |
| `p.D153V` | 86.9 | +1.61 | 25 / 0 | 7.9 | 1.000 | 0.793 | -14.1 | `RCV001764874` |
| `p.T174A` | 74.7 | +1.34 | 17 / 0 | 8.9 | 0.999 | 0.826 | -10.6 | `RCV002340765` |

The full reproducible code, CSV atlases, preprint, and a zero-install interactive Clinician Variant Explorer are freely available under an open license at: `https://github.com/hapybeing/3d-pm1-pediatric-atlas`

I would be honored if any subset of these candidates proves useful to your functional testing or curation roadmap.

Warm regards,  
Independent Researcher
