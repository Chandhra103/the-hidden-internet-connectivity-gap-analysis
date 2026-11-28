# The Hidden Internet — Telangana Connectivity Gap Analysis

A complete, notebook-first analytics project and responsive dashboard built from the supplied `the_hidden_internet_dataset.xlsx`. Cleaning and preprocessing are performed in `The_Hidden_Internet_Connectivity_Gap_Analysis.ipynb`; the dashboard and local server consume its cleaned outputs rather than implementing a second cleaning pipeline.

## What the supplied dataset contains

The workbook has one sheet, `Hidden_Internet_Data`, with 120 records and 22 columns. It covers 10 districts, 12 mandal/location labels, Rural/Semi-Urban/Urban observations, two network providers, five dates from 2026-10-02 through 2026-10-14, and network categories 3G, 4G, and No Signal. The input includes 10 missing `Latency_ms` values; the notebook keeps them missing and annotates whether a missing value is associated with a no-signal record or missing in source. It contains no 2G or 5G records, so neither is estimated. The supplied table has no latitude/longitude; district polygons are a separate reference layer, not measurement coordinates.

Metrics in the app are descriptive of the selected records. `Network_Available`, `Digital_Access_Issue`, `Connection_Quality`, speed, latency, packet loss, outage duration, and household-estimate fields remain distinct measures. A derived index or population-wide estimate is not invented. The household field is shown only as a record-level estimate, not summed across repeated observations.

## Files and folders

- `dataset/original_dataset.csv` is a faithful CSV export of the supplied worksheet; `dataset/source_workbook.xlsx` preserves the uploaded source.
- `dataset/cleaned_dataset.csv`, historical snapshots, outputs, and `database/connectivity_history.db` are produced by executing the notebook.
- `historical_data/` gets one snapshot per distinct `Observation_Date` found in the source. The bundled dataset has five dates.
- `outputs/charts/` and `outputs/reports/` contain reproducible figures and summary artifacts. `outputs/maps/` contains the sourced map layer and licence.
- `public/` contains the browser dashboard and Vercel static deployment assets. Charts and maps are interactive; filters respond immediately.
- `app.py` serves the dashboard locally, offers API reads and exports, and writes accepted canonical upload rows transactionally to SQLite. It validates the supplied schema but does not impute or clean uploads; use the notebook for the complete cleaning workflow.
- `The_Hidden_Internet_Login_and_Role_Based_Dashboard.ipynb` is a Python/ipywidgets login, registration, password-recovery, and role-based dashboard workspace. It reads the notebook-cleaned dataset and divides analytics into separately navigable notebook pages.
- The local auth store is `database/authentication.sqlite3` and is intentionally Git-ignored. It is created on first notebook execution; no user account or default password is committed.
- `database/schema.sql` documents SQLite. `database/schema_mysql.sql` is an optional MySQL 8 starter schema.

## Install and run locally

Python 3.10 or later is recommended.

```bash
cd The_Hidden_Internet
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
jupyter notebook The_Hidden_Internet_Connectivity_Gap_Analysis.ipynb
```

Run every cell of the data-cleaning notebook from the top. It reads `dataset/original_dataset.csv`, writes the cleaned CSV, builds the date snapshots, produces the charts/report, and creates or replaces the SQLite tables using the actual records. To use the notebook-only login and authenticated dashboard, open a separate notebook tab and run:

```bash
jupyter notebook The_Hidden_Internet_Login_and_Role_Based_Dashboard.ipynb
```

On an empty local auth database, create the first Administrator with a strong password. Subsequent public registration creates General Viewer accounts; an Administrator can promote accounts. The password-reset request is visible to Administrators in User Administration, who issue a 20-minute, single-use token for out-of-band delivery. No reset email is sent by the notebook. Run this notebook in a private Jupyter kernel; it is not a production shared-login service.

To serve the separate local browser dashboard, start Flask:

```bash
python app.py
```

