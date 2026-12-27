# Reproducibility

## Kaggle source notebooks

1. https://www.kaggle.com/code/mramirasgari/01-dna-protein-data-audit
2. https://www.kaggle.com/code/mramirasgari/02-bioseq-kmer-feature-engineering
3. https://www.kaggle.com/code/mramirasgari/03-bioseq-cnn-experiments

Notebook outputs were cleared from Git-tracked source copies.
Validated results and frozen artifacts are retained in the
Release archive and results directories.

Use the frozen data version 1.0.0 and verify SHA256 checksums
before loading saved models.

The primary CNN comparison uses seed 42.
Secondary stability analysis uses 42, 123, 2024, 2025, 2026.

The test split must not be used for model selection.

The original notebooks require cleanup before a complete
uninterrupted Run All can be guaranteed. Kaggle-specific
paths and environment configurations are retained.

Exact observed software versions are stored in the manifests.
