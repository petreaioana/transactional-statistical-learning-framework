# Sparse Longitudinal Transaction Statistical Learning — Reproducibility Repository

Reproducibility repository for the manuscript:

**A Reproducible Statistical-Learning Framework for Sparse Longitudinal Transaction Data: Multiplicity-Screened Association Rules, Temporal Validation, and Generalized Linear Models**

**Authors**
- Marian Pompiliu Cristescu — ORCID: https://orcid.org/0000-0003-3638-4379
- Ioana Petrea — ORCID: https://orcid.org/0009-0009-3600-7857

**Target journal:** *Mathematics* (MDPI)  
**Target section:** D1: Probability and Statistics  
**Target Special Issue:** **Machine Learning, Statistics and Big Data, 2nd Edition**  
**Special Issue URL:** https://www.mdpi.com/journal/mathematics/special_issues/GX5J4WU6L2  
**Repository:** https://github.com/petreaioana/transactional-statistical-learning-framework  
**Current reproducibility release:** `v1.0.0`  
**Release date:** 31 August 2026  
**Article DOI:** pending publication  
**Archived release DOI:** pending archival deposit

## Purpose and scope

This repository provides publication-safe data, analytical code, result tables, manuscript figure assets, robustness and temporal-validation outputs, software-environment specifications, and quality-assurance materials associated with the manuscript.

The workflow combines:

- deterministic data-quality and data-veracity controls;
- sparse transaction-basket reconstruction;
- Shannon and normalized Shannon entropy;
- interpretable pairwise association-rule mining;
- pair-level chi-square screening with Benjamini-Hochberg false-discovery-rate control;
- non-parametric group comparisons and effect-size reporting;
- estimated-dispersion Negative Binomial (NB2) modelling with day-clustered uncertainty;
- Gamma generalized linear modelling for positive right-skewed basket value;
- strictly subsequent out-of-period temporal validation;
- threshold and score-weight sensitivity analysis;
- controlled computational stress testing; and
- transparent, human-reviewed rule prioritization.

The empirical analysis contains **31,157 reconstructed transaction baskets**, **139,396 retained item-level sales lines**, **710 distinct products**, and **762 active sales days**, covering 20 May 2024 to 28 June 2026.

For binary basket-product analysis, repeated occurrences of the same product within the same transaction are collapsed. The resulting sparse incidence representation contains **139,394 unique basket-product presences** across **22,121,470 potential basket-product positions**, corresponding to an incidence density of approximately **0.630%**. The unconstrained product universe contains **251,695 possible unordered product pairs**.

## Repository structure

```text
transactional-statistical-learning-framework/
├── README.md
├── CITATION.cff
├── CHANGELOG.md
├── RELEASE_NOTES_v1.0.0.md
├── LICENSE-CODE
├── DATA_LICENSE_NOTICE.md
├── environment.yml
├── requirements.txt
├── SHA256SUMS.txt
├── VERIFICATION_v1.0.0.md
├── data/
│   └── public/
│       ├── baskets_public_safe.csv
│       ├── items_public_safe.csv
│       ├── product_dictionary_public.csv
│       └── README.md
├── src/
│   ├── run_all_public.py
│   └── analysis/
│       ├── 01_reproduce_public_core.py
│       ├── 02_run_robustness_validation.py
│       └── 03_reproduce_temporal_inference.py
├── results/
│   ├── public/
│   │   ├── association_rules_validated_cds_public.csv
│   │   └── README.md
│   ├── core_reproduction/
│   │   ├── 00_core_data_profile.csv
│   │   ├── 01_core_entropy.csv
│   │   ├── 02_core_basket_descriptives.csv
│   │   ├── 03_core_association_rule_summary.csv
│   │   ├── 04_core_association_rules.csv
│   │   └── README.md
│   ├── inference_reproduction/
│   │   ├── 00_kruskal_wallis_effect_sizes.csv
│   │   ├── 01_multi_product_chi_square.csv
│   │   ├── 02_weekday_summary.csv
│   │   ├── 03_service_interval_summary.csv
│   │   ├── 04_monthly_summary.csv
│   │   ├── 05_monthly_entropy.csv
│   │   └── README.md
│   ├── robustness_validation/
│   │   ├── 00_data_audit.csv
│   │   ├── 01_discovery_validation_summary.csv
│   │   ├── 02_rule_validation_detail.csv
│   │   ├── 03_threshold_sensitivity.csv
│   │   ├── 04_nb_model_comparison.csv
│   │   ├── 05_nb2_clustered_coefficients.csv
│   │   ├── 06_gamma_sensitivity_summary.csv
│   │   ├── 07_gamma_sensitivity_coefficients.csv
│   │   ├── 08_cds_reparameterization.csv
│   │   ├── 09_cds_weight_sensitivity.csv
│   │   ├── 10_scalability_benchmark.csv
│   │   ├── 10_scalability_benchmark_extended.csv
│   │   ├── 10_scalability_manuscript_reference.csv
│   │   ├── 11_reconstructed_rules_cds.csv
│   │   ├── robustness_validation_summary.md
│   │   └── README.md
│   └── qa/
│       ├── publication_privacy_report.json
│       └── README.md
├── figures/
│   ├── manuscript/
│   │   ├── figure_01.png ... figure_13.png
│   │   └── README.md
│   └── robustness_validation/
│       └── reference robustness figures
└── docs/
    ├── DATA_DICTIONARY.md
    └── REPRODUCIBILITY.md
```

