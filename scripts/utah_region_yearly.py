"""Sample finding: how many M2.5+ earthquakes per year in the wider Utah region, 2000 to 2026?

Writes results/utah_region_yearly.json and results/utah_region_yearly.png.
"""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import RESULTS, SNAPSHOTS, load_catalog, save_json

df = load_catalog(SNAPSHOTS / "utah_region_m2.5_2000_onward.csv", "America/Denver")
by_year = df.groupby("year").size()
baseline = by_year.loc[2000:2025]
out = {
    "source": "USGS ComCat FDSN event API, M2.5+, type=earthquake, box 36.9-42.1N 114.1-108.9W",
    "snapshot": "data/snapshots/utah_region_m2.5_2000_onward.csv",
    "counts_by_year": {int(k): int(v) for k, v in by_year.items()},
    "median_2000_2025": float(baseline.median()),
    "count_2026_through_last_event": int(by_year.loc[2026]),
    "last_event_in_snapshot": str(df["t"].max()),
    "note": "2026 is a partial year (through the last event in the snapshot). 2020 includes the Magna M5.7 sequence.",
}
save_json("utah_region_yearly.json", out)
print({k: out[k] for k in ("median_2000_2025", "count_2026_through_last_event", "last_event_in_snapshot")})
print("2020:", out["counts_by_year"][2020])

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(by_year.index.astype(str), by_year.values, color=["#c8702a" if y == 2026 else "#9bb7e8" for y in by_year.index])
ax.axhline(baseline.median(), color="gray", ls="--", label=f"Median 2000-2025: {baseline.median():.0f}")
ax.set_title("M2.5+ earthquakes per year in the Utah-region box (36.9-42.1N, 114.1-108.9W)")
ax.legend()
ax.tick_params(axis="x", labelrotation=90, labelsize=7)
ax.text(0.01, -0.22, "Source: USGS ComCat. 2026 is partial. Box includes parts of WY, ID, NV, CO, AZ.", transform=ax.transAxes, fontsize=7)
fig.tight_layout()
fig.savefig(RESULTS / "utah_region_yearly.png", dpi=150)
