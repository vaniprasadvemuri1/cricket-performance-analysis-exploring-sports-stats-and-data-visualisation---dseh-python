"""Clean and validate IPL batting datasets (notebook 02 logic)."""

from __future__ import annotations

import numpy as np
import pandas as pd


def clean_batting_datasets(
    df: pd.DataFrame,
    innings_df: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Apply deduplication, typing, and derived batting metrics.

    Parameters:
        df: Raw player-season statistics from notebook 01.
        innings_df: Raw innings-level statistics from notebook 01.

    Returns:
        Cleaned copies of both DataFrames.
    """
    df = df.drop_duplicates(subset=["Season", "Player"]).copy()
    innings_df = innings_df.drop_duplicates(
        subset=["Match_ID", "Innings_Number", "Player"]
    ).copy()

    df["Player"] = df["Player"].str.strip()
    innings_df["Player"] = innings_df["Player"].str.strip()

    df["Season"] = pd.to_numeric(df["Season"], errors="coerce")
    innings_df["Season"] = pd.to_numeric(innings_df["Season"], errors="coerce")

    df = df.dropna(subset=["Player", "Season"])
    innings_df = innings_df.dropna(subset=["Player", "Season"])

    df["Season"] = df["Season"].astype(int)
    innings_df["Season"] = innings_df["Season"].astype(int)

    innings_df["Match_Date"] = pd.to_datetime(innings_df["Match_Date"], errors="coerce")

    innings_df["Is_Super_Over"] = (
        innings_df["Is_Super_Over"]
        .astype(str)
        .str.lower()
        .isin(["true", "1", "yes"])
    )

    df = df.reset_index(drop=True)
    innings_df = innings_df.reset_index(drop=True)

    df["Batting_Average"] = np.where(
        df["Dismissals"] > 0, df["Runs"] / df["Dismissals"], np.nan
    )
    df["Strike_Rate"] = np.where(
        df["Balls_Faced"] > 0, df["Runs"] / df["Balls_Faced"] * 100, np.nan
    )
    df["Boundary_Percentage"] = np.where(
        df["Balls_Faced"] > 0,
        (df["Fours"] + df["Sixes"]) / df["Balls_Faced"] * 100,
        np.nan,
    )
    df["Dot_Ball_Percentage"] = np.where(
        df["Balls_Faced"] > 0,
        df["Dot_Balls"] / df["Balls_Faced"] * 100,
        np.nan,
    )
    df["Runs_Per_Match"] = np.where(
        df["Matches_Played"] > 0, df["Runs"] / df["Matches_Played"], np.nan
    )
    df["Runs_Per_Innings"] = np.where(
        df["Innings"] > 0, df["Runs"] / df["Innings"], np.nan
    )

    innings_df["Strike_Rate"] = np.where(
        innings_df["Balls_Faced"] > 0,
        innings_df["Runs"] / innings_df["Balls_Faced"] * 100,
        np.nan,
    )

    return df, innings_df