## Publication-safe datasets

The public reproduction uses three derived datasets under `data/public/`:

- `baskets_public_safe.csv`
- `items_public_safe.csv`
- `product_dictionary_public.csv`

Products are represented using stable anonymous public identifiers and publication-safe labels. The public release excludes raw FoxPro DBF files, original transaction identifiers, private POS labels, operator/waiter identifiers, table identifiers, private translation mappings, customer-level information, and other internal operational identifiers.

The public item-level file intentionally preserves the analytical structure needed for entropy, association-rule, value, and temporal analyses while removing source-system identifiers that are not necessary for reproducibility.

## Baseline analytical results

Publication-safe rule-level outputs are stored under `results/public/`. The full-sample association-rule protocol uses:

- minimum pair count: **100 baskets**;
- minimum confidence: **0.10**;
- minimum lift: **1.05**;
- Benjamini-Hochberg FDR threshold: **q ≤ 0.05**.

Under this specification, **1,174 directional association rules** are retained. Statistical significance is adjusted at the unordered-pair level before directional expansion; reverse directions are conditional interpretations of the same underlying pair-level test and are not treated as independent inferential discoveries.

The core public reproduction under `results/core_reproduction/` independently reconstructs the principal dataset, entropy, and association-rule quantities from the publication-safe CSV inputs.

## Temporal summaries and inferential reproduction

The script `src/analysis/03_reproduce_temporal_inference.py` independently reconstructs the manuscript's weekday, service-interval, and monthly summaries, monthly entropy series, Kruskal–Wallis tests with epsilon-squared effect sizes, and multi-product-basket chi-square tests with Cramer's V from the publication-safe inputs. Reference outputs are stored under `results/inference_reproduction/`.

Key reproducible effect sizes include epsilon-squared values of approximately **0.017**, **0.057**, and **0.035** for basket value by weekday, service interval, and month, and **0.018**, **0.039**, and **0.049** for distinct-product counts. Multi-product-basket tests reproduce Cramer's V of approximately **0.092** by weekday and **0.171** by service interval.

## Robustness and temporal validation

Additional validation and robustness outputs are stored under `results/robustness_validation/`.

### Out-of-period validation

Association rules were discovered using transactions from May 2024 through December 2025 and re-evaluated using January through June 2026 as a strictly subsequent validation period.

Reference results:

- discovery baskets: **24,467**;
- validation baskets: **6,690**;
- directional rules discovered: **1,269**;
- rules retaining all baseline thresholds in validation: **625 (49.3%)**;
- rules retaining lift > 1 in validation: **1,188 (93.6%)**;
- Spearman correlation, support: **0.846**;
- Spearman correlation, confidence: **0.849**;
- Spearman correlation, lift: **0.803**.

These values support substantial persistence in relative association strength while also showing temporal drift in prevalence and strict threshold retention.

### Threshold sensitivity

The documented full-sample baseline contains 1,174 rules. Moderate lift changes have little effect on the retained set:

- minimum lift 1.10: **1,173 rules**, retaining approximately **99.9%** of baseline rules;
- minimum lift 1.20: **1,152 rules**, retaining approximately **98.1%**.

Frequency and confidence thresholds have larger effects:

- minimum pair count 150: **772 rules**, retaining approximately **65.8%**;
- minimum pair count 200: **565 rules**, retaining approximately **48.1%**;
- minimum confidence 0.15: **783 rules**, retaining approximately **66.7%**;
- minimum confidence 0.20: **530 rules**, retaining approximately **45.1%**.

### Count-model robustness

The variance-to-mean ratio of distinct products per basket is approximately **3.88**, supporting an overdispersed count specification.

Reference model comparison:

- Poisson GLM AIC: **182,640.6**;
- Negative Binomial GLM with fixed alpha = 1 AIC: **160,519.1**;
- estimated-dispersion NB2 AIC: **154,216.3**;
- estimated NB2 dispersion alpha: **0.4039**.

The preferred robustness specification uses NB2 with estimated dispersion and standard errors clustered by public day identifier.

### Basket-value robustness

