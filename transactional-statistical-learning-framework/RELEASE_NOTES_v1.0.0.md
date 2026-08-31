# v1.0.0 — Initial Mathematics Reproducibility Release

This is the initial canonical reproducibility release for the manuscript:

**A Reproducible Statistical-Learning Framework for Sparse Longitudinal Transaction Data: Multiplicity-Screened Association Rules, Temporal Validation, and Generalized Linear Models**

prepared for submission to *Mathematics* (MDPI), Section D1: Probability and Statistics, Special Issue **Machine Learning, Statistics and Big Data, 2nd Edition**.

## Included in this release

- publication-safe basket- and item-level datasets;
- public product dictionary with anonymous stable identifiers;
- executable core statistical-learning reproduction script;
- executable temporal-summary and inferential reproduction script;
- executable robustness and temporal-validation suite;
- full-sample association-rule output with CDS components;
- core reproduction tables;
- weekday, service-interval, monthly, entropy, Kruskal–Wallis/effect-size, and chi-square/Cramer's V reproduction tables;
- out-of-period rule validation and threshold-sensitivity outputs;
- NB2 and Gamma robustness outputs;
- CDS reparameterization and weight-sensitivity outputs;
- synthetic scalability benchmarks;
- the 13 manuscript figure assets plus robustness-reference figures;
- Python environment specifications;
- public data dictionary and reproducibility guide;
- privacy/QA report and SHA-256 release checksums.

## Empirical reference profile

- 31,157 reconstructed baskets;
- 139,396 retained item-level rows;
- 710 products;
- 762 active days;
- 139,394 unique basket-product presences;
- 1,174 retained full-sample directional association rules.

The source data are observational commercial transaction records. Raw operational files, original identifiers, private mappings, and other non-public operational materials are excluded from this release.

Code is released under the MIT licence. Derived datasets and analytical result files remain subject to the data-use conditions in `DATA_LICENSE_NOTICE.md`.
