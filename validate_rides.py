"""Check a day of ride records before they reach the warehouse.

Run:  python validate_rides.py data/rides_2026-03-02.csv
"""
import sys

import pandas as pd

REQUIRED = ["ride_id", "started_at", "ended_at", "start_lat", "start_lng", "member_casual"]
MEMBER_TYPES = {"member", "casual"}


class FileRejected(Exception):
    """The whole file is unusable. Nothing from it may be published."""


def check_columns(df):
    # TODO Task 2: raise FileRejected naming every REQUIRED column that is missing.
    pass


def problem_with(row):
    # TODO Task 2: return a short reason (naming the field) for a bad row, or None if it is fine.
    return None


def validate(path):
    try:
        df = pd.read_csv(path, dtype=str, keep_default_na=False)
    except pd.errors.EmptyDataError as err:
        raise FileRejected("empty CSV (no header)") from err
    except pd.errors.ParserError as err:
        raise FileRejected(f"malformed CSV: {err}") from err
    check_columns(df)
    if df.empty:
        raise FileRejected("CSV has a header but no data rows")

    df["source_file"] = path
    df["source_line"] = df.index + 2          # line 1 is the header
    df["reason"] = df.apply(problem_with, axis=1)

    accepted = df[df["reason"].isna()].drop(columns="reason")
    quarantined = df[df["reason"].notna()]
    return df, accepted, quarantined


if __name__ == "__main__":
    path = sys.argv[1]
    try:
        df, accepted, quarantined = validate(path)
    except FileRejected as err:
        print(f"REJECTED {path}: {err}")
        print("Nothing was published.")
        sys.exit(1)

    if len(df) != len(accepted) + len(quarantined):
        raise RuntimeError("counts do not reconcile")
    accepted.to_csv("output/accepted.csv", index=False)
    quarantined.to_csv("output/quarantine.csv", index=False)
    if len(quarantined):
        print(quarantined[["source_line", "ride_id", "reason"]].to_string(index=False))
        print()
    print(f"Input rows: {len(df)}  Accepted: {len(accepted)}  Quarantined: {len(quarantined)}")
