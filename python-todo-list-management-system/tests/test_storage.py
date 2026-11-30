"""
test_storage.py
Unit tests for persistent storage, backup, and CSV export functionality.
"""

import os
import tempfile
import unittest
from src.storage import load_tasks, save_tasks, create_backup, export_tasks_to_csv


class TestStorage(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = os.path.join(self.temp_dir.name, "tasks.json")
        self.backup_dir = os.path.join(self.temp_dir.name, "backups")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_empty_when_missing(self):
        tasks = load_tasks(self.data_file)
        self.assertEqual(tasks, [])

    def test_save_and_load_tasks(self):
        sample = [{"id": 1, "title": "Study Python", "status": "Pending"}]
        save_tasks(sample, self.data_file)
        loaded = load_tasks(self.data_file)
        self.assertEqual(loaded, sample)

    def test_corrupted_json_raises_value_error(self):
        with open(self.data_file, "w", encoding="utf-8") as f:
            f.write("{corrupted_json")
        with self.assertRaises(ValueError):
            load_tasks(self.data_file)

    def test_create_backup_and_csv_export(self):
        sample = [{
            "id": 1,
            "title": "Submit Lab File",
            "description": "CSE practical",
            "category": "Academic",
            "priority": "High",
            "due_date": "2026-12-05",
            "status": "Pending",
            "created_at": "2026-11-30 10:00:00",
            "completed_at": "",
        }]
        save_tasks(sample, self.data_file)
        backup_path = create_backup(self.data_file, self.backup_dir)
        self.assertTrue(os.path.exists(backup_path))

        csv_path = os.path.join(self.temp_dir.name, "export.csv")
        export_tasks_to_csv(sample, csv_path)
        self.assertTrue(os.path.exists(csv_path))


if __name__ == "__main__":
    unittest.main()
