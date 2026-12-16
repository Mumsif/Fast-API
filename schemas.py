from pydantic import BaseModel, ConfigDict

class Todobase(BaseModel):
    title: str
    description: str
    completed: bool

class TodoCreate(Todobase):
    pass

class Todo(Todobase):
    id: int
    model_config = ConfigDict(from_attributes=True)