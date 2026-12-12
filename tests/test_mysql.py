"""Opt-in integration tests using a temporary MySQL database and CSV."""

import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from uuid import uuid4

import pymysql

from src import storage
from src.analyzer import detect_price_drops


@unittest.skipUnless(os.getenv("RUN_MYSQL_TESTS") == "1", "Set RUN_MYSQL_TESTS=1 to run")
class StorageTests(unittest.TestCase):
    def setUp(self):
        # Never write to the application's configured database or output file.
        name = "price_intel_test_" + uuid4().hex
        admin = pymysql.connect(**storage.MYSQL_CONFIG)
        self.addCleanup(admin.close)
        with admin.cursor() as cursor:
            cursor.execute(f"CREATE DATABASE `{name}`")
        self.addCleanup(admin.query, f"DROP DATABASE `{name}`")
        folder = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.object(storage, "MYSQL_DATABASE", name))
        self.enterContext(patch.object(storage, "OUTPUT_CSV", Path(folder) / "data/output.csv"))
        storage.init_db()

    def test_history_and_export(self):
        storage.init_db()
        history = storage.export_csv()
        self.assertTrue(storage.OUTPUT_CSV.is_file())
        self.assertEqual(sorted(history.id), list(range(1, 41)))
        self.assertEqual(history.url.nunique(), 5)
        self.assertEqual(list(history.columns), [
            "id", "url", "title", "price", "rating", "availability", "scraped_at"
        ])

    def test_price_drop_and_failed_scrape(self):
        item = dict(url="https://example.org/Book?q=50%25", title="Reader's 📚",
                    price=12.50, rating=4, availability="In stock")
        self.assertIsNone(storage.get_previous_price(item["url"]))
        storage.save_results([item])
        self.assertEqual(storage.get_previous_price(item["url"]), 12.50)
        storage.save_results([dict(item, price=10.00), dict(item, price=None)])
        alerts = detect_price_drops([dict(item, price=7.50)])
        self.assertEqual(alerts[0]["old_price"], 10.00)
        self.assertEqual(alerts[0]["drop_pct"], 25.0)
        self.assertIsNone(storage.get_previous_price(item["url"].lower()))
        storage.init_db()
        history = storage.export_csv()
        self.assertEqual(len(history), 43)
        self.assertEqual(history.loc[history.id == 41, "title"].item(), item["title"])

    def test_invalid_batch_does_not_commit(self):
        item = dict(url="https://example.org/new", title="Book",
                    price=11.50, rating=None, availability="Unknown")
        with self.assertRaises(pymysql.IntegrityError):
            storage.save_results([item, dict(item, url=None)])
        self.assertIsNone(storage.get_previous_price(item["url"]))
