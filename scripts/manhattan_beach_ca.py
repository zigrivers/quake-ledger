"""Sample finding: offshore Manhattan Beach / Hermosa Beach, CA sequence that began in late November 2026.

Writes results/manhattan_beach_ca.json and results/manhattan_beach_ca_daily.png.
"""
from __future__ import annotations

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import RESULTS, SNAPSHOTS, in_box, load_catalog, save_json

df = load_catalog(SNAPSHOTS / "socal_coast_m2.5_2015_onward.csv", "America/Los_Angeles")
box = in_box(df, (33.80, 33.90), (-118.53, -118.42))
start = pd.Timestamp("2026-11-22", tz="America/Los_Angeles")
before, since = box[box["t"] < start], box[box["t"] >= start]
daily = since.groupby(since["t"].dt.date).size()
out = {
    "source": "USGS ComCat FDSN event API, M2.5+, type=earthquake, box 33.80-33.90N 118.53-118.42W",
    "snapshot": "data/snapshots/socal_coast_m2.5_2015_onward.csv",
    "events_2015_through_2026_11_21": int(len(before)),
    "events_since_2026_11_22": int(len(since)),
    "m3_plus_since": int((since["mag"] >= 3).sum()),
    "m4_plus_since": int((since["mag"] >= 4).sum()),
    "largest_mag_since": float(since["mag"].max()),
    "largest_event_time": str(since.loc[since["mag"].idxmax(), "t"]),
    "events_on_2026_11_28": int(daily.get(pd.Timestamp("2026-11-28").date(), 0)),
    "daily_counts": {str(k): int(v) for k, v in daily.items()},
    "last_event_in_snapshot": str(since["t"].max()),
    "caveat": "A burst of small earthquakes does not say whether a larger one will follow. This is a pattern, not a forecast.",
}
save_json("manhattan_beach_ca.json", out)
print({k: v for k, v in out.items() if k not in ("daily_counts", "caveat")})

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar([d.strftime("%b %d") for d in daily.index], daily.values, color="#2f6fdb")
ax.set_title("M2.5+ earthquakes offshore Manhattan Beach / Hermosa Beach, CA, by day (days with events)")
ax.set_ylabel("Earthquakes (M2.5+)")
ax.tick_params(axis="x", labelrotation=60, labelsize=8)
ax.text(0.55, 0.9, f"2015 to Nov 21, 2026: {len(before)} events in this box", transform=ax.transAxes, fontsize=9)
fig.tight_layout()
fig.savefig(RESULTS / "manhattan_beach_ca_daily.png", dpi=150)
