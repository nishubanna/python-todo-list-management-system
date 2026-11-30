"""
statistics.py
Module responsible for computing task metrics, completion rates,
overdue counts, and priority/category breakdowns.
Author: Abhigyan Singh (GitHub: abhigyaans99-afk)
"""

from typing import List, Dict, Any
from src.validation import is_task_overdue


def calculate_statistics(tasks: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Compute comprehensive summary metrics for a list of tasks."""
    total = len(tasks)
    completed = sum(1 for t in tasks if t.get("status") == "Completed")
    pending = total - completed
    overdue = sum(
        1 for t in tasks
        if is_task_overdue(t.get("due_date", ""), t.get("status", "Pending"))
    )
    completion_rate = round((completed / total) * 100, 2) if total > 0 else 0.0

    priority_breakdown = {"High": 0, "Medium": 0, "Low": 0}
    category_breakdown: Dict[str, int] = {}

    for task in tasks:
        prio = task.get("priority", "Medium")
        if prio in priority_breakdown:
            priority_breakdown[prio] += 1
        else:
            priority_breakdown[prio] = 1

        cat = task.get("category", "General")
        category_breakdown[cat] = category_breakdown.get(cat, 0) + 1

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": pending,
        "overdue_tasks": overdue,
        "completion_percentage": completion_rate,
        "priority_breakdown": priority_breakdown,
        "category_breakdown": category_breakdown,
    }
