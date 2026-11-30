"""
validation.py
Module responsible for input validation, sanitization, and domain rules
in the To-Do List Management System.
Author: Ayush (GitHub: ayushpandey157668)
"""

from datetime import datetime
from typing import Tuple

VALID_PRIORITIES = ("Low", "Medium", "High")
VALID_CATEGORIES = ("Academic", "Personal", "Work", "Coding", "General")
VALID_STATUSES = ("Pending", "Completed")
DATE_FORMAT = "%Y-%m-%d"


def validate_non_empty_text(text: str, field_name: str = "Title", max_length: int = 120) -> str:
    """Validate that a text string is non-empty after stripping whitespace."""
    if not isinstance(text, str):
        raise ValueError(f"{field_name} must be a text string.")
    cleaned = text.strip()
    if not cleaned:
        raise ValueError(f"{field_name} cannot be empty.")
    if len(cleaned) > max_length:
        raise ValueError(f"{field_name} cannot exceed {max_length} characters.")
    return cleaned


def validate_priority(priority: str) -> str:
    """Normalize and validate task priority (Low, Medium, High)."""
    if not isinstance(priority, str) or not priority.strip():
        return "Medium"
    normalized = priority.strip().capitalize()
    if normalized not in VALID_PRIORITIES:
        raise ValueError(
            f"Invalid priority '{priority}'. Choose from: {', '.join(VALID_PRIORITIES)}."
        )
    return normalized


def validate_category(category: str) -> str:
    """Normalize and validate task category."""
    if not isinstance(category, str) or not category.strip():
        return "General"
    normalized = category.strip().title()
    if normalized not in VALID_CATEGORIES:
        # Allow custom categories up to 30 chars if alphanumeric/spaces
        if len(normalized) <= 30 and all(ch.isalnum() or ch in (" ", "-", "_") for ch in normalized):
            return normalized
        raise ValueError(
            f"Invalid category '{category}'. Recommended: {', '.join(VALID_CATEGORIES)}."
        )
    return normalized


def validate_due_date(date_str: str) -> str:
    """
    Validate due date string in YYYY-MM-DD format.
    Empty string is permitted (represents no due date).
    """
    if not isinstance(date_str, str):
        raise ValueError("Due date must be a string.")
    cleaned = date_str.strip()
    if not cleaned:
        return ""
    try:
        datetime.strptime(cleaned, DATE_FORMAT)
    except ValueError as exc:
        raise ValueError(
            f"Invalid date '{date_str}'. Expected format: YYYY-MM-DD (e.g., 2026-12-15)."
        ) from exc
    return cleaned


def validate_task_id(raw_id: str) -> int:
    """Convert and validate that a task ID is a positive integer."""
    try:
        task_id = int(str(raw_id).strip())
    except (ValueError, TypeError) as exc:
        raise ValueError("Task ID must be a valid positive number.") from exc
    if task_id <= 0:
        raise ValueError("Task ID must be greater than zero.")
    return task_id


def is_task_overdue(due_date_str: str, status: str, reference_date: datetime = None) -> bool:
    """Determine if a pending task's due date has passed."""
    if status == "Completed" or not due_date_str:
        return False
    try:
        due_dt = datetime.strptime(due_date_str, DATE_FORMAT).date()
    except ValueError:
        return False
    today = (reference_date or datetime.now()).date()
    return due_dt < today
