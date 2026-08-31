#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reproduce temporal summaries and omnibus inferential tests from publication-safe data.

Inputs (default):
  data/public/baskets_public_safe.csv
  data/public/items_public_safe.csv

Outputs (default): results/inference_reproduction/
  00_kruskal_wallis_effect_sizes.csv
  01_multi_product_chi_square.csv
  02_weekday_summary.csv
  03_service_interval_summary.csv
  04_monthly_summary.csv
  05_monthly_entropy.csv

The effect-size definitions match the manuscript:
  epsilon-squared = (H - k + 1) / (N - k)
  Cramer's V = sqrt(chi2 / (N * min(r-1, c-1)))
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency, kruskal

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
SERVICE_INTERVALS = [
    "Early service (00-11)",
    "Lunch (12-15)",
    "Afternoon (16-18)",
    "Dinner (19-21)",
    "Late evening (22-23)",
]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Reproduce temporal summaries and omnibus inference from public data.")
    p.add_argument("--baskets", type=Path, default=Path("data/public/baskets_public_safe.csv"))
    p.add_argument("--items", type=Path, default=Path("data/public/items_public_safe.csv"))
    p.add_argument("--out", type=Path, default=Path("results/inference_reproduction"))
    return p.parse_args()


def normalized_entropy(values: pd.Series) -> tuple[float, float, int]:
    values = pd.to_numeric(values, errors="coerce").fillna(0.0)
    values = values[values > 0]
    k = int(len(values))
    if k == 0:
        return math.nan, math.nan, 0
    probs = values / values.sum()
    h = float(-(probs * np.log(probs)).sum())
    h_norm = float(h / np.log(k)) if k > 1 else 0.0
    return h, h_norm, k


def group_summary(df: pd.DataFrame, group: str) -> pd.DataFrame:
    out = (
        df.groupby(group, observed=True)
        .agg(
            baskets=("transaction_id_public", "nunique"),
            total_value_ron=("basket_value_ron", "sum"),
            average_basket_value_ron=("basket_value_ron", "mean"),
            median_basket_value_ron=("basket_value_ron", "median"),
            average_distinct_products=("distinct_products", "mean"),
            median_distinct_products=("distinct_products", "median"),
            multi_product_share=("multi_product_basket", "mean"),
        )
        .reset_index()
    )
    return out


def main() -> None:
    args = parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    baskets = pd.read_csv(args.baskets, dtype={"transaction_id_public": str, "day_id_public": str, "month": str})
    items = pd.read_csv(
        args.items,
        dtype={"transaction_id_public": str, "day_id_public": str, "month": str, "product_id_public": str},
    )

    baskets["weekday"] = pd.Categorical(baskets["weekday"], categories=WEEKDAYS, ordered=True)
    baskets["service_interval"] = pd.Categorical(
        baskets["service_interval"], categories=SERVICE_INTERVALS, ordered=True
    )

    kw_rows = []
    for outcome in ["basket_value_ron", "distinct_products"]:
        for grouping in ["weekday", "service_interval", "month"]:
            grouped = [g[outcome].dropna().to_numpy() for _, g in baskets.groupby(grouping, observed=True, sort=False)]
            h, p_value = kruskal(*grouped)
            k = len(grouped)
            n = sum(len(x) for x in grouped)
            epsilon_squared = (h - k + 1) / (n - k)
            kw_rows.append(
                {
                    "outcome": outcome,
                    "grouping": grouping,
                    "n": n,
                    "groups": k,
                    "kruskal_h": h,
                    "df": k - 1,
                    "p_value": p_value,
                    "epsilon_squared": epsilon_squared,
                }
            )
    pd.DataFrame(kw_rows).to_csv(args.out / "00_kruskal_wallis_effect_sizes.csv", index=False)

    chi_rows = []
    for grouping in ["weekday", "service_interval"]:
        table = pd.crosstab(baskets[grouping], baskets["multi_product_basket"])
        chi2, p_value, dof, _ = chi2_contingency(table, correction=False)
        n = int(table.to_numpy().sum())
        denom_dim = min(table.shape[0] - 1, table.shape[1] - 1)
        cramers_v = math.sqrt(chi2 / (n * denom_dim)) if denom_dim > 0 else math.nan
        chi_rows.append(
            {
                "outcome": "multi_product_basket",
                "grouping": grouping,
                "n": n,
                "chi_square": chi2,
                "df": dof,
                "p_value": p_value,
                "cramers_v": cramers_v,
            }
        )
    pd.DataFrame(chi_rows).to_csv(args.out / "01_multi_product_chi_square.csv", index=False)

    group_summary(baskets, "weekday").to_csv(args.out / "02_weekday_summary.csv", index=False)
    group_summary(baskets, "service_interval").to_csv(args.out / "03_service_interval_summary.csv", index=False)
    group_summary(baskets, "month").to_csv(args.out / "04_monthly_summary.csv", index=False)

    entropy_rows = []
    for month, month_items in items.groupby("month", sort=True):
        by_product = month_items.groupby("product_id_public").agg(
            quantity=("quantity", "sum"), value=("line_value_ron", "sum")
        )
        hq, hnq, kq = normalized_entropy(by_product["quantity"])
        hv, hnv, kv = normalized_entropy(by_product["value"])
        month_baskets = baskets[baskets["month"] == month]
        entropy_rows.append(
            {
                "month": month,
                "baskets": int(month_baskets["transaction_id_public"].nunique()),
                "average_distinct_products": float(month_baskets["distinct_products"].mean()),
                "quantity_shannon_entropy": hq,
                "quantity_normalized_entropy": hnq,
                "quantity_positive_products": kq,
                "value_shannon_entropy": hv,
                "value_normalized_entropy": hnv,
                "value_positive_products": kv,
            }
        )
    pd.DataFrame(entropy_rows).to_csv(args.out / "05_monthly_entropy.csv", index=False)

    print(f"Temporal/inferential reproduction complete. Outputs written to: {args.out}")


if __name__ == "__main__":
    main()
