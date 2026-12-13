"""Sample finding: a spot near Little America, Wyoming with no M2.5+ earthquakes for decades, then 40 since Nov 2024.

Also runs a box-size sensitivity check, because the "quiet for 25 years" claim depends on how small the box is.
Writes results/little_america_wy.json and results/little_america_wy_monthly.png.
"""
from __future__ import annotations

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import RESULTS, SNAPSHOTS, in_box, load_catalog, save_json

df = load_catalog(SNAPSHOTS / "utah_region_m2.5_2000_onward.csv", "America/Denver")
BOXES = {
    "tight (about 7 km x 5 km)": ((41.53, 41.59), (-109.91, -109.85)),
    "medium (about 14 km x 11 km)": ((41.50, 41.62), (-109.95, -109.81)),
    "wide (about 67 km x 49 km)": ((41.30, 41.90), (-110.20, -109.60)),
}
CUT = pd.Timestamp("2024-11-19", tz="America/Denver")

sens = {}
for name, (lat, lon) in BOXES.items():
    b = in_box(df, lat, lon)
    sens[name] = {
        "before_2024_11_19": int((b["t"] < CUT).sum()),
        "since_2024_11_19": int((b["t"] >= CUT).sum()),
        "in_2026": int((b["year"] == 2026).sum()),
    }
tight = in_box(df, *BOXES["tight (about 7 km x 5 km)"])
by_year = tight.groupby("year").size().reindex(range(2000, 2027), fill_value=0)
monthly = (
    tight.assign(month=tight["t"].dt.tz_localize(None).dt.to_period("M")).groupby("month").size()
    .reindex(pd.period_range("2024-01", "2026-12", freq="M"), fill_value=0)
)
out = {
    "source": "USGS ComCat FDSN event API, M2.5+, type=earthquake (mining explosions and blasts removed)",
    "snapshot": "data/snapshots/utah_region_m2.5_2000_onward.csv",
    "tight_box": BOXES["tight (about 7 km x 5 km)"],
    "tight_box_counts_by_year": {int(k): int(v) for k, v in by_year.items()},
    "tight_box_first_event": str(tight["t"].min()),
    "tight_box_total": int(len(tight)),
    "largest_2026_in_tight_box": float(tight[tight["year"] == 2026]["mag"].max()),
    "box_size_sensitivity": sens,
    "caveats": [
        "USGS regional notes say earthquakes tied to trona mining occur in southwestern Wyoming, so a mining link is possible.",
        "In a wider box there were M2.5+ events before Nov 2024, so 'quiet for 25 years' only holds for the tight box.",
        "Catalog coverage near the edge of a seismic network can change over time.",
    ],
}
save_json("little_america_wy.json", out)
print("tight box by year (non-zero):", {y: n for y, n in out["tight_box_counts_by_year"].items() if n})
print("first event in tight box:", out["tight_box_first_event"], " total:", out["tight_box_total"])
for k, v in sens.items():
    print(f"{k:32} {v}")

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar([str(p) for p in monthly.index], monthly.values, color="#2f6fdb")
ax.set_title("M2.5+ earthquakes in a ~7 km x 5 km box near Little America, WY, by month")
ax.set_ylabel("Earthquakes (M2.5+)")
ax.tick_params(axis="x", labelrotation=90, labelsize=7)
ax.text(0.01, 0.95, "Source: USGS ComCat. Mining-related events removed by USGS event type.", transform=ax.transAxes, fontsize=8, va="top")
fig.tight_layout()
fig.savefig(RESULTS / "little_america_wy_monthly.png", dpi=150)
