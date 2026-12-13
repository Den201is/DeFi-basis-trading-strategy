"""Cache the Aave V3 USDC supply APY used by the notebook."""

import json
import os
from pathlib import Path
from urllib.request import urlopen

import pandas as pd

DATA = Path(__file__).resolve().parent / "data"


def aave_snapshot():
    """Return a supplied snapshot or cache one from DefiLlama's yield API."""
    override = os.environ.get("AAVE_DATA_PATH")
    if override:
        path = Path(override).expanduser().resolve(strict=True)
        if not path.is_file():
            raise FileNotFoundError(f"AAVE_DATA_PATH must point to a CSV file: {path}")
        return path

    path = DATA / "aave.csv"
    if path.is_file():
        return path

    manifest = json.loads((DATA / "sources.json").read_bytes())
    with urlopen(manifest["aave_url"], timeout=45) as response:
        records = json.load(response)["data"]
    aave = pd.DataFrame(records)[["timestamp", "apyBase"]]
    aave["timestamp"] = pd.to_datetime(aave["timestamp"], utc=True, format="mixed")
    start = pd.Timestamp("2025-09-22", tz="UTC")
    end = pd.Timestamp("2026-07-02", tz="UTC")
    aave = aave.loc[aave["timestamp"].between(start, end)].sort_values("timestamp")
    if aave.empty:
        raise ValueError("DefiLlama returned no Aave V3 USDC rate history for the experiment")
    temp = path.with_suffix(".csv.part")
    aave.to_csv(temp, index=False, lineterminator="\r\n")
    temp.replace(path)
    return path


if __name__ == "__main__":
    print(aave_snapshot())
