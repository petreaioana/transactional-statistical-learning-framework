# Reproducibility Guide

## Environment

Python 3.12 is the manuscript reference environment. `environment.yml` records the exact versions reported for the analytical environment used in the manuscript. `requirements.txt` provides compatible pip constraints for public reproduction.

### Conda

```bash
conda env create -f environment.yml
conda activate transactional-statistical-learning-framework
```

### pip

```bash
python -m venv .venv
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The public scripts require only publication-safe inputs and do not access the original operational DBF files.

## Run the complete public-data reproduction

From the repository root:

```bash
python src/run_all_public.py
```

This executes three stages.

### Stage 1 — Core reproduction

```bash
python src/analysis/01_reproduce_public_core.py
```

Expected reference checks:

- 31,157 baskets;
- 139,396 item rows;
- 139,394 unique transaction-product presences;
- 710 products;
- normalized quantity entropy approximately 0.708339;
- normalized value entropy approximately 0.797710;
- 1,174 retained directional association rules.

Reference outputs are stored in `results/core_reproduction/`.

### Stage 2 — Temporal summaries and inferential reproduction

```bash
python src/analysis/03_reproduce_temporal_inference.py
```

Expected reference checks include:

- Kruskal–Wallis epsilon-squared for basket value: approximately 0.017 by weekday, 0.057 by service interval, and 0.035 by month;
- Kruskal–Wallis epsilon-squared for distinct products: approximately 0.018 by weekday, 0.039 by service interval, and 0.049 by month;
- multi-product-basket chi-square by weekday: chi-square approximately 263.76 and Cramer's V approximately 0.092;
- multi-product-basket chi-square by service interval: chi-square approximately 908.39 and Cramer's V approximately 0.171;
- weekday, service-interval, monthly, and monthly-entropy summaries.

Reference outputs are stored in `results/inference_reproduction/`.

### Stage 3 — Robustness and validation

```bash
python src/analysis/02_run_robustness_validation.py
```

Expected reference checks include:

- discovery period through 2025-12: 24,467 baskets;
- validation period from 2026-01: 6,690 baskets;
- 1,269 directional discovery rules;
- 625 rules retaining all baseline thresholds in validation;
- validation lift > 1 for 1,188 rules;
- Spearman discovery-validation support approximately 0.846;
- Spearman discovery-validation confidence approximately 0.849;
- Spearman discovery-validation lift approximately 0.803;
- NB2 estimated alpha approximately 0.4039;
- exact rank preservation between `CDS4_empirical` and `CDS6_conceptual`.

Reference outputs are stored in `results/robustness_validation/`.

## Running into a separate output directory

To avoid overwriting the checked-in reference outputs, each stage can be run with an alternative output directory:

```bash
python src/analysis/01_reproduce_public_core.py --out tmp/core_reproduction
python src/analysis/03_reproduce_temporal_inference.py --out tmp/inference_reproduction
python src/analysis/02_run_robustness_validation.py --out tmp/robustness_validation
```

## CDS verification

The empirically active prioritization score is:

```text
CDS4_empirical = 100 × [(2/7)AR + (2/7)DVS + (2/7)CI + (1/7)TS]
```

The six-component conceptual score is:

```text
CDS6_conceptual = 15 + 0.70 × CDS4_empirical
```

The public `CDS_baseline` field is numerically equivalent to `CDS6_conceptual`. The two score forms must have Spearman rho = 1 and identical sort order.

## Runtime note

The pair-enumeration benchmark reports wall-clock runtime and Python-traced peak memory. These values vary by hardware, operating system, Python build, library versions, and background load. Structural counts should reproduce; exact runtime values are not expected to be identical. The endpoints explicitly reported in the manuscript are recorded in `results/robustness_validation/10_scalability_manuscript_reference.csv`, while the full benchmark CSVs document execution-specific reruns.

## Privacy boundary

The public scripts run exclusively on publication-safe derived CSV files. Raw operational DBF files, original identifiers, private POS labels, private mappings, and internal operational identifiers are not required for public-data reproduction and are not included.

## Statistical boundary

The public workflow reproduces descriptive, entropy, non-parametric inference, effect-size, association-rule, multiplicity-screening, temporal-validation, NB2, Gamma, CDS-sensitivity, and computational-stress-test outputs reported in the manuscript. These are observational and robustness analyses. They do not convert the transactional associations into causal effects or intervention estimates.
