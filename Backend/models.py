from pydantic import BaseModel

class Task(BaseModel):
    id: int
    subject: str
    hrs: int
    completed: bool