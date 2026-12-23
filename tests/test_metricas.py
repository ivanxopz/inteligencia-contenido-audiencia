import csv
import importlib.util
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

script = Path(__file__).resolve().parents[1] / "inteligencia-contenido-audiencia" / "scripts" / "analizar_metricas.py"
spec = importlib.util.spec_from_file_location("metricas", script)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class MetricTests(unittest.TestCase):
    def test_snapshots_and_cohorts(self):
        t = datetime(2026, 1, 1, tzinfo=timezone.utc)
        rows = []
        for idx, views in enumerate([100, 100, 200, 300, 400, 1000]):
            row = {"platform": "tiktok", "account": "example", "post_id": str(idx), "format": "educativo",
                   "published_at": t.isoformat(), "observed_at": (t+timedelta(hours=24)).isoformat(),
                   "duration_s": 45, "views": views, "likes": 10, "comments": "", "shares": 2, "saves": 0,
                   "avg_watch_s": 54, "completion_rate": 0.3, "reach": "", "followers_gained": 1}
            rows.append(row)
        rows += [dict(rows[-1], observed_at=(t+timedelta(hours=25)).isoformat(), views=1400),
                 dict(rows[-1], post_id="other", account="another", views=100000),
                 dict(rows[-1], post_id="old", observed_at=(t+timedelta(hours=73)).isoformat(), views=90000),
                 dict(rows[-1], post_id="zero", format="drama", views=0)]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/"synthetic.csv"
            with path.open("w", encoding="utf-8", newline="") as output:
                writer = csv.DictWriter(output, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
            report = module.analyze(module.load(path))
        self.assertEqual(report["selected_posts"], 8)
        best = next(p for p in report["posts"] if p["post_id"] == "5")
        self.assertEqual(best["views"], 1000)
        self.assertEqual(best["baseline_median_views"], 200)
        self.assertEqual(best["views_factor"], 5)
        self.assertEqual(best["mean_watch_pct"], 120)
        self.assertEqual(best["saves_per_100_views"], 0)
        self.assertIsNone(best["interactions_per_100_views"])
        self.assertEqual(best["shares_per_100_views"], 0.2)
        self.assertIsNone(next(p for p in report["posts"] if p["post_id"]=="zero")["likes_per_100_views"])
    def test_bad_rate_and_negative(self):
        self.assertRaises(ValueError, module.number, "-1", "views", True)
        self.assertRaises(ValueError, module.stamp, "2026-01-01T01:00:00", "published_at")
        self.assertIsNone(module.ratio(4, 0))
        self.assertEqual(module.ratio(0, 4), 0)
        self.assertIsNone(module.ratio(None, 4))

if __name__ == "__main__":
    unittest.main()
