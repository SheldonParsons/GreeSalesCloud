"""覆盖同号关联、空金额、弱网、跨周末计时及重复计划行的离线回归。"""

from copy import deepcopy
from datetime import date
import json
from pathlib import Path
import subprocess
import sys
import unittest

import make_fixtures
import overdue_clock
import smoke


HERE = Path(__file__).resolve().parent


class AssetChecks(unittest.TestCase):
    def setUp(self):
        self.config = smoke.load_json(HERE / "qa.example.json")
        self.responses = make_fixtures.replay()

    def verify(self, name):
        smoke.verify(name, self.config[name], self.responses[name])

    def test_known_objects(self):
        for name in self.responses:
            with self.subTest(name=name):
                self.verify(name)

    def test_success_code_with_sibling(self):
        self.responses["consult"]["body"]["data"]["technologyItem"]["code"] = "SIBLING-002"
        with self.assertRaisesRegex(smoke.Mismatch, "technologyItem.code"):
            self.verify("consult")

    def test_duplicate_material_row(self):
        rows = self.responses["material"]["body"]["data"]["reduceMaterials"]
        rows.append(deepcopy(rows[0]))
        with self.assertRaisesRegex(smoke.Mismatch, "reduceMaterials"):
            self.verify("material")

    def test_amount_and_null(self):
        row = self.responses["order"]["body"]["data"]["records"][1]
        row["totalAmount"] = "0.3000"
        self.verify("order")
        row["totalAmount"] = "0.30000000000000004"
        with self.assertRaisesRegex(smoke.Mismatch, "totalAmount"):
            self.verify("order")
        row["totalAmount"] = "0.30"
        row["actualPaymentAmount"] = "0.00"
        with self.assertRaisesRegex(smoke.Mismatch, "actualPaymentAmount"):
            self.verify("order")

    def test_missing_page_and_http_failure(self):
        self.responses["order"]["body"]["data"]["records"] = []
        with self.assertRaises(smoke.Blocked):
            self.verify("order")
        self.responses["consult"] = {"http_status": 404}
        with self.assertRaisesRegex(smoke.Blocked, "404"):
            self.verify("consult")

    def test_weekend_and_excluded_monday(self):
        start = overdue_clock.instant("2026-11-27T21:00:00+08:00")
        end = overdue_clock.instant("2026-11-29T16:39:00Z")
        self.assertEqual(overdue_clock.effective_seconds(start, end, set()), 13140)
        self.assertEqual(13140 - overdue_clock.LIMIT_SECONDS["intake"], 90)
        self.assertEqual(overdue_clock.effective_seconds(start, end, {date(2026, 11, 30)}), 10800)

    def test_inventory_snapshot(self):
        fixture = subprocess.check_output([sys.executable, HERE / "make_fixtures.py", "--emit", "stock"])
        base = json.loads(fixture)
        for change, exit_code in [("original", 0), ("duplicate", 1), ("incomplete", 2)]:
            with self.subTest(change=change):
                snapshot = deepcopy(base)
                if change == "duplicate":
                    snapshot["plans"].append(snapshot["plans"][0])
                if change == "incomplete":
                    snapshot["complete"] = False
                result = subprocess.run([sys.executable, HERE / "reconcile_stock.py", "-"],
                                        input=json.dumps(snapshot), text=True, capture_output=True)
                self.assertEqual(result.returncode, exit_code, result.stderr)
                if change == "original":
                    self.assertIn("计算已排未完=5", result.stdout)


if __name__ == "__main__":
    unittest.main()
