# Task Tracker CLI using Pyhton

## Overview
This is a simple command-line based Task Tracker application built using Python.  
The application allows users to add tasks, view all tasks, mark tasks as completed, and delete tasks.  
All tasks are stored locally in a JSON file so that data is not lost after closing the program.



## Features Implemented
- Add a task with title and optional description.
- View all tasks with status (Pending / Completed)
- Mark a task as completed using task ID.
- Delete a task using task ID.
- Persistent storage using a local JSON file.


## Project Structure
task_tracker/
├──1 main.py # CLI entry point
├──2 task_manager.py # Task operations logic
├──3 storage.py # JSON read/write functions
├──4 tasks.json # Task data storage
└──5 README.md


## How to Run the Project
1. Make sure Python 3 is installed on your system
2. Open terminal inside the project folder
3. Run the following command:

```bash
python main.py

## Example Usage

- Select option 1 to add a new task  
- Select option 2 to view all existing tasks  
- Select option 3 to mark a task as completed  
- Select option 4 to delete a task  
- Select option 5 to exit the application  


## Challenges Faced

- Handling the JSON file when it is empty or missing  
- Maintaining unique task IDs after deleting tasks  
- Understanding how to separate logic into multiple Python files  


## Future Improvements

- Add due date support for tasks  
- Sort tasks based on due date  
- Improve input validation and error handling  

Author
Vedanshi Mankad
"# task-tracker-cli" 
