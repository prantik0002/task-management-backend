from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import get_db
import models


app = FastAPI(
    title="TaskFlow API",
    description="A REST API for managing tasks",
    version="1.0.0"
)

# old one using list

# tasks = []
# next_task_id = 1


class TaskCreate(BaseModel):
    title: str
    description: str | None = None


@app.get("/")
def home():
    return {
        "message": "Welcome to TaskFlow API",
        "status": "running"
    }
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "TaskFlow API"
    }

# earlier one using list
# @app.post("/tasks")
# def create_task(task: TaskCreate):
#     global next_task_id

#     new_task = {
#         "id": next_task_id,
#         "title": task.title,
#         "description": task.description
#     }

#     tasks.append(new_task)
#     next_task_id += 1

#     return {
#         "message": "Task created successfully",
#         "task": new_task
#     }

# For Postgresql
@app.post("/tasks")
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    new_task = models.Task(
        title=task.title,
        description=task.description
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {
        "message": "Task created successfully",
        "task": new_task
    }

# older one
# @app.get("/tasks")
# def get_tasks():
#     return {
#         "total_tasks": len(tasks),
#         "tasks": tasks
#     }

# latest one for Postgresql
@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    # tasks = db.query(models.Task).all()
    tasks = db.query(models.Task).order_by(
    models.Task.id.asc()
    ).all()

    return {
        "total_tasks": len(tasks),
        "tasks": tasks
    }

# old one
# @app.get("/tasks/{task_id}")
# def get_task(task_id: int):
#     for task in tasks:
#         if task["id"] == task_id:
#             return task

#     return {
#         "message": "Task not found"
#     }


# latest one for Postgresql
@app.get("/tasks/{task_id}")
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


# old one
# @app.put("/tasks/{task_id}")
# def update_task(task_id: int, updated_task: TaskCreate):
#     for task in tasks:
#         if task["id"] == task_id:
#             task["title"] = updated_task.title
#             task["description"] = updated_task.description

#             return {
#                 "message": "Task updated successfully",
#                 "task": task
#             }

#     raise HTTPException(
#         status_code=404,
#         detail="Task not found"
#     )


# latest one for Postgresql
@app.put("/tasks/{task_id}")
def update_task(
    task_id: int,
    updated_task: TaskCreate,
    db: Session = Depends(get_db)
):
    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task.title = updated_task.title
    task.description = updated_task.description

    db.commit()
    db.refresh(task)

    return {
        "message": "Task updated successfully",
        "task": task
    }
# old one
# @app.delete("/tasks/{task_id}")
# def delete_task(task_id: int):
#     for index, task in enumerate(tasks):
#         if task["id"] == task_id:
#             deleted_task = tasks.pop(index)

#             return {
#                 "message": "Task deleted successfully",
#                 "task": deleted_task
#             }

#     raise HTTPException(
#         status_code=404,
#         detail="Task not found"
#     )


# latest one for Postgresql
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    db.delete(task)
    db.commit()

    return {
        "message": "Task deleted successfully",
        "id": task_id
    }