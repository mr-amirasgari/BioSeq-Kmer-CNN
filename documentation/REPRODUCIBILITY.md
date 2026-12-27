# Reproducibility — reviewer revision 1.0.1

## Evidence versus source revision

The experimental evidence remains v1.0.0. The source cleanup is v1.0.1 and does not replace the historical release. The repository ZIP contains original CSVs, figures/tables and manifests, but not model binaries, sparse feature matrices, datasets or prediction arrays. The full research evidence archive was historically uploaded as a draft private GitHub release asset. Current remote availability was not checked.

Use the original trusted file:

- BioSeq_Research_Evidence_FINAL_v1.0.0.zip (524,027,776 bytes)
- SHA256: 44d2821c78dce002d10ddeaa8f305ace2f368f169b51ec6ffbae6541dc1bcb3f

It includes nine final data splits, three recorded audit reports, Phase 03/04 model checkpoints, final predictions and publication artifacts. The separate Phase 02 archive is useful for data provenance but is not required by the default review workflow. It was generated before all final data files were available; do not assume it alone restores the final splits.

The Phase 03 outer checksum changed across historical exports; the recovered archive's 151 internal files and validation results were matched, and that recovered archive is embedded in the research evidence. Its digest is a80002f757224aa156a0d8ea7221d59856fa4de74efb06fd5751f695dafe23ef.

## Run on Kaggle

For each notebook, import the .ipynb in a fresh Kaggle session; attach the evidence ZIP via a private Kaggle dataset/input. The notebooks find the exact filename under /kaggle/input; alternatively set EVIDENCE_PATH in the first code cell. Keep the evidence private unless distribution is authorized. No GitHub token or publication commands are required. The selected asset is verified by its known SHA256 and all master manifest file hashes before model deserialization.

| Notebook | Default verify mode | Optional mode |
|---|---|---|
| 01 | Frozen data checks, reverse-complement exact overlap, group integrity and recorded similarity audit reports | rebuild: raw-data download, source audit, exploratory pilot, clustering, grouping and independent similarity checks |
| 02 | Run twelve frozen classical estimators on validation features and compare predictions | retrain: generate fixed-vocabulary L1 k-mer features and run all historical classical searches |
| 03 | Restore inputs, run CNN architecture tests, predict with frozen models, compare 30 historical prediction arrays and scores, recompute statistics, generate figures | retrain: refit grid and multiseed runs, save candidate checkpoint and perform validation-only sequence-order ablation |

Notebook 03 needs CUDA; the original GPU was Tesla T4. Each notebook works from the same historical asset, not a previous notebook's live Python variables. Outputs are isolated below /kaggle/working/bioseq_review_v101/. Run in a new session to avoid stale refit artifacts. The optional refit modes are separate candidates; they deliberately do not overwrite or replace the published evidence or permit test-based selection. Notebook 02 computes test features using a fixed vocabulary but selects models exclusively on training/validation. Notebook 03 refit mode does not evaluate test.

For optional raw-data rebuild, attach the original googleai/pfam-seed-random-split input and original AVX2 MMseqs2 tarball mmseqs-linux-avx2.tar.gz (archive SHA256 7fb128b299b53e7f40d254f490a29215122c49f3fc3c56e52f14733d433b649e; version 4029ec619fdec51d29bfb43fe3b0a7ec8a74897c). Enable internet for Zenodo/Hugging Face source download. The original source code and exact dataset counts are retained, and any mismatch requires investigation. If the original binary cannot be acquired, use the frozen verification path rather than silently changing the version. An alternate Hugging Face distribution is a mirror of the same benchmark, not an independent biological dataset.

## Historical environment and protocol

See phase03_final_manifest.json, phase04_final_manifest.json, and research_master_manifest.json in manifests/ for observed versions (Python 3.13, NumPy 2.1.3, pandas 2.3.3, scikit-learn 1.6.1, SciPy 1.16.3, XGBoost 3.4.1, PyTorch 2.11.0+cu130). requirements-reference.txt lists reference dependencies; use the corresponding CUDA build of PyTorch on Kaggle. Do not load untrusted Joblib or Torch archives.

- Data: 218,190 sequences in group-aware splits; DNA identity cutoff 80%, protein cutoff 70%, coverage 80%.
- Zero detected cross-split qualifying similarity pairs after independent searches. MMseqs2 is heuristic; this does not establish zero remote homology.
- Enhancer original split had 38.0174% exact leaked test rows; the benchmark distributions are concordant mirrors.
- DNA k=1–6, protein k=1–3, frequency normalized; classical selection by validation Macro-F1.
- CNN: masked padding, multi-scale kernels 3/5/7, AdamW, class-weighted cross entropy, AMP training, early stopping by validation Macro-F1, five seeds (42, 123, 2024, 2025, 2026).
- Primary paired comparison uses seed 42; other seeds are secondary stability evidence. Paired cluster bootstrap 5,000 rounds, permutation 9,999 rounds, Holm correction.
- Historical evidence: 172 classical configurations, 24 unique CNN training runs, three order-ablation refits, 30 test evaluations. Balanced accuracy and macro precision/recall, MCC and runtime are secondary metrics.
- Protein scope is a selected 50-family Pfam subset; results cannot be generalized to all Pfam families. The group-resplit benchmarks are not directly comparable with the original official random split.

## Local validation and outstanding run

python scripts/verify_repository.py checks notebook structures and Python syntax, credential patterns, historical file checksums, figures, numerical synthetic k-mer/statistical tests, and consistency of recorded primary scores. It does not import/run all notebook cells or verify external binary evidence.

The missing training function in the exported notebook was reconstructed from the documented historical training workflow, incorporating Python-native metric scalars for weights_only=True. This restoration is not evidence of exact bitwise retraining equivalence. The revised notebooks have not been executed end-to-end on Kaggle. Exact predictions can depend on CUDA / library versions; a mismatch must be logged, not silently waived. The raw rebuild is intentionally distinct from the fixed historical dataset.

Original Kaggle notebooks (historical run records):
- https://www.kaggle.com/code/mramirasgari/01-dna-protein-data-audit
- https://www.kaggle.com/code/mramirasgari/02-bioseq-kmer-feature-engineering
- https://www.kaggle.com/code/mramirasgari/03-bioseq-cnn-experiments

The original notebook export manifest is retained under documentation/provenance/ as historical provenance, not as the checksum list for the cleaned notebooks. The new source manifest identifies the revised notebooks.
