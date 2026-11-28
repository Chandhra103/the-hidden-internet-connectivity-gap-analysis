# Implementation plan — The Hidden Internet

## Product and implementation

Build a notebook-first data project around the supplied `Hidden_Internet_Data` Excel sheet. The notebook is the single reproducible source for loading, cleaning, profiling, exporting the cleaned CSV, making date snapshots, generating analytical outputs, and creating the SQLite database. It preserves source values where valid, parses observation dates, standardizes categorical whitespace/case, checks duplicate IDs and numeric ranges, and leaves the ten unmeasured latency values missing with a documented reason instead of imputing them.

The dashboard is a responsive static web app (HTML/CSS/JavaScript) that reads the notebook-generated cleaned CSV and district GeoJSON. Chart.js drives interactive charts, Leaflet renders district boundaries, and SheetJS handles CSV/Excel uploads. Filters are applied to the uploaded/loaded records in the browser. An upload can append or replace the current working view; browser-local storage retains uploaded history and snapshots on that browser. CSV and printable HTML/PDF reports are generated from the filtered data.

For local use, a small Flask server serves the dashboard and exposes SQLite-backed data/upload/export routes. Uploads to this local server are stored transactionally in `database/connectivity_history.db`; the server validates the canonical dataset schema and does not contain a second data-cleaning pipeline. For Vercel, deploy the static dashboard from `public/`; no Python server or durable Vercel filesystem is required. The deployed static dashboard still supports browser-side upload, filters, visualizations, history in that browser, and exports. Durable, shared user uploads require a separately provisioned persistent database/storage service; the included SQLite database is the local project database.

## Project structure

- `The_Hidden_Internet_Connectivity_Gap_Analysis.ipynb`: complete cleaning, data QA, EDA, snapshots, reports, charts, map preparation, and SQLite creation.
- `dataset/`: supplied workbook, faithful original CSV export, notebook-generated cleaned CSV.
- `historical_data/`: actual observation-date snapshots generated from the supplied dataset.
- `outputs/charts/`, `outputs/maps/`, `outputs/reports/`: reproducible analysis artifacts and boundary data.
- `database/`: generated SQLite database and SQL DDL for SQLite/MySQL.
- `app.py`: local Flask dashboard and transactional SQLite API; data cleaning remains in the notebook.
- `public/`: Vercel-deployable static dashboard, CSS/JavaScript, and browser-ready data assets.
- `requirements.txt`, `vercel.json`, and `README.md`: install/run/deploy instructions.

## Design

- **Design movement:** editorial civic-tech dashboard, using the supplied RTR reference as a structural and color reference.
- **Core principles:** evidence-first metrics; compact but readable cards; filters remain visible; missing coverage is named instead of hidden.
- **Color philosophy:** white and soft-gray surfaces for clarity, orange for emphasis, red for gaps/alerts, green for availability, and sky blue for network performance.
- **Layout paradigm:** fixed collapsible side rail at desktop, single-column mobile flow, generous KPI strip, then a wide map and paired analysis cards.
- **Signature elements:** thin colored KPI rails, an animated Telangana choropleth, and restrained rounded analytic cards.
- **Interaction philosophy:** immediate filter response; tooltips show sample counts; unsupported technologies display “No records”; uploads require clear append/replace behavior.
- **Animation:** short fade/slide-in on initial load, count-up KPIs, chart transitions, and reduced-motion support; no continuous movement.
- **Typography:** Inter/system sans for UI, monospaced numerals for metric readouts, clear small-caps labels.
- **Brand essence:** a transparent field-data view of the connectivity gap across Telangana; precise, useful, candid.
- **Brand voice:** “Every number traces back to an observation.” “No 5G records in this dataset—nothing is inferred.”
- **Wordmark & logo:** compact signal bars nested into a Telangana-outline motif, drawn with inline SVG.
- **Signature brand color:** Telangana signal orange `#F28C28`.

## Material constraints

The source contains 120 observations from 2026-10-02 through 2026-10-14 across ten named districts and three area types. It has no 5G or 2G observations, no coordinates, and ten missing latency values. The boundary source is a legacy 10-district layer that predates current district splits; the ten observations district labels do not all match its features (Sangareddy is not represented). The map must identify the source vintage and unmapped district rather than fabricate geometry. Summary metrics are descriptive of these records only, not a population-representative statewide estimate. No population denominator or formal definition for a composite “gap index” is supplied, so the app exposes observed availability, issue rate, quality, and household estimate fields without inventing an index.
