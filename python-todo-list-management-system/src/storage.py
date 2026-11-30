"""
storage.py
Module responsible for persistent JSON storage, backup, and CSV export
of tasks in the To-Do List Management System.
Author: Abhigyan Singh (GitHub: abhigyaans99-afk)
"""

import json
import os
import shutil
import csv
from datetime import datetime
from typing import List, Dict, Any

DEFAULT_DATA_FILE = os.path.join("data", "tasks.json")
DEFAULT_BACKUP_DIR = os.path.join("data", "backups")


def ensure_storage_directories(file_path: str = DEFAULT_DATA_FILE) -> None:
    """Create parent directories for the storage file if they do not exist."""
    parent = os.path.dirname(file_path)
    if parent:
        os.makedirs(parent, exist_ok=True)


def load_tasks(file_path: str = DEFAULT_DATA_FILE) -> List[Dict[str, Any]]:
    """
    Load tasks from a JSON file.
    Returns an empty list if the file does not exist or is empty.
    Raises ValueError if the JSON structure is corrupted.
    """
    ensure_storage_directories(file_path)
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read().strip()
            if not content:
                return []
            data = json.loads(content)
            if not isinstance(data, list):
                raise ValueError("Corrupted storage format: expected a list of tasks.")
            return data
    except json.JSONDecodeError as exc:
        raise ValueError(f"Failed to parse JSON task file: {exc}") from exc
    except OSError as exc:
        raise IOError(f"Unable to read task file '{file_path}': {exc}") from exc


def save_tasks(tasks: List[Dict[str, Any]], file_path: str = DEFAULT_DATA_FILE) -> None:
    """Save the list of task dictionaries permanently to a JSON file."""
    ensure_storage_directories(file_path)
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4, ensure_ascii=False)
    except OSError as exc:
        raise IOError(f"Unable to write tasks to '{file_path}': {exc}") from exc


def create_backup(
    file_path: str = DEFAULT_DATA_FILE,
    backup_dir: str = DEFAULT_BACKUP_DIR
) -> str:
    """
    Create a timestamped backup copy of the current tasks JSON file.
    Returns the path to the created backup file.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError("No task data file found to back up.")

    os.makedirs(backup_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_filename = f"tasks_backup_{timestamp}.json"
    backup_path = os.path.join(backup_dir, backup_filename)
    shutil.copy2(file_path, backup_path)
    return backup_path


def export_tasks_to_csv(tasks: List[Dict[str, Any]], export_path: str) -> str:
    """
    Export tasks to a CSV file for external spreadsheet viewing.
    Returns the output file path.
    """
    parent = os.path.dirname(export_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    fieldnames = [
        "id",
        "title",
        "description",
        "category",
        "priority",
        "due_date",
        "status",
        "created_at",
        "completed_at",
    ]
    try:
        with open(export_path, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            for task in tasks:
                writer.writerow(task)
        return export_path
    except OSError as exc:
        raise IOError(f"Failed to export tasks to CSV '{export_path}': {exc}") from exc
