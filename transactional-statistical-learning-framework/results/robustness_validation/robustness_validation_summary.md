# Robustness and Temporal-Validation Summary

## Data audit
- Baskets: 31,157
- Item rows: 139,396
- Distinct products: 710
- Unique basket-product presences: 139,394
- Binary incidence density: 0.630%

## Out-of-period rule validation
- Discovery baskets: 24,467
- Validation baskets: 6,690
- Discovery directional rules: 1,269
- Rules retaining all baseline thresholds: 625 (49.3%)
- Rules with validation lift > 1: 1,188 (93.6%)
- Spearman support: 0.846
- Spearman confidence: 0.849
- Spearman lift: 0.803

## Count-model robustness
- Variance-to-mean ratio: 3.88
- Poisson AIC: 182,640.6
- Fixed-alpha Negative Binomial AIC: 160,519.1
- Estimated-dispersion NB2 AIC: 154,216.3
- Estimated NB2 alpha: 0.4039

## Gamma basket-value sensitivity
- Late-evening multiplicative effect: approximately 2.48× in the full sample
- Excluding top 1%: approximately 2.94×
- Excluding top 1% and values below 1 RON: approximately 2.88×

## CDS audit
- OC and IF each have one unique value and together add a constant 15 points
- Spearman CDS6 conceptual vs CDS4 empirical: 1.000
- Sort order is identical
- Alternative empirical weighting schemes: Spearman approximately 0.847–0.950; Top-20 Jaccard approximately 0.538–0.818

## Computational stress test
- Manuscript-reported fixed-catalog endpoint: 311,570 effective baskets, approximately 3.79 s
- Manuscript-reported disjoint-catalog endpoint: 311,570 effective baskets, 7,100 products, approximately 4.23 s and 35.7 MB peak Python-traced memory
- Runtime and memory values are environment-dependent; see `10_scalability_manuscript_reference.csv` and the execution-specific full benchmark CSVs

## Interpretation boundary
These analyses are robustness and validation checks. They do not convert observational associations into causal effects, and the synthetic benchmark does not establish distributed or streaming scalability.
