from pydantic import BaseModel

class Todobase(BaseModel):
    title: str
    description: str
    completed: bool

class TodoCreate(Todobase):
    pass

class Todo(Todobase):
    id: int
    class Config:
        orm_mode = True