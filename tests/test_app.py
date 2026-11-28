import shutil
import tempfile
import unittest
from pathlib import Path

import app as dashboard


class DashboardApiTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_db = dashboard.DB
        self.test_db = Path(self.temp_dir.name) / "connectivity_test.db"
        shutil.copy2(self.original_db, self.test_db)
        dashboard.DB = self.test_db
        self.client = dashboard.app.test_client()

    def tearDown(self):
        dashboard.DB = self.original_db
        self.temp_dir.cleanup()

    def test_dashboard_assets_and_downloads(self):
        routes = ("/", "/styles.css", "/app.js", "/data/cleaned_dataset.csv",
                  "/data/telangana_districts.geojson",
                  "/The_Hidden_Internet_Connectivity_Gap_Analysis.ipynb",
                  "/pages/", "/pages/district-map.html", "/pages/connectivity.html",
                  "/pages/performance.html", "/pages/regional-gaps.html",
                  "/pages/history.html", "/pages.css", "/pages.js",
                  "/pages/snapshots/connectivity_snapshot_2026_10_02.csv")
        for route in routes:
            with self.subTest(route=route):
                response = self.client.get(route)
                self.assertEqual(response.status_code, 200)
                response.close()

    def test_read_history_export_and_health(self):
        data = self.client.get("/api/data")
        self.assertEqual(data.status_code, 200)
        self.assertEqual(data.get_json()["count"], 120)
        self.assertEqual(len(self.client.get("/api/history").get_json()), 5)
        exported = self.client.get("/api/export")
        self.assertEqual(exported.status_code, 200)
        self.assertEqual(exported.mimetype, "text/csv")
        self.assertIn(b"Record_ID", exported.data)
        self.assertEqual(self.client.get("/health").get_json()["database"], True)

    def test_malformed_uploads_are_rejected(self):
        cases = [
            ({}, 400),
            ({"mode": "invalid", "records": [{"Record_ID": 1}]}, 400),
            ({"records": [{"Record_ID": 1}]}, 400),
            ({"records": [None]}, 400),
        ]
        for body, expected_status in cases:
            with self.subTest(body=body):
                response = self.client.post("/api/upload", json=body)
                self.assertEqual(response.status_code, expected_status)

    def test_append_and_replace_are_persisted_in_isolated_database(self):
        rows = self.client.get("/api/data").get_json()["records"]
        record = rows[0].copy()
        record["Record_ID"] = "API-TEST-APPEND"
        appended = self.client.post("/api/upload", json={"mode": "append", "records": [record]})
        self.assertEqual(appended.status_code, 200, appended.get_json())
        self.assertEqual(appended.get_json()["total_rows"], 121)
        replaced = self.client.post("/api/upload", json={"mode": "replace", "records": [record]})
        self.assertEqual(replaced.status_code, 200, replaced.get_json())
        self.assertEqual(replaced.get_json()["total_rows"], 1)
        production_db = Path(__file__).resolve().parents[1] / "database" / "connectivity_history.db"
        self.assertNotEqual(dashboard.DB, production_db)


if __name__ == "__main__":
    unittest.main()
