"""
task_manager.py
Core business logic for managing tasks: CRUD operations, status updates,
searching, filtering, and sorting.
Lead Author: Nishant Singh (GitHub: nishubanna)
Contributors: Ayush (GitHub: ayushpandey157668)
"""

from datetime import datetime
from typing import List, Dict, Any, Optional
from src.validation import (
    validate_non_empty_text,
    validate_priority,
    validate_category,
    validate_due_date,
    is_task_overdue,
)
from src.storage import load_tasks, save_tasks, DEFAULT_DATA_FILE

PRIORITY_WEIGHT = {"High": 1, "Medium": 2, "Low": 3}


class TaskManager:
    """Manages an in-memory collection of tasks backed by persistent JSON storage."""

    def __init__(self, storage_path: str = DEFAULT_DATA_FILE) -> None:
        self.storage_path = storage_path
        self.tasks: List[Dict[str, Any]] = load_tasks(self.storage_path)

    def _generate_next_id(self) -> int:
        """Generate a unique monotonically increasing integer ID."""
        if not self.tasks:
            return 1
        return max(task.get("id", 0) for task in self.tasks) + 1

    def _persist(self) -> None:
        """Write current tasks list to persistent storage."""
        save_tasks(self.tasks, self.storage_path)

    def add_task(
        self,
        title: str,
        description: str = "",
        category: str = "General",
        priority: str = "Medium",
        due_date: str = "",
    ) -> Dict[str, Any]:
        """Validate inputs, create a new task dictionary, save it, and return it."""
        clean_title = validate_non_empty_text(title, field_name="Task title", max_length=120)
        clean_desc = description.strip() if isinstance(description, str) else ""
        if len(clean_desc) > 500:
            raise ValueError("Description cannot exceed 500 characters.")
        clean_category = validate_category(category)
        clean_priority = validate_priority(priority)
        clean_due_date = validate_due_date(due_date)

        new_task: Dict[str, Any] = {
            "id": self._generate_next_id(),
            "title": clean_title,
            "description": clean_desc,
            "category": clean_category,
            "priority": clean_priority,
            "due_date": clean_due_date,
            "status": "Pending",
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "completed_at": "",
        }
        self.tasks.append(new_task)
        self._persist()
        return new_task

    def get_all_tasks(self) -> List[Dict[str, Any]]:
        """Return all tasks."""
        return list(self.tasks)

    def get_task_by_id(self, task_id: int) -> Optional[Dict[str, Any]]:
        """Retrieve a single task by its integer ID, or None if not found."""
        for task in self.tasks:
            if task.get("id") == task_id:
                return task
        return None

    def edit_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        category: Optional[str] = None,
        priority: Optional[str] = None,
        due_date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Update specified fields of an existing task and persist changes."""
        task = self.get_task_by_id(task_id)
        if task is None:
            raise KeyError(f"Task with ID {task_id} was not found.")

        if title is not None and title.strip() != "":
            task["title"] = validate_non_empty_text(title, field_name="Task title", max_length=120)
        if description is not None:
            clean_desc = description.strip()
            if len(clean_desc) > 500:
                raise ValueError("Description cannot exceed 500 characters.")
            task["description"] = clean_desc
        if category is not None and category.strip() != "":
            task["category"] = validate_category(category)
        if priority is not None and priority.strip() != "":
            task["priority"] = validate_priority(priority)
        if due_date is not None:
            task["due_date"] = validate_due_date(due_date)

        self._persist()
        return task

    def mark_completed(self, task_id: int) -> Dict[str, Any]:
        """Mark an existing task as Completed with a completion timestamp."""
        task = self.get_task_by_id(task_id)
        if task is None:
            raise KeyError(f"Task with ID {task_id} was not found.")
        if task["status"] == "Completed":
            return task

        task["status"] = "Completed"
        task["completed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._persist()
        return task

    def delete_task(self, task_id: int) -> Dict[str, Any]:
        """Remove a task by its ID and save the updated list."""
        task = self.get_task_by_id(task_id)
        if task is None:
            raise KeyError(f"Task with ID {task_id} was not found.")
        self.tasks.remove(task)
        self._persist()
        return task

    def get_pending_tasks(self) -> List[Dict[str, Any]]:
        """Return all tasks whose status is Pending."""
        return [t for t in self.tasks if t.get("status") == "Pending"]

    def get_completed_tasks(self) -> List[Dict[str, Any]]:
        """Return all tasks whose status is Completed."""
        return [t for t in self.tasks if t.get("status") == "Completed"]

    def get_overdue_tasks(self) -> List[Dict[str, Any]]:
        """Return all pending tasks past their due date."""
        return [
            t for t in self.tasks
            if is_task_overdue(t.get("due_date", ""), t.get("status", "Pending"))
        ]

    def search_tasks(self, keyword: str) -> List[Dict[str, Any]]:
        """Case-insensitive keyword search across task title, description, and category."""
        clean_kw = validate_non_empty_text(keyword, field_name="Search keyword", max_length=100).lower()
        return [
            t for t in self.tasks
            if clean_kw in t.get("title", "").lower()
            or clean_kw in t.get("description", "").lower()
            or clean_kw in t.get("category", "").lower()
        ]

    def filter_tasks(
        self,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        category: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """Filter tasks by status, priority, and/or category."""
        results = list(self.tasks)
        if status:
            norm_status = status.strip().capitalize()
            results = [t for t in results if t.get("status") == norm_status]
        if priority:
            norm_prio = validate_priority(priority)
            results = [t for t in results if t.get("priority") == norm_prio]
        if category:
            norm_cat = category.strip().lower()
            results = [t for t in results if t.get("category", "").lower() == norm_cat]
        return results

    def sort_tasks(self, by: str = "priority") -> List[Dict[str, Any]]:
        """
        Return tasks sorted by 'priority' (High -> Medium -> Low),
        'due_date' (earliest first, blanks last), or 'id'.
        """
        mode = by.strip().lower()
        if mode == "priority":
            return sorted(
                self.tasks,
                key=lambda t: (PRIORITY_WEIGHT.get(t.get("priority", "Medium"), 2), t.get("id", 0)),
            )
        if mode == "due_date":
            return sorted(
                self.tasks,
                key=lambda t: (t.get("due_date") == "", t.get("due_date") or "9999-12-31", t.get("id", 0)),
            )
        if mode == "id":
            return sorted(self.tasks, key=lambda t: t.get("id", 0))
        raise ValueError("Invalid sort criterion. Choose 'priority', 'due_date', or 'id'.")
