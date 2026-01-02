# Quickstart Guide: In-Memory Console-Based Todo Application (Phase I)

## Prerequisites
- Python 3.13+ installed on your system
- Basic command line/terminal knowledge

## Setup
1. Ensure Python 3.13+ is installed: `python --version` or `python3 --version`
2. Clone or download the repository
3. Navigate to the project directory

## Running the Application
1. Execute the application: `python todo_app.py`
2. The console application will start and display a menu of available options
3. Follow the on-screen prompts to interact with your tasks

## Basic Usage
1. **Add a Task**: Select option 1, enter the task title and optional description
2. **View Tasks**: Select option 2 to see all your tasks with their status
3. **Update Task**: Select option 3, enter the task ID and new details
4. **Mark Complete**: Select option 4, enter the task ID to mark as complete
5. **Delete Task**: Select option 5, enter the task ID to remove the task
6. **Exit**: Select option 6 to quit the application

## Example Workflow
```
Welcome to the Todo Application!
1. Add Task
2. View Tasks
3. Update Task
4. Mark Task Complete
5. Delete Task
6. Exit
Choose an option: 1
Enter task title: Buy groceries
Enter task description (optional): Get milk, bread, and eggs
Task added successfully with ID: 1

Choose an option: 2
ID: 1 | Title: Buy groceries | Status: Pending | Description: Get milk, bread, and eggs

Choose an option: 4
Enter task ID to mark complete: 1
Task marked as complete successfully!
```

## Troubleshooting
- If you get a "command not found" error, try using `python3` instead of `python`
- Ensure you're in the correct directory where `todo_app.py` is located
- If the application crashes, restart it - remember that data is not persisted between runs