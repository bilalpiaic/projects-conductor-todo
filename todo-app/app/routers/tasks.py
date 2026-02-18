from datetime import datetime
from typing import Optional, List # Import List for response_model
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select, SQLModel

from app.database import get_session
from app.models import Task

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],
    responses={404: {"description": "Not found"}},
)

class TaskCreate(SQLModel):
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    category: Optional[str] = None

class TaskUpdate(SQLModel): # New Pydantic model for partial updates
    title: Optional[str] = None
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    category: Optional[str] = None
    completed: Optional[bool] = None

@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(*, session: Session = Depends(get_session), task: TaskCreate):
    db_task = Task.from_orm(task)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@router.get("/", response_model=List[Task]) # New endpoint
def read_tasks(
    *,
    session: Session = Depends(get_session),
    category: Optional[str] = None,
    due_date_before: Optional[datetime] = None,
    due_date_after: Optional[datetime] = None,
):
    query = select(Task)
    if category:
        query = query.where(Task.category == category)
    if due_date_before:
        query = query.where(Task.due_date < due_date_before)
    if due_date_after:
        query = query.where(Task.due_date > due_date_after)
    
    tasks = session.exec(query).all()
    return tasks

@router.get("/{task_id}", response_model=Task) # New endpoint
def read_task(*, session: Session = Depends(get_session), task_id: UUID):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/{task_id}", response_model=Task) # New endpoint
def update_task(*, session: Session = Depends(get_session), task_id: UUID, task: TaskUpdate):
    db_task = session.get(Task, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task_data = task.dict(exclude_unset=True) # Exclude unset fields for partial updates
    for key, value in task_data.items():
        setattr(db_task, key, value)
    
    db_task.updated_at = datetime.utcnow() # Update timestamp

    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT) # New endpoint
def delete_task(*, session: Session = Depends(get_session), task_id: UUID):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    session.delete(task)
    session.commit()
    return {"ok": True} # FastAPI returns 204 No Content for successful deletions if no response_model is specified.