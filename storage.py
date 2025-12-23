import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    #reads tasks from json file.
    #returns a list of tasks.

    if not os.path.exists(FILE_NAME):
        return []
    
    with open (FILE_NAME, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def save_tasks(tasks):
    #writes the task list to the JSON file.

    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)
    
    
