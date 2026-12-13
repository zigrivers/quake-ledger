"""Re-download the catalog snapshots from the USGS API (optional; snapshots are already in data/snapshots).

Usage:
    python scripts/fetch_usgs.py            # writes data/snapshots/*.csv with today's catalog
Note: the USGS catalog is revised over time, so new pulls can differ slightly from the committed snapshots.
"""
from __future__ import annotations

import datetime as dt

from common import SNAPSHOTS, fetch_usgs

SNAPSHOTS.mkdir(parents=True, exist_ok=True)
end = (dt.date.today() + dt.timedelta(days=1)).isoformat()
print(fetch_usgs("utah_region", "2000-01-01", end, 2.5, SNAPSHOTS / "utah_region_m2.5_2000_onward.csv"))
print(fetch_usgs("socal_coast", "2015-01-01", end, 2.5, SNAPSHOTS / "socal_coast_m2.5_2015_onward.csv"))
