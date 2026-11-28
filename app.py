"""Local dashboard server. Data cleaning is performed exclusively in the notebook."""
from __future__ import annotations
import json
import os
import sqlite3
from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory

ROOT = Path(__file__).resolve().parent
DB = ROOT / "database" / "connectivity_history.db"
PUBLIC = ROOT / "public"
REQUIRED = {"Record_ID", "Observation_Date", "District", "Area_Type", "Network_Type"}

app = Flask(__name__, static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024


def connect():
    if not DB.exists():
        raise FileNotFoundError("SQLite database is missing. Execute The_Hidden_Internet_Connectivity_Gap_Analysis.ipynb first.")
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


@app.get("/")
def home():
    return send_from_directory(PUBLIC, "index.html")


@app.get("/<path:path>")
def static_file(path: str):
    # Serve the Vercel/static dashboard assets locally; fall back to project files
    # only for explicit documentation/notebook downloads.
    public_file = PUBLIC / path
    if public_file.is_dir() and (public_file / "index.html").is_file():
        return send_from_directory(PUBLIC, f"{path.rstrip('/')}/index.html")
    if public_file.is_file():
        return send_from_directory(PUBLIC, path)
    return send_from_directory(ROOT, path)


@app.get("/api/data")
def get_data():
    try:
        with connect() as con:
            rows = con.execute("SELECT * FROM connectivity_observations ORDER BY Observation_Date, Record_ID").fetchall()
            return jsonify({"records": [dict(row) for row in rows], "count": len(rows)})
    except (sqlite3.Error, FileNotFoundError) as exc:
        return jsonify({"error": str(exc)}), 503


@app.get("/api/history")
def get_history():
    try:
        with connect() as con:
            dates = con.execute("SELECT * FROM daily_summary ORDER BY Observation_Date").fetchall()
            return jsonify([dict(row) for row in dates])
    except (sqlite3.Error, FileNotFoundError) as exc:
        return jsonify({"error": str(exc)}), 503


@app.post("/api/upload")
def upload_records():
    """Persist canonical, notebook-compatible rows. No imputation or normalization is done here."""
    body = request.get_json(silent=True) or {}
    records = body.get("records")
    mode = body.get("mode", "append")
    if mode not in {"append", "replace"}:
        return jsonify({"error": "mode must be append or replace"}), 400
    if not isinstance(records, list) or not records:
        return jsonify({"error": "records must be a non-empty array"}), 400
    if len(records) > 100000:
        return jsonify({"error": "A single upload is limited to 100,000 rows."}), 413
    if any(not isinstance(record, dict) for record in records):
        return jsonify({"error": "Every record must be a JSON object."}), 400
    missing = sorted(REQUIRED - set(records[0].keys()))
    if missing:
        return jsonify({"error": "Canonical fields are missing: " + ", ".join(missing)}), 400
    allowed = set(records[0].keys())
    if any(not isinstance(record, dict) or not REQUIRED.issubset(record.keys()) for record in records):
        return jsonify({"error": "Every row must include the required canonical columns."}), 400
    try:
        with connect() as con:
            if mode == "replace":
                con.execute("DELETE FROM connectivity_observations")
            columns = [r[1] for r in con.execute("PRAGMA table_info(connectivity_observations)").fetchall()]
            fields = [c for c in columns if c in allowed]
            if "Latency_Data_Status" not in fields and "Latency_Data_Status" in columns:
                fields.append("Latency_Data_Status")
            names = ",".join('"' + c.replace('"', '""') + '"' for c in fields)
            marks = ",".join("?" for _ in fields)
            sql = f"INSERT OR REPLACE INTO connectivity_observations ({names}) VALUES ({marks})"
            payload = []
            for record in records:
                row = {key: record.get(key) for key in fields}
                if "Latency_Data_Status" in fields and not row.get("Latency_Data_Status"):
                    row["Latency_Data_Status"] = "Unavailable / not recorded" if row.get("Latency_ms") is None else "Observed"
                payload.append(tuple(row.get(c) for c in fields))
            con.executemany(sql, payload)
            # Keep the SQL date and district summaries in step with accepted uploads.
            con.execute("DELETE FROM daily_summary")
            con.execute("""INSERT INTO daily_summary
                (Observation_Date, Record_Count, Mean_Download_Speed_Mbps,
                 Availability_Rate_pct, Digital_Access_Issue_Rate_pct)
                SELECT Observation_Date, COUNT(*), AVG(Download_Speed_Mbps),
                    100.0 * AVG(CASE WHEN Network_Available='Yes' THEN 1.0 WHEN Network_Available='No' THEN 0.0 END),
                    100.0 * AVG(CASE WHEN Digital_Access_Issue='Yes' THEN 1.0 WHEN Digital_Access_Issue='No' THEN 0.0 END)
                FROM connectivity_observations GROUP BY Observation_Date""")
            con.execute("DELETE FROM district_summary")
            con.execute("""INSERT INTO district_summary
                (District, Record_Count, Availability_Rate, Mean_Download_Speed_Mbps,
                 Mean_Upload_Speed_Mbps, Mean_Latency_ms, Mean_Packet_Loss_pct,
                 Mean_Outage_Duration_Min, Digital_Access_Issue_Rate,
                 Mean_Estimated_Unconnected_Households_per_record)
                SELECT District, COUNT(*),
                    100.0 * AVG(CASE WHEN Network_Available='Yes' THEN 1.0 WHEN Network_Available='No' THEN 0.0 END),
                    AVG(Download_Speed_Mbps), AVG(Upload_Speed_Mbps), AVG(Latency_ms),
                    AVG(Packet_Loss_pct), AVG(Outage_Duration_Min),
                    100.0 * AVG(CASE WHEN Digital_Access_Issue='Yes' THEN 1.0 WHEN Digital_Access_Issue='No' THEN 0.0 END),
                    AVG(Estimated_Unconnected_Households)
                FROM connectivity_observations GROUP BY District""")
            total = con.execute("SELECT COUNT(*) FROM connectivity_observations").fetchone()[0]
            con.commit()
        return jsonify({"inserted": len(payload), "total_rows": total, "mode": mode})
    except (sqlite3.Error, FileNotFoundError, KeyError) as exc:
        return jsonify({"error": str(exc)}), 503


@app.get("/api/export")
def export_csv():
    """Export the full SQLite table as a CSV file; frontend handles the active view export."""
    try:
        with connect() as con:
            result = con.execute("SELECT * FROM connectivity_observations ORDER BY Observation_Date, Record_ID").fetchall()
            if not result:
                return jsonify({"error": "No rows are stored."}), 404
            import csv
            from io import StringIO
            buf = StringIO()
            writer = csv.DictWriter(buf, fieldnames=result[0].keys())
            writer.writeheader()
            writer.writerows(dict(row) for row in result)
            from flask import Response
            return Response(buf.getvalue(), mimetype="text/csv", headers={"Content-Disposition": "attachment; filename=connectivity_history.csv"})
    except (sqlite3.Error, FileNotFoundError) as exc:
        return jsonify({"error": str(exc)}), 503


@app.get("/health")
def health():
    return jsonify({"status": "ok", "database": DB.exists()})


if __name__ == "__main__":
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", "5000")), debug=False)
