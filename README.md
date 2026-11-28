# The Hidden Internet — Telangana Connectivity Gap Analysis

A notebook-first analytics project with a preserved, responsive final dashboard plus separate standalone analysis pages. The existing dashboard opens directly at `/` and is not replaced. The additional pages split overview, district map, connectivity, performance, regional gaps, and history into their own URLs. There is no login page or registration flow. Complete data cleaning and preprocessing remain in the Python Jupyter notebook.

## What the supplied dataset contains

The supplied workbook has one sheet, `Hidden_Internet_Data`, with 120 observations and 22 columns. It covers 10 districts, 12 mandal/location labels, Rural/Semi-Urban/Urban observations, two network providers, five dates from 2026-10-02 through 2026-10-14, and network categories 3G, 4G, and No Signal. The input includes 10 missing `Latency_ms` values; the notebook keeps them missing and annotates whether a missing value is associated with a no-signal record or missing in source. It contains no 2G or 5G records, so neither is estimated. The supplied table has no latitude/longitude; district polygons are a separate reference layer, not measurement coordinates.

Metrics in the app are descriptive of the selected records. `Network_Available`, `Digital_Access_Issue`, `Connection_Quality`, speed, latency, packet loss, outage duration, and household-estimate fields remain distinct measures. A derived index or population-wide estimate is not invented. The household field is shown only as a record-level estimate, not summed across repeated observations.

## Project structure

- `The_Hidden_Internet_Connectivity_Gap_Analysis.ipynb` is the Python notebook for source inspection, complete cleaning/preprocessing, EDA, historical snapshots, chart/report outputs, and SQLite integration.
- `dataset/` contains the supplied workbook, faithful original CSV export, and notebook-generated cleaned CSV.
- `historical_data/` stores one CSV snapshot for each distinct observed date. The bundled dataset has five dates.
- `outputs/charts/`, `outputs/maps/`, and `outputs/reports/` contain reproducible analysis artifacts and map provenance.
- `public/index.html` is the preserved final dashboard entry point. `public/styles.css` and `public/app.js` provide its responsive interface, filters, charts, map, uploads, and exports. `public/pages/` contains standalone pages at `/pages/` for Overview, District map, Connectivity, Performance, Regional gaps, and History; these use shared page assets in `public/pages.css` and `public/pages.js`. `public/data/` contains browser-ready cleaned data and district boundaries, and `public/pages/snapshots/` makes observed-date CSVs available on static hosting.
- `app.py` serves the same dashboard locally, provides API reads/exports, and saves accepted uploads transactionally to SQLite. It validates the canonical schema but does not replace the notebook's cleaning workflow.
- `database/schema.sql` documents the SQLite database. `database/schema_mysql.sql` is an optional MySQL 8 starter schema.
- `vercel.json` configures static hosting from `public/`.

## Install and run locally

Python 3.10 or later is recommended.

```bash
cd The_Hidden_Internet
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run every cell of the data-cleaning notebook from the top. It reads `dataset/original_dataset.csv`, writes the cleaned CSV, builds the date snapshots, produces the charts and report, and creates or replaces the SQLite tables using the supplied records.

Start the dashboard locally:

```bash
python app.py
```

Open `http://127.0.0.1:5000` for the unchanged final dashboard, or `http://127.0.0.1:5000/pages/` for the standalone page collection. The local API offers `/api/data`, `/api/history`, `/api/upload`, `/api/export`, and `/health`. Accepted imports in local mode are saved to `database/connectivity_history.db`; the browser also keeps a working copy in local storage. SQLite is included and requires no separate database service.

Run the local API tests with:

```bash
python -m unittest discover -s tests -v
```

To use the optional MySQL schema, create a MySQL 8 database and import `database/schema_mysql.sql`, then load the cleaned CSV with your preferred secure ETL tool. No MySQL service or credentials are bundled.

## Dashboard controls

The final dashboard includes all analytics in one continuous view and remains unchanged. The separate pages provide dedicated URLs for Overview, District Map, Connectivity, Performance, Regional Gaps, and History. These pages share district, Rural/Semi-Urban/Urban area, network technology, provider, and date-range filters. The preserved dashboard additionally includes CSV/Excel upload with append or replace, filtered CSV export, and a downloadable HTML report that can be printed to PDF.

Missing measures remain unavailable rather than fabricated. The technology selector includes 2G and 5G, but the supplied dataset has no records for either generation. Map polygons are not measurements; unmatched dataset districts remain available in the ranking and filters.

## Deploy to Vercel

The Vercel target is the static dashboard. It does not require a Python server or SQLite on Vercel. Filters, charts, map display, imports, local-browser history, and exports run in the browser. Browser uploads/history are local to each browser; the included SQLite database and Flask write API are for local use. For shared persistence across visitors, connect a managed SQL/object-storage service and add protected server-side credentials rather than relying on serverless local files.

1. Push this project to a public GitHub repository or import its repository into Vercel.
2. In Vercel, choose **Add New → Project** and import the repository with its root as the project root.
3. Vercel reads `vercel.json`; its build command is a no-op and output directory is `public`. No Python dependencies are needed for static hosting.
4. Deploy. The dashboard loads `public/data/cleaned_dataset.csv` and `public/data/telangana_districts.geojson`.

For Vercel CLI, run `npm i -g vercel`, then `vercel` from the project root and follow its prompts. Do not put secrets in this public repository. When refreshing the canonical dataset, rerun the notebook so the cleaned CSV and browser copy stay synchronized, then commit both outputs.

## Map provenance and limits

The polygon layer is from [gggodhwani/telangana_boundaries](https://github.com/gggodhwani/telangana_boundaries), which documents district boundaries extracted from the Government of Telangana Tank Information System and includes an MIT licence. The layer is a legacy district vintage, not a current 33-district boundary set. It does not include a matching polygon for Sangareddy under the supplied dataset labels. The map explicitly flags unmatched district geometry while all dataset districts remain available in ranking/filter controls. No placeholder or invented polygon is used. The OpenStreetMap basemap is attributed on the map itself.

## Reproducibility and interpretation

The cleaning notebook records source schema, dtypes, missingness, validation findings, transformations, and post-cleaning checks. It preserves row-level zeros and the source's unavailable latency values. Historical files represent observed dates in the supplied source, not a continuous time series. Small district or area-type sample sizes are displayed beside rates; compare cautiously. The source workbook and dataset are user-provided, as requested.