Gamma GLMs with log link were re-estimated with standard errors clustered by public day identifier under three scenarios:

1. full sample;
2. exclusion of the top 1% of basket values;
3. exclusion of the top 1% and basket values below 1 RON.

The late-evening multiplicative effect remains positive across all three specifications. The reference estimates are approximately **2.48×**, **2.94×**, and **2.88×**, respectively. The direction is robust while the magnitude is sensitive to extreme-value treatment.

### Rule-prioritization audit

The Composite Decision Score (CDS) is an exploratory prioritization device for human review. Operational controllability (OC) and implementation feasibility (IF) are fixed at 0.50 in the retrospective implementation, so together they add a constant 15 points and do not affect relative rule ordering.

The ranking-equivalent empirical score is:

```text
CDS4_empirical = 100 × [(2/7)AR + (2/7)DVS + (2/7)CI + (1/7)TS]
```

The six-component conceptual representation is:

```text
CDS6_conceptual = 15 + 0.70 × CDS4_empirical
```

The `CDS_baseline` field in the public rule table is numerically equivalent to `CDS6_conceptual`. Alternative empirical weighting schemes produce full-ranking Spearman correlations of approximately **0.847–0.950** and Top-20 Jaccard overlaps of approximately **0.538–0.818** relative to the empirical baseline.

### Computational stress test

The sparse pair-enumeration implementation was stress-tested using synthetic workload replication. At the 10× disjoint-catalog setting, the recorded reference run contains:

- effective baskets: **311,570**;
- distinct products: **7,100**;
- observed unordered pairs: **257,310**;
- pair-enumeration runtime: approximately **4.23 seconds** in the recorded reference environment;
- peak Python-traced memory: approximately **35.7 MB**.

Runtime and memory measurements are environment-dependent. The manuscript-reported endpoints are stored separately in `results/robustness_validation/10_scalability_manuscript_reference.csv`; full benchmark CSVs are execution-specific reruns and can differ modestly. These experiments test the implemented in-memory sparse enumeration procedure; they are **not** evidence of distributed, streaming, web-scale, or population-level scalability.

## Reproducing the analyses

Python 3.12 and the reference package versions are recorded in `environment.yml`. A compatible pip environment is specified in `requirements.txt`.

From the repository root, the complete public-data reproduction can be started with:

```bash
python src/run_all_public.py
```

Or run the three stages separately:

```bash
python src/analysis/01_reproduce_public_core.py
python src/analysis/03_reproduce_temporal_inference.py
python src/analysis/02_run_robustness_validation.py
```

The default inputs are:

```text
data/public/baskets_public_safe.csv
data/public/items_public_safe.csv
data/public/product_dictionary_public.csv
results/public/association_rules_validated_cds_public.csv
```

Reference outputs are stored under `results/core_reproduction/` and `results/robustness_validation/`.

The scripts do not modify the source datasets. Hardware-sensitive runtime results can differ across systems even when structural counts and model results reproduce.

See `docs/REPRODUCIBILITY.md` for detailed instructions.

## Manuscript figures

`figures/manuscript/` contains the 13 PNG figure assets embedded in the submission-ready *Mathematics* manuscript. `figures/robustness_validation/` contains additional reference graphics associated with the robustness analyses. Figure assets are provided for inspection and publication support; numerical reproducibility is based on the public data and analytical result tables.

## Reproducibility boundaries

The study is observational and single-organization. Association rules describe recurrent co-occurrence and are not causal relationships. Generalized linear models estimate adjusted associations, not treatment effects. The synthetic scaling experiment is computational only and does not establish distributed-system or population-level scalability.

The manuscript treats Benjamini-Hochberg adjustment as a pragmatic multiplicity-screening layer because pair tests are dependent. Dependence-robust multiplicity procedures, rolling temporal validation, zero-truncated or multilevel count models, constant-price monetary analysis, and cross-domain replication are future extensions rather than analyses already performed in this release.

## Data confidentiality and licensing

Code and data-use conditions are intentionally separated.

The source code is distributed under the MIT licence in `LICENSE-CODE`. Publication-safe derived datasets and analytical result files are supplied for scientific transparency, peer review, and reproducibility assessment under the conditions in `DATA_LICENSE_NOTICE.md`. Their presence in this repository does not constitute an unrestricted open-data licence.

No public licence is granted for raw DBF data, private mappings, original POS labels, internal operational identifiers, or other non-public operational records.

## Versioning and citation

`v1.0.0` is the **initial canonical reproducibility release** associated with the submission to *Mathematics* and the Special Issue **Machine Learning, Statistics and Big Data, 2nd Edition**.

Citation metadata are provided in `CITATION.cff`. If an archival DOI is later assigned to this release, it should be added to both `README.md` and `CITATION.cff` and used when citing the software release.
