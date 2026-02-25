from pydantic import BaseModel, ConfigDict
from sqlalchemy import Boolean, Column, Integer, String, ForeignKey, func 
from datetime import datetime
from sqlalchemy.orm import relationship
from ..database.config import Base
from typing import Optional
# creating the tables in the database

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
    description: Optional[str] = None

class ProjectUpdate(BaseModel):
    id: int
    name: Optional[str] = None
    description: Optional[str] = None

class ProjectDelete(BaseModel):
    id: int

class ProjectOutput(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

    class Config:
             model_config = ConfigDict(from_attributes=True)
        
