"""
test_task_manager.py
Comprehensive unit and integration tests for TaskManager, validation, and statistics.
"""

import os
import tempfile
import unittest
from src.task_manager import TaskManager
from src.statistics import calculate_statistics
from src.validation import validate_task_id


class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = os.path.join(self.temp_dir.name, "tasks.json")
        self.manager = TaskManager(storage_path=self.data_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_and_view_tasks(self):
        t1 = self.manager.add_task("Complete Python Project", "CLI app", "Coding", "High", "2026-12-10")
        self.assertEqual(t1["id"], 1)
        self.assertEqual(t1["priority"], "High")
        self.assertEqual(len(self.manager.get_all_tasks()), 1)

    def test_edit_task(self):
        t1 = self.manager.add_task("Initial Title")
        updated = self.manager.edit_task(t1["id"], title="Updated Title", priority="High")
        self.assertEqual(updated["title"], "Updated Title")
        self.assertEqual(updated["priority"], "High")

    def test_mark_completed_and_filter(self):
        t1 = self.manager.add_task("Task 1", category="Academic", priority="Low")
        t2 = self.manager.add_task("Task 2", category="Work", priority="High")
        self.manager.mark_completed(t1["id"])
        self.assertEqual(len(self.manager.get_completed_tasks()), 1)
        self.assertEqual(len(self.manager.get_pending_tasks()), 1)
        self.assertEqual(len(self.manager.filter_tasks(priority="High")), 1)

    def test_delete_task(self):
        t1 = self.manager.add_task("Delete Me")
        self.manager.delete_task(t1["id"])
        self.assertEqual(len(self.manager.get_all_tasks()), 0)
        with self.assertRaises(KeyError):
            self.manager.delete_task(999)

    def test_search_and_sort(self):
        self.manager.add_task("Prepare Viva", "Read notes", "Academic", "Low", "2026-12-15")
        self.manager.add_task("Fix GitHub Repo", "Push code", "Coding", "High", "2026-12-01")
        found = self.manager.search_tasks("github")
        self.assertEqual(len(found), 1)
        sorted_prio = self.manager.sort_tasks("priority")
        self.assertEqual(sorted_prio[0]["priority"], "High")
        sorted_date = self.manager.sort_tasks("due_date")
        self.assertEqual(sorted_date[0]["due_date"], "2026-12-01")

    def test_overdue_and_statistics(self):
        self.manager.add_task("Past Task", due_date="2020-01-01", priority="High")
        t2 = self.manager.add_task("Done Task", due_date="2026-12-20", priority="Medium")
        self.manager.mark_completed(t2["id"])
        self.assertEqual(len(self.manager.get_overdue_tasks()), 1)
        stats = calculate_statistics(self.manager.get_all_tasks())
        self.assertEqual(stats["total_tasks"], 2)
        self.assertEqual(stats["completed_tasks"], 1)
        self.assertEqual(stats["overdue_tasks"], 1)
        self.assertEqual(stats["completion_percentage"], 50.0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")
        with self.assertRaises(ValueError):
            self.manager.add_task("Bad Priority", priority="Urgent")
        with self.assertRaises(ValueError):
            self.manager.add_task("Bad Date", due_date="31-12-2026")
        with self.assertRaises(ValueError):
            validate_task_id("abc")


if __name__ == "__main__":
    unittest.main()
