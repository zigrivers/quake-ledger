"""Shared helpers: regions, loading the USGS catalog, and a USGS fetch function.

Data source: U.S. Geological Survey (USGS) ComCat earthquake catalog, FDSN event web service
https://earthquake.usgs.gov/fdsnws/event/1/  (U.S. Government work, public domain; credit USGS).
"""
from __future__ import annotations

import json
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SNAPSHOTS = ROOT / "data" / "snapshots"
RESULTS = ROOT / "results"

API = "https://earthquake.usgs.gov/fdsnws/event/1/query"

# Bounding boxes are hand-chosen. They are a limit of this analysis, see README "Limits".
REGIONS = {
    # Wider Utah region. Also includes parts of Wyoming, Idaho, Nevada, Colorado and Arizona.
    "utah_region": dict(minlatitude=36.9, maxlatitude=42.1, minlongitude=-114.1, maxlongitude=-108.9),
    # Southern California coast, used for the offshore Manhattan Beach / Hermosa Beach sample.
    "socal_coast": dict(minlatitude=33.5, maxlatitude=34.3, minlongitude=-118.8, maxlongitude=-118.0),
}


def fetch_usgs(region: str, start: str, end: str, min_mag: float, out: Path) -> Path:
    """Download a CSV from the USGS API. The API refuses requests matching more than 20,000 events."""
    params = dict(format="csv", starttime=start, endtime=end, minmagnitude=min_mag, orderby="time-asc", **REGIONS[region])
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "quake-ledger (public analysis scripts)"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        out.write_bytes(resp.read())
    return out


def load_catalog(path: Path, tz: str) -> pd.DataFrame:
    """Load a USGS CSV, keep only real earthquakes (drops mining and quarry blasts, explosions)."""
    df = pd.read_csv(path)
    df = df[df["type"] == "earthquake"].copy()
    df["t"] = pd.to_datetime(df["time"], utc=True).dt.tz_convert(tz)
    df["year"] = df["t"].dt.year
    return df


def in_box(df: pd.DataFrame, lat: tuple[float, float], lon: tuple[float, float]) -> pd.DataFrame:
    return df[df["latitude"].between(*lat) & df["longitude"].between(*lon)]


def save_json(name: str, obj: dict) -> None:
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / name).write_text(json.dumps(obj, indent=2, default=str) + "\n")
