
from fastapi import FastAPI
from models import Task
from database import engine  #to start the database 
from database import session
import database_models 
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
database_models.Base.metadata.create_all(bind=engine)
@app.get("/")
def home():
    return {"message": "FastAPI working"}

#when not using postgres
#tasks = [
    #Task(id="1", subject="Maths", hrs=2, completed=False),
    #Task(id="2", subject="DSA", hrs=3, completed=True),
    #Task(id="3", subject="Apt", hrs=1, completed=True)
#] 

#to fetch the taskss
@app.get('/tasks')

def get_tasks():
    db=session()
    tasks=db.query(database_models.Task).all()
    return tasks

@app.get('/tasks/{id}')
def get_task_id(id:int):
    db=session()
    task=db.query(database_models.Task).filter(database_models.Task.id==id).first()
    if task is None:
        return {"message": "Task not found"}
    return task

#to add the tasks 
@app.post("/tasks")
def add_task(task: Task):
    db=session()
    new_task=database_models.Task(id=task.id,subject=task.subject,hrs=task.hrs,completed=task.completed)
    db.add(new_task)
    db.commit()
    return new_task

#to delete the tasks (id because in database id is the primary key (unq))
@app.delete("/tasks/{id}")
def delete_task(id:int):
    db=session()
    task=db.query(database_models.Task).filter(database_models.Task.id==id).first()
    if task is None :
        return {"message":"Taask not found"}
    db.delete(task)
    db.commit()
    return {"message":"TAsk Deleted"}

#to update the task
@app.put("/tasks/{id}")
def updated_task(id:int,updated_task:Task):
    db=session()
    
    task=db.query(database_models.Task).filter(database_models.Task.id==id).first()
    if task is None:
        return {"message":"task not found"}
    
    task.subject=updated_task.subject
    task.hrs=updated_task.hrs
    task.completed=updated_task.completed
    db.commit()
    return {"message": "Updated successfully"}


