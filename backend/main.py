from fastapi import FastAPI
from schemas import Task


app = FastAPI()

""" In-memory storage for tasks.
This is a simple list to hold tasks for demonstration and
initial testing purposes. This will be replaced with a database."""
tasks = []


@app.get("/health")
def health():
    return {"status": "ok"}


# POST endpoint is used to create a new task.
@app.post("/tasks")
def create_task(task: Task):
    task.id = len(tasks) + 1
    tasks.append(task)
    return task


# GET endpoint is used to retrieve all tasks.
@app.get("/tasks")
def get_tasks():
    return tasks
