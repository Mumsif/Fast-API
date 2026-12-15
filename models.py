from sqlalchemy import String, Integer, Column, Boolean
from database import Base

class Todo(Base):
    __tablename__ = "tods"
    id = Column(Integer, primary_key=  True, index = True)
    title = Column(String, nullable = False)
    description = Column(String)
    completed = Column(Boolean, default = False)