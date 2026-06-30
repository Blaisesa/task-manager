from fastapi import FastAPI, HTTPException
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
    # 404 Not Found response if the task with the given ID does not exist
    return HTTPException(status_code=404, detail="Task not found")


# PUT endpoint is used to update a specific task by its ID.
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            updated_task.id = task_id  # Ensure the ID remains the same
            tasks[index] = updated_task
            return updated_task
        # 404 Not Found response if the task with the given ID does not exist
        return HTTPException(status_code=404, detail="Task not found")


# DELETE endpoint is used to delete a specific task by its ID.
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            deleted_task = tasks.pop(index)
            return deleted_task
    # 404 Not Found response if the task with the given ID does not exist
    return HTTPException(status_code=404, detail="Task not found")
