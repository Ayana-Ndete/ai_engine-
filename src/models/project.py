from pydantic import BaseModel
from sqlalchemy import Boolean, Column, Integer, String, ForeignKey, func 
from datetime import datetime
from sqlalchemy.orm import relationship
from ..database.config import Base

# creating the tbles in the database

class Project(Base):
    __tablename__ = "project"
    __table_args__ = {"schema": "system"}
    id = Column(Integer, primary_key=True)
    name = Column(String , nullable=False)
    description = Column(String)
    created_at = Column(String, default=func.now()) 
    deleted = Column(Boolean, default=False)

class ProjectCreate(BaseModel):
    name: str
    description: str
    prompt_id: int

class ProjectUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    prompt_id: int | None = None

class ProjectDelete(BaseModel):
    id: int

class ProjectOutput(BaseModel):
    id: int
    name: str
    description: str
    prompt_id: int

    class Config:
         from_attributes = True
        
