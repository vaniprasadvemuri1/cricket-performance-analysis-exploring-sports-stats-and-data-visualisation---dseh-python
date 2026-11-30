"""Load and save IPL batting CSV datasets."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def _project_root() -> Path:
    cwd = Path.cwd()
    if cwd.name == "notebooks":
        return cwd.parent
    return cwd


def _processed_dir() -> Path:
    return _project_root() / "data" / "processed"

STATISTICS_RAW = "IPL_Batting_Statistics.csv"
INNINGS_RAW = "IPL_Batting_Innings.csv"
STATISTICS_CLEANED = "IPL_Batting_Statistics_Cleaned.csv"
INNINGS_CLEANED = "IPL_Batting_Innings_Cleaned.csv"


def _read_pair(summary: Path, innings: Path, *, hint: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    missing = [p.name for p in (summary, innings) if not p.is_file()]
    if missing:
        raise FileNotFoundError(
            f"Missing file(s) in {summary.parent}: {', '.join(missing)}. {hint}"
        )
    return pd.read_csv(summary), pd.read_csv(innings)


def load_raw_batting_data(
    processed: Path | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load player-season and innings CSVs produced by notebook 01.

    Parameters:
        processed: Override path to ``data/processed`` (default: project processed dir).

    Returns:
        Tuple of (statistics DataFrame, innings DataFrame).

    Raises:
        FileNotFoundError: When raw CSVs are not present.
    """
    base = processed or _processed_dir()
    return _read_pair(
        base / STATISTICS_RAW,
        base / INNINGS_RAW,
        hint="Run notebook 01 (data collection) first.",
    )


def load_cleaned_batting_data(
    processed: Path | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load cleaned batting CSVs produced by notebook 02.

    Parameters:
        processed: Override path to ``data/processed``.

    Returns:
        Tuple of (statistics DataFrame, innings DataFrame).

    Raises:
        FileNotFoundError: When cleaned CSVs are not present.
    """
    base = processed or _processed_dir()
    return _read_pair(
        base / STATISTICS_CLEANED,
        base / INNINGS_CLEANED,
        hint="Run notebooks 01–02 first.",
    )


def save_cleaned_batting_data(
    df: pd.DataFrame,
    innings_df: pd.DataFrame,
    processed: Path | None = None,
) -> tuple[Path, Path]:
    """Write cleaned statistics and innings tables to CSV.

    Parameters:
        df: Player-season batting statistics.
        innings_df: Innings-level batting statistics.
        processed: Override path to ``data/processed``.

    Returns:
        Paths to the statistics and innings CSV files.
    """
    base = processed or _processed_dir()
    base.mkdir(parents=True, exist_ok=True)
    summary_path = base / STATISTICS_CLEANED
    innings_path = base / INNINGS_CLEANED
    df.to_csv(summary_path, index=False)
    innings_df.to_csv(innings_path, index=False)
    return summary_path, innings_path