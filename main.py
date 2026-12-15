from fastapi import FastAPI, Depends
from schemas import Todo as TodoSchema
from sqlalchemy.orm import Session
from database import sessionLocal, Base, engine
from models import Todo

app = FastAPI()

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/todos", response_model = TodoSchema)
def create(todo: TodoSchema, db: Session = Depends(get_db)):
    db_todo = Todo(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo