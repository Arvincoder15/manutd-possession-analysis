import os
import glob
import pandas as pd

# Adjust these if your structure is different
RAW_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")
OUT_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "processed",
    "manutd_possession_2019_2026.csv",
)


def load_all_seasons() -> pd.DataFrame:
    """
    Load all manually-created FBref CSVs and stack them into one DataFrame.
    Assumes each CSV looks like:

      row 0: "For Manchester United", etc. (junk)
      row 1: real header row (Date, Time, Round, Venue, Result, GF, GA, ...)
      row 2+: actual match rows
    """
    pattern = os.path.join(RAW_DIR, "manutd_possession_*.csv")
    files = sorted(glob.glob(pattern))

    if not files:
        raise RuntimeError(
            f"No CSV files found in {RAW_DIR}. "
            "Expected files like manutd_possession_2019-2020.csv"
        )

    frames = []
    for path in files:
        print(f"Loading {os.path.basename(path)}...")
        raw = pd.read_csv(path, header=None)

        # Row 1 = header row
        header = raw.iloc[1].tolist()

        # Rows 2+ are data
        df = raw.iloc[2:].copy()
        df.columns = header

        # Drop any empty rows if they exist
        df = df[df["Date"].notna()].copy()

        # Add season from filename
        season = (
            os.path.basename(path)
            .replace("manutd_possession_", "")
            .replace(".csv", "")
        )
        df["season"] = season

        frames.append(df)

    mu = pd.concat(frames, ignore_index=True)
    print(f"Total rows loaded: {len(mu)}")
    return mu


def clean_and_derive(mu: pd.DataFrame) -> pd.DataFrame:
    """Standardize some columns and add Points, possession bands, xGDiff, ManagerEra."""

    # Rename opponent formation to a nicer key
    if "Opp Formation" in mu.columns:
        mu = mu.rename(columns={"Opp Formation": "OppFormation"})

    # Convert numeric columns
    for col in ["GF", "GA", "Poss", "xG", "xGA"]:
        if col in mu.columns:
            mu[col] = pd.to_numeric(mu[col], errors="coerce")

    # Points from GF/GA
    def result_to_points(row):
        if pd.isna(row["GF"]) or pd.isna(row["GA"]):
            return None
        if row["GF"] > row["GA"]:
            return 3
        elif row["GF"] == row["GA"]:
            return 1
        else:
            return 0

    mu["Points"] = mu.apply(result_to_points, axis=1)

    # 2-band possession: under vs over 50
    mu["PossBand"] = mu["Poss"].apply(
        lambda x: "<50" if (pd.notna(x) and x < 50) else ">=50"
    )

    # 3-band possession: <45, 45–55, >55 (nice for more detailed plots later)
    def poss_3band(x):
        if pd.isna(x):
            return None
        if x < 45:
            return "<45"
        elif x <= 55:
            return "45–55"
        else:
            return ">55"

    mu["Poss3Band"] = mu["Poss"].apply(poss_3band)

    # xG difference (how much they "should" have out/underperformed)
    if "xG" in mu.columns and "xGA" in mu.columns:
        mu["xGDiff"] = mu["xG"] - mu["xGA"]

    # Map seasons → manager eras (for your 2019–2026 window)
    manager_by_season = {
        "2019-2020": "Solskjaer",
        "2020-2021": "Solskjaer",
        "2021-2022": "Solskjaer/Rangnick",
        "2022-2023": "Ten Hag",
        "2023-2024": "Ten Hag",
        "2024-2025": "Ten Hag/Amorim",
        "2025-2026": "Amorim",
    }
    mu["ManagerEra"] = mu["season"].map(manager_by_season)

    return mu


def summarize(mu: pd.DataFrame):
    """Print key summary tables you'll use in the article."""
    cols = ["Points", "GF", "GA"]
    if {"xG", "xGA", "xGDiff"}.issubset(mu.columns):
        cols += ["xG", "xGA", "xGDiff"]

    print("\n=== Overall: low vs high possession ===")
    overall = mu.groupby("PossBand")[cols].mean().round(2)
    print(overall)

    print("\n=== By manager era + PossBand ===")
    era_band = (
        mu.groupby(["ManagerEra", "PossBand"])[cols]
        .mean()
        .round(2)
    )
    print(era_band)

    if "Venue" in mu.columns:
        print("\n=== Home vs Away by PossBand (Points only) ===")
        hv = (
            mu.groupby(["Venue", "PossBand"])[["Points"]]
            .mean()
            .round(2)
        )
        print(hv)


def main():
    # make sure processed dir exists
    os.makedirs(
        os.path.join(os.path.dirname(__file__), "..", "data", "processed"),
        exist_ok=True,
    )

    mu = load_all_seasons()
    mu = clean_and_derive(mu)

    mu.to_csv(OUT_PATH, index=False)
    print(f"\nSaved combined dataset to: {OUT_PATH}")

    summarize(mu)


if __name__ == "__main__":
    main()
