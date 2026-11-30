"""Recheck the handoff and run exploratory tests on the synthetic sample."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from evaluate_sentiment import load_review

ROOT = Path(__file__).resolve().parents[1]
MAIN = ["USA", "UK", "Canada", "Australia", "India"]
PERMUTATIONS = 4999


def polarity_counts(data, keys):
    counts = data.groupby(keys + ["reviewed_sentiment"]).size().unstack(fill_value=0)
    counts = counts.reindex(columns=["negative", "neutral", "positive", "exclude"], fill_value=0)
    counts["included"] = counts[["negative", "neutral", "positive"]].sum(axis=1)
    counts["all_posts"] = counts.included + counts.exclude
    counts["excluded_pct"] = 100 * counts.exclude / counts.all_posts
    for label in ("negative", "neutral", "positive"):
        counts[label + "_pct"] = 100 * counts[label] / counts.included.replace(0, np.nan)
    return counts


def permutation(data, group, outcome, blocks):
    # Hold block membership and the group counts fixed. Shuffle outcomes among
    # exact-text representatives inside blocks with at least two group levels.
    parts = [part for _, part in data.groupby(blocks, observed=True)
             if part[group].nunique() >= 2]
    eligible = pd.concat(parts, ignore_index=True)
    levels = sorted(eligible[group].unique())
    design = np.column_stack([eligible[group].eq(level) for level in levels]).astype(float)
    values = eligible[outcome].to_numpy(dtype=float)
    block_indices = list(eligible.groupby(blocks, observed=True).indices.values())
    for ids in block_indices:
        design[ids] -= design[ids].mean(axis=0)
    norm = np.sqrt((design ** 2).sum(axis=0))
    projections = design.T / norm[:, None]
    observed = float(np.square(projections @ values).sum())
    rng = np.random.default_rng(6074)
    shuffled = values.copy()
    exceedances = 0
    for _ in range(PERMUTATIONS):
        for ids in block_indices:
            shuffled[ids] = rng.permutation(values[ids])
        exceedances += np.square(projections @ shuffled).sum() >= observed - 1e-12
    return {"n": len(eligible), "blocks": len(block_indices), "statistic": observed,
            "p_raw": (exceedances + 1) / (PERMUTATIONS + 1),
            "group_means": eligible.groupby(group)[outcome].mean().round(4).to_dict(),
            "group_sizes": eligible.groupby(group).size().to_dict()}


def run(out):
    data, _ = load_review(ROOT / "data/processed/sentiment_cleaned.csv",
                          ROOT / "data/reviewed/adjudicated.csv")
    data["geography"] = data.country.replace({"Scotland": "UK"})
    data["period"] = np.where(data.year.eq(2023), "2023", "before 2023")
    data["month"] = pd.to_datetime(data.timestamp).dt.month
    data["usa_group"] = np.where(data.geography.eq("USA"), "USA", "Other main groups")
    data["positive_label"] = data.reviewed_sentiment.eq("positive").astype(int)
    assert data.year.max() == 2023
    assert data.country.eq("Scotland").sum() == 1
    assert data.total_interactions.eq(data.likes + data.retweets).all()
    country = ROOT / "reports/final/country"
    saved = pd.read_csv(country / "country_summary.csv").set_index("country_analysis")
    pd.testing.assert_series_equal(data.groupby("geography").size().sort_index(),
                                   saved.posts.sort_index(), check_names=False)
    windows = {
        "all": data,
        "before_2023": data[data.year.lt(2023)],
        "2023_observed": data[data.year.eq(2023)],
        "2020_2022": data[data.year.between(2020, 2022)],
        "2023_Jan_Apr": data[data.year.eq(2023) & data.month.le(4)],
    }
    audit = pd.concat({key: frame.groupby("geography").total_interactions.agg(
        ["size", "mean", "median"]) for key, frame in windows.items()},
        names=["window"]).sort_index()
    published = pd.read_csv(country / "label_independent/tables/country_window_summary.csv")
    published = published.set_index(["window", "country_analysis"]).sort_index()
    np.testing.assert_allclose(audit.to_numpy(), published[
        ["posts", "mean_interactions", "median_interactions"]].to_numpy(), atol=1e-8)
    out.mkdir(parents=True, exist_ok=True)
    audit.to_csv(out / "country_window_audit.csv")
    polarity_counts(data, ["geography"]).to_csv(out / "country_polarity.csv")
    polarity_counts(data, ["geography", "platform"]).to_csv(out / "country_platform_polarity.csv")
    polarity_counts(data, ["geography", "period"]).to_csv(out / "country_period_polarity.csv")
    main = data[data.geography.isin(MAIN)]
    included = main[main.reviewed_sentiment.ne("exclude")]
    reference = included.platform.value_counts(normalize=True).sort_index()
    reference.to_csv(out / "platform_weights.csv", header=["weight"])
    by_platform = included.groupby(["geography", "platform"]).positive_label.agg(["size", "mean"])
    assert by_platform["size"].min() > 0
    shares = by_platform["mean"].unstack()
    pd.DataFrame({"observed_positive_pct": 100 * included.groupby("geography").positive_label.mean(),
                  "standardized_positive_pct": 100 * shares.dot(reference),
                  "minimum_classifiable_platform_cell": by_platform["size"].groupby("geography").min()
                  }).reindex(MAIN).to_csv(out / "positive_platform_sensitivity.csv")
    # Reproduce the interaction adjustment with the pooled full-sample weights.
    weights = data.platform.value_counts(normalize=True).sort_index()
    interactions = main.groupby(["geography", "platform"]).total_interactions.mean().unstack()
    pd.DataFrame({"observed_mean": main.groupby("geography").total_interactions.mean(),
                  "standardized_mean": interactions.dot(weights)}).reindex(MAIN).to_csv(
                      out / "interaction_platform_sensitivity.csv")
    unique = data.sort_values("source_record").drop_duplicates("text_group_id")
    unique = unique[unique.geography.isin(MAIN)]
    labelled = unique[unique.reviewed_sentiment.ne("exclude")]
    tests = {
        "positive_share_2023_vs_earlier": permutation(
            labelled, "period", "positive_label", ["geography", "platform"]),
        "positive_share_by_platform": permutation(
            labelled, "platform", "positive_label", ["geography", "period"]),
        "interactions_usa_vs_other_four": permutation(
            unique, "usa_group", "total_interactions", ["platform", "period"]),
    }
    results = pd.DataFrame.from_dict(tests, orient="index").sort_values("p_raw")
    results["p_holm"] = (results.p_raw * np.arange(len(results), 0, -1)).cummax().clip(upper=1)
    results.to_csv(out / "exploratory_tests.csv", index_label="question")
    print(results.to_string())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "generated/final/liwen/tables")
    run(parser.parse_args().out)
