# Quake Ledger

Open analysis scripts behind **Quake Ledger**, a project that points AI agents at large public datasets, looks for patterns that can be checked, and turns the best ones into short posts with one chart each. It starts with earthquakes in Utah and the Intermountain West, and may grow to other Earth hazards later.

> **AI-assisted.** The analysis code, charts and draft wording are produced with AI agents. A human approves every public post before it goes out, and every number is meant to be re-derived from the source before posting. Treat everything here as a starting point to check, not a finished scientific result.

The name and this repository may be renamed later.

## What is in here

| Path | What it is |
| --- | --- |
| `scripts/utah_region_yearly.py` | M2.5+ earthquakes per year in a wider Utah-region box, 2000 to 2026. |
| `scripts/little_america_wy.py` | A small box near Little America, Wyoming, with a box-size sensitivity check. |
| `scripts/manhattan_beach_ca.py` | A sequence offshore of Manhattan Beach and Hermosa Beach, California, from late November 2026. |
| `scripts/fetch_usgs.py` | Optional: re-download fresh catalog snapshots from the USGS API. |
| `data/snapshots/` | The USGS catalog snapshots the results were computed from (pulled Dec 12-13, 2026). |
| `results/` | The numbers (JSON) and charts (PNG) the scripts produce. |

## Data sources and licenses

| Source | What we use | License / terms |
| --- | --- | --- |
| [USGS ComCat earthquake catalog](https://earthquake.usgs.gov/fdsnws/event/1/) | Earthquake time, location, depth, magnitude, event type | U.S. Government work, public domain. USGS asks that you credit it as the source ([USGS FAQ](https://www.usgs.gov/faqs/are-usgs-reportspublications-copyrighted)). |
| [NOAA NCEI](https://www.ncei.noaa.gov/) and other NOAA data | Planned for later weather and storm findings. Not used by the scripts yet. | U.S. Government data, generally public domain. Terms are re-checked per dataset before use. |

Credit: *Earthquake data from the U.S. Geological Survey (USGS). USGS does not endorse this project.*

**The code** in this repository is released under the [MIT License](LICENSE). **The data** is not covered by that license: it belongs to its sources and keeps their terms. No commercial or personal-use-only market data is included or used.

## How to rerun the analysis

Requires Python 3.10 or newer.

```bash
git clone <this repository>
cd <this repository>
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cd scripts
python3 utah_region_yearly.py
python3 little_america_wy.py
python3 manhattan_beach_ca.py
```

Each script reads a snapshot from `data/snapshots/`, prints its key numbers, and writes JSON and a chart to `results/`. Using the committed snapshots reproduces the numbers below exactly.

To pull the current catalog instead, run `python3 fetch_usgs.py` first. USGS revises its catalog over time, so a new pull can give slightly different numbers.

## Sample results (snapshots pulled Dec 12-13, 2026)

These are draft observations, not conclusions.

- **Utah-region box** (36.9-42.1 N, 114.1-108.9 W; this box also includes parts of Wyoming, Idaho, Nevada, Colorado and Arizona): the catalog lists 89 earthquakes of M2.5 or more in 2026 through Dec 11, against a median of 39 per year for 2000-2025. Only 2020 (118, the year of the Magna M5.7 earthquake) was higher.
- **Near Little America, Wyoming**: in a box about 7 km by 5 km (41.53-41.59 N, 109.91-109.85 W) the catalog lists no M2.5+ earthquakes from 2000 until Nov 19, 2024, then 40 since: 4 in 2024, 13 in 2025 and 23 in 2026. **This depends on the box size.** In a box about 14 km by 11 km there are 4 events before Nov 19, 2024, and in a box about 67 km by 49 km there are 27. USGS notes that earthquakes tied to trona mining occur in southwestern Wyoming, so mining is a possible explanation. Worth checking, not a conclusion.
- **Offshore Manhattan Beach and Hermosa Beach, California**: the catalog lists 9 earthquakes of M2.5 or more in a small box from 2015 through Nov 21, 2026, then 37 from Nov 22 to Dec 8, 2026. That includes 17 of M3.0 or more, 4 of M4.0 or more, a M5.01 on Nov 28, and 25 events on that day.

## Limits

- **Patterns, not predictions.** Nothing here forecasts earthquakes, and nothing here is safety advice. For official information use the [USGS](https://earthquake.usgs.gov/) and the [University of Utah Seismograph Stations](https://quake.utah.edu/).
- **Boxes are hand-chosen.** Results can change with the box. Where we know this, the script includes a sensitivity check.
- **Catalog changes.** New stations, changed software or revised magnitudes can make activity look new when it is not. Counts depend on the catalog's completeness, which differs by place and year. Magnitudes mix several types (mostly ML, some MD and Mw).
- **Mining and blasts.** We keep only events whose USGS type is `earthquake`. Mislabelled or unlabelled mining events can remain.
- **No significance testing.** We look at many places, so some patterns will appear by chance. These scripts generate leads to check, with no multiple-comparison correction.
- **Depths** near zero or negative are relative to sea level in this catalog and are uncertain.
- **Times** are shown in local time (America/Denver or America/Los_Angeles). Counts for partial years end at the last event in the snapshot.
- **People.** Findings are about places and events. No claims are made about named private individuals.

## Contributing and corrections

If you find a mistake, please open an issue with the script, the box and the numbers you got. Corrections are welcome and will be noted in the project's posts.
