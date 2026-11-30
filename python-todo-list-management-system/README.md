# Python-Based To-Do List Management System

A modular, persistent, command-line **To-Do List Management System** developed in Python as a First-Year B.Tech Computer Science & Engineering (CSE) academic project.

---

## 1. Project Overview
The **Python-Based To-Do List Management System** helps students and everyday users organize tasks, assign priorities, track deadlines, detect overdue items, and evaluate productivity metrics through a clean terminal interface backed by permanent JSON storage.

## 2. Problem Statement
Students frequently juggle lab assignments, project deadlines, exam preparation, and personal errands across scattered paper notes or unorganized text files. Without priority sorting, deadline tracking, or completion analytics, important tasks are easily overlooked.

## 3. Objectives
- Provide a reliable, easy-to-use Python CLI application for daily task management.
- Implement full **CRUD** (Create, Read, Update, Delete) operations with permanent JSON persistence.
- Support task categorization, priority levels (`High`, `Medium`, `Low`), and `YYYY-MM-DD` due dates.
- Automatically flag overdue pending tasks and generate completion rate statistics.
- Apply modular software engineering, exception handling, unit testing, and Git/GitHub collaboration workflows.

## 4. Key Features
1. **Add a New Task** with title, description, category, priority, and due date.
2. **View Tasks** across dedicated views: All Tasks, Pending Tasks, Completed Tasks, and Overdue Tasks.
3. **Edit Existing Tasks** selectively (keep unchanged fields blank).
4. **Mark Tasks as Completed** with automatic completion timestamps.
5. **Delete Tasks** with interactive confirmation prompt.
6. **Keyword Search** across task titles, descriptions, and categories (case-insensitive).
7. **Multi-Criteria Filtering** by status, priority, and category.
8. **Task Sorting** by priority weight (`High -> Medium -> Low`), due date, or task ID.
9. **Task Analytics & Statistics** showing total, completed, pending, overdue counts, completion percentage, and breakdowns.
10. **Data Backup & CSV Export** creating timestamped JSON backups and spreadsheet-compatible CSV exports.
11. **Input Validation & Exception Handling** protecting against empty titles, malformed dates, invalid IDs, and corrupted JSON files.

## 5. Technologies Used
- **Language:** Python 3.9+
- **Standard Libraries:** `json`, `os`, `shutil`, `csv`, `datetime`, `typing`, `unittest`
- **Version Control:** Git & GitHub
- **Testing Framework:** Python `unittest`

## 6. Project Structure
```text
python-todo-list-management-system/
├── README.md
├── main.py
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── task_manager.py
│   ├── storage.py
│   ├── validation.py
│   └── statistics.py
├── tests/
│   ├── test_task_manager.py
│   └── test_storage.py
├── docs/
│   ├── architecture_diagram.png
│   ├── flowchart_diagram.png
│   ├── usecase_dfd_diagram.png
│   └── screenshots/
│       ├── 01_main_menu_and_add_task.png
│       ├── 02_view_all_tasks.png
│       └── 03_statistics_and_backup.png
└── assets/
```

## 7. Installation & How to Run
1. **Clone the repository:**
   ```bash
   git clone https://github.com/nishubanna/python-todo-list-management-system.git
   cd python-todo-list-management-system
   ```
2. **Verify Python installation (Python 3.9 or higher):**
   ```bash
   python3 --version
   ```
3. **Install dependencies (none required beyond Python Standard Library):**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the application:**
   ```bash
   python3 main.py
   ```
5. **Run the automated unit test suite:**
   ```bash
   python3 -m unittest discover -s tests -v
   ```

## 8. Usage & Example Output
Upon launching `python3 main.py`, select options `1` through `13` from the interactive menu:
```text
=== TASK ANALYTICS & STATISTICS ===
Total Tasks          : 4
Completed Tasks      : 1
Pending Tasks        : 3
Overdue Tasks        : 1
Completion Rate      : 25.0%
Priority Breakdown   : {'High': 2, 'Medium': 1, 'Low': 1}
Category Breakdown   : {'Academic': 3, 'Coding': 1}
```

## 9. Screenshots
- `docs/screenshots/01_main_menu_and_add_task.png` — Interactive menu & task creation
- `docs/screenshots/02_view_all_tasks.png` — Formatted task table with `[OVERDUE]` detection
- `docs/screenshots/03_statistics_and_backup.png` — Analytics dashboard, JSON backup & CSV export

## 10. Team Members & Contributions
| Member Name | Role | Enrollment No. | GitHub Username | Assigned Modules |
| :--- | :--- | :--- | :--- | :--- |
| **Nishant Singh** | Team Leader | `S26CSEU2010` | `@nishubanna` | Architecture, `main.py`, `src/task_manager.py` (core CRUD & integration), GitHub management |
| **Ayush** | Developer | — | `@ayushpandey157668` | `src/validation.py`, search/filter/sort logic in `src/task_manager.py`, functional testing |
| **Abhigyan Singh** | Developer | — | `@abhigyaans99-afk` | `src/storage.py` (JSON persistence, backups, CSV export), `src/statistics.py`, UI tables & docs |

## 11. GitHub Branching Workflow
- `main` — Production-ready, tested release branch
- `development` — Integration branch for merging team features
- `feature/nishant-core-system` — Core task architecture & CLI controller
- `feature/ayush-task-management` — Input validation, search, filter & sort
- `feature/abhigyan-data-management` — JSON storage, backups, CSV export & statistics

## 12. Future Improvements
- Optional desktop GUI built with `tkinter`
- Recurring tasks and automated desktop reminders
- Multi-user profile support with password-protected workspaces
