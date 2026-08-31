# v1.0.0 Release Verification

This file records package-level checks performed for the initial public reproducibility release associated with the *Mathematics* submission.

## Repository metadata

- release identifier: `v1.0.0`;
- repository URL: `https://github.com/petreaioana/transactional-statistical-learning-framework`;
- manuscript title in `README.md` and `CITATION.cff`: synchronized;
- target journal: *Mathematics*;
- Special Issue: **Machine Learning, Statistics and Big Data, 2nd Edition**;
- legacy journal/repository identifiers were removed from current release documentation and public paths.

## Source-code checks

The following files compile successfully as Python source:

- `src/run_all_public.py`;
- `src/analysis/01_reproduce_public_core.py`;
- `src/analysis/02_run_robustness_validation.py`;
- `src/analysis/03_reproduce_temporal_inference.py`.

`CITATION.cff` parses successfully as YAML and reports version `1.0.0` and the current repository URL.

## Publication-safe data integrity

The SHA-256 hashes of the three public input datasets match the hashes recorded in `results/qa/publication_privacy_report.json`:

- `data/public/items_public_safe.csv` — match;
- `data/public/baskets_public_safe.csv` — match;
- `data/public/product_dictionary_public.csv` — match.

The privacy report status is `PASS`.

## Core reproduction check

The public core script was re-executed against the packaged publication-safe inputs in a separate output directory. The regenerated reference quantities matched the checked-in core outputs, including:

- 31,157 baskets;
- 139,396 item rows;
- 139,394 binary basket-product presences;
- 710 products;
- normalized quantity entropy approximately 0.708339;
- normalized value entropy approximately 0.797710;
- 1,174 retained directional rules.

The regenerated 1,174-rule core table matched the checked-in rule keys and numerical fields to numerical precision.

## Temporal and inferential reproduction check

The temporal/inferential reproduction script was executed against the packaged public inputs. It reproduced the manuscript's omnibus results and effect sizes, including:

- basket value epsilon-squared: approximately 0.017 (weekday), 0.057 (service interval), and 0.035 (month);
- distinct-products epsilon-squared: approximately 0.018 (weekday), 0.039 (service interval), and 0.049 (month);
- multi-product-basket weekday test: chi-square approximately 263.76, Cramer's V approximately 0.092;
- multi-product-basket service-interval test: chi-square approximately 908.39, Cramer's V approximately 0.171.

The script also generated reproducible weekday, service-interval, monthly, and monthly-entropy summaries in `results/inference_reproduction/`.

## Robustness and temporal-validation checks

The data-audit, out-of-period validation, threshold-sensitivity, and CDS-audit functions were re-executed against the packaged public inputs. Key results reproduced:

- discovery baskets: 24,467;
- validation baskets: 6,690;
- discovery directional rules: 1,269;
- full-threshold validation retention: 625 rules (49.3%);
- validation lift > 1: 1,188 rules (93.6%);
- Spearman support: 0.846;
- Spearman confidence: 0.849;
- Spearman lift: 0.803;
- full-sample baseline: 1,174 rules;
- minimum lift 1.20: 1,152 rules;
- minimum pair count 200: 565 rules;
- exact rank equivalence between `CDS4_empirical` and `CDS6_conceptual`.

The checked-in NB2 and Gamma model tables are the canonical reference outputs produced under the package versions recorded in `environment.yml`. Package verification confirmed their internal consistency with the manuscript-reported AIC, dispersion, incidence-rate-ratio, and Gamma sensitivity values.

## Runtime benchmark note

Wall-clock runtime and traced memory are hardware- and environment-dependent. The manuscript-reported endpoints are therefore stored separately in `results/robustness_validation/10_scalability_manuscript_reference.csv`. The full benchmark CSVs document execution-specific runs and are not expected to reproduce identical timing values on different hardware.

## Public-release boundary

No raw DBF files, private mappings, original operational identifiers, private-review CSV files, cache files, or Python bytecode are included in the release. Data-use restrictions are stated separately in `DATA_LICENSE_NOTICE.md`.
