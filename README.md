# BioSeq-k-mer-CNN

Leakage-aware benchmarking of k-mer-based classical
machine learning and 1D convolutional neural networks
for DNA and protein sequence classification.

## Research scope

- Promoter: 36,130 sequences
- Enhancer: 113,447 sequences
- Pfam50: 68,613 sequences
- Total: 218,190 sequences
- Train: 152,733
- Validation: 32,738
- Test: 32,719

## Methods

- Logistic Regression
- Linear SVM
- Random Forest
- XGBoost
- Multi-scale 1D-CNN

The project includes 199 experimental training runs,
30 final test evaluations, five-seed CNN stability
analysis, sequence-order ablation, paired cluster
bootstrap, cluster permutation tests and Holm correction.

## Main test results

Macro-F1 for the primary seed-42 comparison:

| Model | Promoter | Enhancer | Pfam50 |
|---|---:|---:|---:|
| Logistic Regression | 0.828837 | 0.786446 | 0.977287 |
| Linear SVM | 0.830030 | 0.787707 | 0.971244 |
| Random Forest | 0.820634 | 0.689517 | 0.970022 |
| XGBoost | 0.838674 | 0.713453 | 0.979456 |
| CNN | 0.836536 | 0.844140 | 0.997112 |

## Repository structure

- notebooks: documented, output-cleared reviewer notebooks (revision 1.0.1)
- results: recorded experimental results
- publication: figures and tables
- manifests: artifact checksums and audit metadata
- documentation: reproducibility notes

## Computational evidence

Large datasets, checkpoints, predictions and additional
evidence are distributed through the private Release
v1.0.0.

## Reviewer workflow

Source revision **1.0.1**; frozen evidence remains **1.0.0**.

Read [reproducibility instructions](documentation/REPRODUCIBILITY.md). Attach the original trusted private research evidence ZIP as a Kaggle input and run each notebook in default **verify** mode. Notebook 03 requires CUDA. Optional rebuild and retrain modes use separate candidate outputs and do not overwrite the historical evidence.

Run the offline source checks with: **python scripts/verify_repository.py**.

The recorded primary CNN comparison uses seed 42. The classical comparator is selected by validation Macro-F1 (XGBoost for Promoter and Pfam50, Logistic Regression for Enhancer). Paired tests support CNN improvements on Enhancer and Pfam50, but not Promoter.

This revision passed local source checks, 138 historical result/publication checksums, and synthetic k-mer/statistics tests. A clean Kaggle run of the revised notebooks has **not** been executed or certified. Dataset weights, matrices and prediction arrays are in the private historical release, not this source archive.

Review data redistribution permissions and journal blind-review rules before sharing the repository or release publicly.
