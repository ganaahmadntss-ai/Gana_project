from fastapi import FastAPI, HTTPException, status
from    typing import List
from database.data import TASKS_DATASTORE
from schemas.task import TaskCreate, TaskUpdate, TaskResponse

app = FastAPI(title="Task Manager API",version="1.0.0")

@app.get("/tasks",response_model=List[TaskResponse],status_code=status.HTTP_200_OK)
def read_all_tasks():
    return list(TASKS_DATASTORE.values())

@app.get(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    status_code=status.HTTP_200_OK
)
def read_single_task(task_id: int):
    task = TASKS_DATASTORE.get(task_id)

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Task with ID {task_id} could not be found.")

    return task

@app.post("/tasks",response_model=TaskResponse,status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate):
    # Generate new task ID safely
    new_id = max(TASKS_DATASTORE.keys(), default=0) + 1

    new_task = {
        "id": new_id,
        "title": payload.title,
        "description": payload.description,
        "is_completed": False}

    TASKS_DATASTORE[new_id] = new_task
    
    return new_task

@app.put("/tasks/{task_id}",response_model=TaskResponse,status_code=status.HTTP_200_OK)
def update_task(task_id: int, payload: TaskUpdate):
    task = TASKS_DATASTORE.get(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found.")

    if payload.title is not None:
        task["title"] = payload.title

    if payload.description is not None:
        task["description"] = payload.description

    if payload.is_completed is not None:
        task["is_completed"] = payload.is_completed
        
    TASKS_DATASTORE[task_id] = task
    return task

@app.delete("/tasks/{task_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    if task_id not in TASKS_DATASTORE:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Task not found.")
    del TASKS_DATASTORE[task_id]








