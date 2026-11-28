# Implementation plan — The Hidden Internet

## Product and implementation

The project preserves the final dashboard at the repository root and also provides separate standalone pages for overview, district map, connectivity, performance, regional gaps, and history under `public/pages/`. There is no login, registration, password recovery, authentication store, or role-based login workspace. The original Python Jupyter notebook remains the complete source for dataset inspection, cleaning/preprocessing, EDA, date snapshots, reproducible artifacts, and connectivity SQLite integration.

`public/index.html` is the preserved final dashboard entry point. `public/pages/` contains individual analysis pages with independent URLs and shared filters; `public/pages.css` and `public/pages.js` implement their own responsive experience. `public/styles.css` and `public/app.js` remain the dashboard assets and are not changed. Local Flask (`app.py`) serves both sets of pages and adds a SQLite-backed upload API. Vercel serves the static `public/` application; its browser-side upload/history is per browser and is not centrally shared.

Analytics read the supplied cleaned data and preserve source limitations. No population-wide estimates, geographic coordinates, missing latency values, or unobserved technology-generation records are invented. The map uses a separately sourced legacy boundary layer and flags unmatched district geometry.

## Project structure

- `The_Hidden_Internet_Connectivity_Gap_Analysis.ipynb`: complete Python cleaning, data QA, EDA, historical snapshots, chart/report output, map preparation, and connectivity SQLite creation.
- `dataset/`: supplied workbook, faithful original CSV export, and notebook-generated cleaned CSV.
- `historical_data/`: observed-date snapshots and manifest generated from the supplied records.
- `outputs/charts/`, `outputs/maps/`, `outputs/reports/`: reproducible artifacts and map provenance.
- `database/`: generated connectivity SQLite database plus SQLite/MySQL schema scripts.
- `app.py`: local Flask dashboard server and transactional data API; data cleaning remains in the notebook.
- `public/`: the preserved dashboard, standalone pages, browser-ready dataset and district geometry, static-hostable snapshot copies, and Vercel static deployment assets.
- `tests/`, `requirements.txt`, `vercel.json`, and `README.md`: application checks, Python dependencies, deployment configuration, and setup guidance.

## Design

- **Design movement:** editorial civic-tech dashboard, guided by the supplied connectivity-dashboard reference.
- **Core principles:** evidence-first metrics; compact, readable visualizations; navigation that clearly separates dashboard sections; transparent disclosure of missing coverage.
- **Color philosophy:** white and soft-gray surfaces keep the data legible; orange highlights key actions, red indicates reported access gaps, green signals availability, and sky blue marks performance data.
- **Layout paradigm:** a persistent desktop sidebar with a spacious, scrollable analytics workspace; the same dashboard reorganizes to a compact mobile navigation and stacked cards.
- **Signature elements:** the multicolor signal mark, accent-rail KPI cards, and an interactive district map paired with clickable rankings.
- **Interaction philosophy:** filters update all charts, map shading, and rankings; clicking a map feature or district ranking narrows the active view; imports and exports report their results clearly.
- **Animation:** restrained card entrance and hover transitions, a subtle data-connected pulse, and smooth chart refreshes; honor reduced-motion preferences.
- **Typography:** DM Sans for interface text and DM Mono for dates, labels, and quantitative details.
- **Brand essence:** a transparent view of observed digital connectivity gaps across Telangana; precise, useful, candid.
- **Brand voice:** “Every number traces back to an observation.” “No 2G or 5G records in this dataset—nothing is inferred.”
- **Wordmark & logo:** a compact text wordmark paired with a four-color signal mark; reuse the orange `#F28C28` accent.

## Material constraints

The supplied source contains 120 observations from 2026-10-02 through 2026-10-14 across ten named districts and three area types. It contains no 2G or 5G observations, no coordinates, and ten missing latency values. The sourced district-boundary layer is a legacy vintage without a Sangareddy match. Metrics describe the supplied records, not statewide prevalence; repeated household estimates are not summed.

The Vercel site is static; browser-side imports and history do not create shared persistence. Durable, cross-user uploads require an explicitly connected managed backend. The local Flask deployment uses SQLite for accepted canonical rows. No login or account-management functionality is included.
