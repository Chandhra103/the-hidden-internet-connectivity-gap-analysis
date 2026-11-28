# Implementation plan — The Hidden Internet

## Product and implementation

The analytics workflow remains notebook-first: `The_Hidden_Internet_Connectivity_Gap_Analysis.ipynb` is the reproducible source for inspecting, cleaning, profiling, exporting the cleaned CSV, creating date snapshots, producing EDA outputs, and building the connectivity SQLite database. It preserves valid source values and leaves the ten unmeasured latency values missing rather than imputing them.

The original interactive HTML/CSS/JavaScript dashboard and its local Flask/Vercel delivery remain available from the prior project. The new authentication and role-gated workspace is a separate Python Jupyter notebook using `ipywidgets`, Plotly, Python password/session logic, and SQLite; no standalone HTML, CSS, JavaScript, or Power BI is introduced for the login system. Successful notebook login opens its analytics dashboard, organized as separate tabs/pages, and reads the existing notebook-cleaned dataset rather than implementing a second cleaning pipeline.

The auth store is a separate local SQLite file (`database/authentication.sqlite3`) ignored by Git. Passwords use per-user salted PBKDF2-HMAC-SHA256 hashes, role values are enumerated, self-registration only grants General Viewer, and Administrator provisioning/reset-token issuance is explicit. Reset tokens are single-use, hashed at rest, and short-lived; an Administrator must deliver a token through an independently verified channel because no email sender is configured. Sessions live in kernel memory and expire after inactivity and a maximum lifetime. The notebook is a private, single-kernel workflow, not a production identity service: anyone with kernel/source access can bypass UI permissions. It does not protect the pre-existing static/Vercel dashboard; public multi-user login would require a server-side identity layer and isolated sessions.

For local use, Flask serves the original dashboard and exposes SQLite-backed data/upload/export routes. For Vercel, the original static dashboard is deployed from `public/`; browser uploads/history remain local to each browser. The notebook authentication DB, code, and user details are not included in the static Vercel deployment.

## Project structure

- `The_Hidden_Internet_Connectivity_Gap_Analysis.ipynb`: complete cleaning, data QA, EDA, snapshots, reports, charts, map preparation, and connectivity SQLite creation.
- `The_Hidden_Internet_Login_and_Role_Based_Dashboard.ipynb`: Python-only widget login/registration/recovery and separate role-authorized analytics pages.
- `dataset/`: supplied workbook, faithful original CSV export, and notebook-generated cleaned CSV.
- `historical_data/`: actual observation-date snapshots generated from the supplied dataset.
- `outputs/charts/`, `outputs/maps/`, `outputs/reports/`: reproducible analysis artifacts and boundary data; user-specific notebook exports are Git-ignored.
- `database/`: generated connectivity SQLite database, optional authentication database (local, ignored), and SQL DDL for the connectivity schema.
- `app.py`: local Flask dashboard and transactional SQLite API; data cleaning remains in the analysis notebook.
- `public/`: Vercel-deployable static dashboard, CSS/JavaScript, and browser-ready data assets from the original project.
- `requirements.txt`, `vercel.json`, and `README.md`: install/run/deploy instructions.

## Design

- **Design movement:** editorial civic-tech dashboard, using the supplied reference as a structural and color guide.
- **Core principles:** evidence-first metrics; compact but readable panels; page-specific navigation; role-based visibility; missing coverage is named instead of hidden.
- **Color philosophy:** white and soft-gray notebook surfaces for clarity, orange for emphasis, red for gaps/alerts, green for availability, and sky blue for network performance.
- **Layout paradigm:** a compact login/setup panel followed by separate notebook tab pages with a shared filter row. Only pages granted to the current role are created.
- **Signature elements:** colored interactive Plotly charts, sample counts beside measures, and an explicit “observed records only” interpretation note.
- **Interaction philosophy:** ipywidgets callbacks handle login, registration, filters, page navigation, user-role management, and logout; Python checks permissions again when a protected page/action runs.
- **Animation:** use native notebook interaction and chart transitions only; no custom JavaScript or standalone frontend assets.
- **Typography:** Jupyter's readable system typography and clear headings; metric tables use explicit units.
- **Brand essence:** a transparent field-data view of the connectivity gap across Telangana; precise, useful, candid.
- **Brand voice:** “Every number traces back to an observation.” “No 5G records in this dataset—nothing is inferred.”
- **Wordmark & logo:** compact text-first notebook title; reuse the project's Telangana signal-orange `#F28C28` accent in charts and action buttons.

## Material constraints

The source contains 120 observations from 2026-10-02 through 2026-10-14 across ten named districts and three area types. It has no 2G or 5G observations, no coordinates, and ten missing latency values. The boundary source is a legacy layer without a Sangareddy match. Metrics are descriptive of the records, not statewide estimates; repeated household estimates are not summed.

Notebook auth is local/private. The reset flow has no SMTP/email integration; one-time tokens must be communicated separately. SQLite file permissions do not encrypt database contents. The static/Vercel dashboard remains unauthenticated; do not represent this notebook login as a production security boundary for that site.
