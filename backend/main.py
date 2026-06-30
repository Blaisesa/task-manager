from fastapi import FastAPI
from schemas import Task


app = FastAPI()

# In-memory storage for tasks
"""
We moved the tasks list to the backend/schemas.py file to separate the
data model from the application logic. This allows for better
organization and maintainability of the code.
"""
tasks: list[Task] = []


@app.get("/health")
def health():
    return {"status": "ok"}


# POST endpoint is used to create a new task.
@app.post("/tasks")
def create_task(task: Task):
    new_task = Task(
        id=len(tasks) + 1,
        title=task.title,
        completed=task.completed
    )
    tasks.append(new_task)
    return new_task


# GET endpoint is used to retrieve all tasks.
@app.get("/tasks")
def get_tasks():
    return tasks


# GET endpoint is used to retrieve a specific task by its ID.
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    return {"error": "Task not found"}
