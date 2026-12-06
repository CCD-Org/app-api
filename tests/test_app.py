import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import app  # noqa: E402


class AppTest(unittest.TestCase):
    def test_version(self):
        self.assertRegex(app.version(), r"^\d+\.\d+$")

    def test_get_status_ok(self):
        s = app.get_status()
        self.assertEqual((s["status"], s["degraded"]), ("ok", False))
        self.assertIn("database", s["dependencies"])

    def test_get_status_degraded(self):
        s = app.get_status({"database": "ok", "payments-gateway": "down"})
        self.assertEqual((s["status"], s["degraded"]), ("degraded", True))

    def test_get_status_checked_at(self):
        s = app.get_status()
        self.assertRegex(s["checkedAt"], r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+00:00$")
        self.assertIn("degraded", s)   # pola z 0.2 bez zmian - app-web 0.2 dalej dziala

    def test_notify(self):
        n = app.notify("email", "jan@example.com", "Faktura FV/1002")
        self.assertEqual((n["channel"], n["status"]), ("email", "queued"))
        self.assertRegex(n["id"], r"^N-[0-9a-f]{8}$")

    def test_notify_rejects_unknown_channel(self):
        with self.assertRaises(ValueError):
            app.notify("fax", "jan@example.com", "x")


    def test_get_status_reports_commerce_services(self):
        s = app.get_status()
        self.assertEqual((s["dependencies"]["orders"], s["dependencies"]["billing"]), ("ok", "ok"))
        self.assertTrue(app.get_status({"orders": "down"})["degraded"])


if __name__ == "__main__":
    unittest.main()
