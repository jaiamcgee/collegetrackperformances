"""Reproduce the track README's OLS results from its source notebook snapshot."""

import argparse
import base64
import json
import re
import zlib
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
from scipy import stats

matplotlib.use("Agg")
from matplotlib import pyplot as plt


def load_event_data(notebook_path):
    notebook = json.loads(notebook_path.read_text())
    for cell in notebook["cells"]:
        source = "".join(cell["source"])
        match = re.search(r"^PAYLOAD = json\.loads\(zlib\.decompress\(base64\.b64decode\('([A-Za-z0-9+/=]+)'\)\)\)$", source, re.MULTILINE)
        if match:
            payload = json.loads(zlib.decompress(base64.b64decode(match[1])))
            return {event: pd.DataFrame(rows) for event, rows in payload["data"].items()}
    raise ValueError("Could not find the prepared data snapshot in the notebook.")


def design(frame):
    years = frame.outdoor_eligibility_year
    return np.column_stack([np.ones(len(frame)), years.eq(2), years.eq(3), years.eq(4)])


def fit(frame, log_scale):
    x = design(frame)
    observed = frame.best_performance.to_numpy()
    y = np.log(observed) if log_scale else observed
    coefficients = np.linalg.lstsq(x, y, rcond=None)[0]
    fitted = x @ coefficients
    residuals = y - fitted
    n, k = x.shape
    inverse_information = np.linalg.inv(x.T @ x)

    # Sum the score contributions within each athlete for clustered intervals.
    scores = pd.DataFrame(x * residuals[:, None]).groupby(frame.athlete_id.to_numpy()).sum().to_numpy()
    groups = len(scores)
    adjustment = (groups / (groups - 1)) * ((n - 1) / (n - k))
    covariance = adjustment * inverse_information @ (scores.T @ scores) @ inverse_information
    margin = np.sqrt(np.diag(covariance)) * stats.t.ppf(.975, groups - 1)

    leverage = np.einsum("ij,jk,ik->i", x, inverse_information, x)
    squared_error = residuals @ residuals
    standardized = residuals / np.sqrt(squared_error / (n - k) * (1 - leverage))
    total_variation = np.square(y - y.mean()).sum()
    estimates = np.vstack([coefficients[1:], (coefficients - margin)[1:], (coefficients + margin)[1:]])
    if log_scale:
        estimates = 100 * np.expm1(estimates)
    return {
        "beta": coefficients,
        "year_1": float(np.exp(coefficients[0]) if log_scale else coefficients[0]),
        "effects": estimates[0].tolist(),
        "lower_95": estimates[1].tolist(),
        "upper_95": estimates[2].tolist(),
        "r_squared": float(1 - squared_error / total_variation),
        "smearing_factor": float(np.exp(residuals).mean()) if log_scale else 1.0,
        "qq_correlation": float(stats.probplot(standardized)[1][2]),
        "maximum_standardized_residual": float(np.abs(standardized).max()),
        "fitted": fitted,
        "residuals": residuals,
        "standardized": standardized,
    }


def later_season_accuracy(frame):
    errors = []
    for season in sorted(frame.season.unique())[1:]:
        train = frame[frame.season < season]
        if train.outdoor_eligibility_year.nunique() < 4:
            continue
        test = frame[(frame.season == season) & frame.athlete_id.isin(train.athlete_id)]
        previous = train.sort_values("season").groupby("athlete_id").best_performance.last()
        original = fit(train, False)
        logged = fit(train, True)
        test_design = design(test)
        predictions = np.column_stack([
            test_design @ original["beta"],
            np.exp(test_design @ logged["beta"]) * logged["smearing_factor"],
            test.athlete_id.map(previous),
        ])
        errors.append(predictions - test.best_performance.to_numpy()[:, None])
    all_errors = np.concatenate(errors)
    return {"test_records": len(all_errors), "mae_original_log_baseline": np.abs(all_errors).mean(axis=0).tolist()}


def plot_diagnostics(event, models, figure_dir):
    fig, axes = plt.subplots(2, 3, figsize=(12, 6.6), layout="constrained")
    for row, model, label, color in zip(axes, models, ("Original scale", "Log scale"), ("#215d82", "#883b65")):
        fitted = model["fitted"]
        standardized = model["standardized"]
        residual_ax, qq_ax, spread_ax = row

        residual_ax.scatter(fitted, model["residuals"], s=11, alpha=.26, color=color, edgecolors="none")
        residual_ax.axhline(0, color="#555555", lw=.8)
        residual_ax.set(xlabel="Fitted value", ylabel="Residual", title=f"{label} · residuals vs. fitted")

        (quantiles, ordered), (slope, intercept, _) = stats.probplot(standardized)
        qq_ax.scatter(quantiles, ordered, s=10, alpha=.38, color=color, edgecolors="none")
        qq_ax.plot(quantiles, quantiles * slope + intercept, color="#555555", lw=.8)
        qq_ax.set(xlabel="Theoretical normal quantile", ylabel="Standardized residual", title=f"{label} · normal Q–Q")

        spread_ax.scatter(fitted, np.sqrt(np.abs(standardized)), s=11, alpha=.26, color=color, edgecolors="none")
        spread_ax.set(xlabel="Fitted value", ylabel="√|standardized residual|", title=f"{label} · spread vs. fitted")

    fig.suptitle(f"{event} · Ordinary least squares diagnostics", fontsize=15)
    filename = event.lower().replace(" ", "_") + "_regression_diagnostics.png"
    fig.savefig(figure_dir / filename, dpi=150)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notebook", type=Path)
    args = parser.parse_args()
    events = load_event_data(args.notebook)
    figure_dir = Path(__file__).resolve().parent / "figures"
    figure_dir.mkdir(exist_ok=True)
    summary = {}
    for event, source in events.items():
        frame = source
        if event == "100H":
            outlier = source.athlete_id.eq("athlete_6995052") & source.season.eq(2024) & source.best_performance.eq(32.8)
            if outlier.sum() != 1:
                raise ValueError("Expected one instance of the reviewed 2024 hurdles outlier.")
            frame = source.loc[~outlier]

        main_models = [fit(frame, log_scale) for log_scale in (False, True)]
        flagged = np.maximum(*(np.abs(m["standardized"]) for m in main_models)) > 3
        refits = [fit(frame.loc[~flagged], log_scale) for log_scale in (False, True)]
        plot_diagnostics(event, main_models, figure_dir)

        summary[event] = {
            "prepared_records": len(source),
            "fitted_records": len(frame),
            "additional_records_flagged": int(flagged.sum()),
            "validation": later_season_accuracy(frame),
        }
        comparisons = {"main": main_models, "sensitivity": refits}
        if event == "100H":
            comparisons["including_2024_outlier"] = [fit(source, log_scale) for log_scale in (False, True)]
        for label, models in comparisons.items():
            summary[event][label] = [
                {key: value for key, value in model.items() if key not in {"beta", "fitted", "residuals", "standardized"}}
                for model in models
            ]
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
