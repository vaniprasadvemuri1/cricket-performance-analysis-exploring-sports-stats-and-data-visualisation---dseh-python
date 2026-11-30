"""Statistical helpers for IPL batting analysis."""

from __future__ import annotations

import pandas as pd
from scipy import stats

BATTING_CORRELATION_METRICS = [
    "Runs",
    "Batting_Average",
    "Strike_Rate",
    "Fours",
    "Sixes",
    "Dot_Ball_Percentage",
]


def runs_strike_rate_correlation(df: pd.DataFrame) -> pd.DataFrame:
    """Pearson and Spearman correlation between runs and strike rate.

    Parameters:
        df: Cleaned player-season batting statistics.

    Returns:
        DataFrame with columns Method, Correlation, P_Value.
    """
    correlation_data = df[["Runs", "Strike_Rate"]].dropna()
    pearson = stats.pearsonr(correlation_data["Runs"], correlation_data["Strike_Rate"])
    spearman = stats.spearmanr(
        correlation_data["Runs"], correlation_data["Strike_Rate"]
    )
    return pd.DataFrame(
        {
            "Method": ["Pearson", "Spearman"],
            "Correlation": [pearson.statistic, spearman.statistic],
            "P_Value": [pearson.pvalue, spearman.pvalue],
        }
    )


def runs_strike_rate_correlation_detail(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, object, object, pd.DataFrame]:
    """Correlation summary plus scipy result objects and the sample used.

    Returns:
        Tuple of (summary table, pearson result, spearman result, sample DataFrame).
    """
    correlation_data = df[["Runs", "Strike_Rate"]].dropna()
    pearson = stats.pearsonr(correlation_data["Runs"], correlation_data["Strike_Rate"])
    spearman = stats.spearmanr(
        correlation_data["Runs"], correlation_data["Strike_Rate"]
    )
    summary = pd.DataFrame(
        {
            "Method": ["Pearson", "Spearman"],
            "Correlation": [pearson.statistic, spearman.statistic],
            "P_Value": [pearson.pvalue, spearman.pvalue],
        }
    )
    return summary, pearson, spearman, correlation_data


def batting_correlation_matrix(
    df: pd.DataFrame,
    metrics: list[str] | None = None,
) -> pd.DataFrame:
    """Pearson correlation matrix for selected batting metrics.

    Parameters:
        df: Cleaned player-season statistics.
        metrics: Column names to include (default: ``BATTING_CORRELATION_METRICS``).

    Returns:
        Correlation matrix as a DataFrame.
    """
    cols = metrics if metrics is not None else BATTING_CORRELATION_METRICS
    return df[cols].corr()