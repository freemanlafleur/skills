"""Synthetic quota fixtures. Never read the operator's provider caches."""

from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import runpy
import tempfile
import unittest


report = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                            "t3-code/crew/scripts/usage.py"))["report"]
NOW = datetime(2026, 6, 1, tzinfo=timezone.utc)


class CapacityTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.directory = Path(tmp.name)

    def record(self, provider, windows, checked=NOW, **config):
        payload = {
            "instanceId": provider,
            "private": "must never be printed",
            "usageLimits": {"checkedAt": checked.isoformat(), "windows": windows},
            **config,
        }
        (self.directory / (provider + ".json")).write_text(json.dumps(payload))

    def test_rank_by_tightest_limit_and_filter(self):
        self.record("codex", [{"id": "primary", "usedPercent": 1},
                              {"id": "secondary", "usedPercent": 90}])
        self.record("antigravity", [{"id": "gemini-weekly", "usedPercent": 14},
                                    {"id": "other-family", "usedPercent": 100}])
        self.record("claudeAgent", [{"id": "five_hour_opus", "usedPercent": 100}])
        rows = report(self.directory, NOW)
        self.assertEqual([(r["providerInstanceId"], r["status"], r["tightestPct"]) for r in rows],
                         [("antigravity", "eligible", 86), ("codex", "reserve", 10),
                          ("claudeAgent", "exhausted", 0)])
        self.assertNotIn("must never be printed", json.dumps(rows))
        self.assertNotIn("other-family", json.dumps(rows))

    def test_stale_and_reset(self):
        self.record("codex", [{"id": "primary", "usedPercent": 1}],
                    checked=NOW - timedelta(minutes=16))
        self.record("antigravity", [{"id": "gemini-5h", "usedPercent": 1,
                                     "resetsAt": NOW.isoformat()}])
        self.record("claudeAgent", [{"id": "seven_day", "usedPercent": 1}],
                    checked=NOW + timedelta(minutes=2))
        self.assertTrue(all(row["status"] == "unknown" for row in report(self.directory, NOW)))

    def test_missing_malformed_and_disabled(self):
        self.record("codex", [], enabled=False)
        (self.directory / "antigravity.json").write_text("{")
        statuses = {r["providerInstanceId"]: r["status"] for r in report(self.directory, NOW)}
        self.assertEqual(statuses, {"codex": "unavailable", "antigravity": "unknown",
                                    "claudeAgent": "unknown"})