Open `http://127.0.0.1:5000`. The local API offers `/api/data`, `/api/history`, `/api/upload`, `/api/export`, and `/health`. Imports made in this local mode are saved to `database/connectivity_history.db`; browsers also keep a working copy in their own local storage. SQLite is the included SQL integration and requires no separate database service. To use the optional MySQL schema, create a MySQL 8 database and import `database/schema_mysql.sql`; then load the cleaned CSV with your preferred secure ETL tool. No MySQL service or credentials are bundled.

Run the route, export, validation, and upload-persistence tests against a temporary database copy with:

```bash
python -m unittest discover -s tests -v
```

## Dashboard controls

The dashboard provides district, area-type, network-technology, provider, and date-range filters; animated record count, availability, mean download, and access-issue KPIs; a district boundary map; rural/semi-urban/urban comparison; network generation distribution; download/upload/latency analysis; reported quality, packet loss and outage summaries; clickable district issue rankings; date-wise comparisons; CSV and Excel import; filtered CSV download; and an HTML report that can be printed to PDF. File uploads need district, observation date, area type, and network type. Numeric metrics not supplied in an uploaded file remain unavailable. Append or replace is explicit. Browser-local history follows the current browser; exports let users keep/share copies.

The authenticated notebook workspace is a separate Python-only experience with page tabs for Overview, Regional Connectivity, Network & Performance, Service Reliability, Historical Trends, Decision Brief, Data Explorer, and User Administration. The page set depends on role: Administrator has all pages; Data Analyst has analysis/history and row-level explorer/export; Government / Telecom Decision-Maker has aggregate analysis and a decision brief; General Viewer sees overview and regional aggregates. Successful notebook login opens this dashboard. These notebook permissions do not secure the separate static browser dashboard.

## Deploy to Vercel

The Vercel target is the static browser application. It does not require a Python server or SQLite on Vercel. The dashboard’s filters, charts, map, imports, local-browser history and exports run in the browser; the included SQLite database and Flask write API are for local use. A Vercel static deployment cannot make browser uploads durable or shared across users. For centrally shared persistence, connect a managed SQL/object-storage service and add protected server-side credentials rather than relying on serverless local files.

**Authentication limitation:** the Jupyter login notebook is not deployed to Vercel and does not protect the static dashboard. The Vercel site remains unauthenticated. Do not treat notebook UI permissions as a security boundary for public multi-user access; that requires a server-side identity/session implementation and per-user isolation.

1. Push this folder to a public GitHub repository (or import the repository below into Vercel).
2. In Vercel, choose **Add New → Project**, import the repository, and leave the project root at the repository root.
3. Vercel reads `vercel.json`; the build command is a no-op and the output directory is `public`. No Python dependencies are needed for the static deployment.
4. Deploy. The HTML loads data from `public/data/cleaned_dataset.csv` and the boundary file from `public/data/telangana_districts.geojson`.

For Vercel CLI, run `npm i -g vercel`, then `vercel` from the project root and follow the prompts. Do not put secrets in this public repository. When refreshing the canonical dataset, rerun the notebook so the cleaned CSV and browser copy stay synchronized, then commit both outputs.

## Map provenance and limits

The polygon layer is from [gggodhwani/telangana_boundaries](https://github.com/gggodhwani/telangana_boundaries), which documents district boundaries extracted from the Government of Telangana Tank Information System and includes an MIT licence. The layer is a legacy district vintage, not a current 33-district boundary set. It does not include a matching polygon for Sangareddy under the supplied dataset labels. The map explicitly flags unmatched district geometry while all dataset districts remain available in ranking/filter controls. No placeholder or invented polygon is used. The OpenStreetMap basemap is attributed on the map itself.

## Reproducibility and interpretation

The notebook records source schema, dtypes, missingness, validation findings, transformations and post-cleaning checks. It preserves row-level zeros and the source’s unavailable latency values. Historical files represent observed dates in this source, not a continuous time series. Small district or area-type sample sizes are displayed beside rates; compare cautiously. The included source workbook and dataset are user-provided; the public repository will contain them because requested.
