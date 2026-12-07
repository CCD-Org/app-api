import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import config  # noqa: E402


class ConfigTest(unittest.TestCase):
    def test_parse_dependencies_dedup(self):
        self.assertEqual(config.parse_dependencies({"dependencies": ["database", "orders", "database"]}), ["database", "orders"])

    def test_parse_dependencies_rejects_bad_entries(self):
        with self.assertRaises(ValueError):
            config.parse_dependencies({"dependencies": ["database", 5]})


if __name__ == "__main__":
    unittest.main()
