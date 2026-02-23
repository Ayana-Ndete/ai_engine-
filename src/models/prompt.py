
import datetime

from pydantic.v1 import BaseModel
from sqlalchemy import  Boolean, Column, ForeignKey, Integer, String,Integer, func
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database.config import Base


class Prompt(Base):
    __tablename__ = "prompt"
    __table_args__ = {"schema": "system"}
    id = Column(Integer, primary_key=True)
    name = Column(String , nullable=False)
    description = Column(String)
    output_format = Column(String , nullable=False)
    project_id = Column(Integer, ForeignKey("system.project.id"), nullable=False)
    data = Column(String , nullable=False)
    created_at = Column(String, default=func.now())
    deleted = Column(Boolean, default=False)

class PromptCreate(BaseModel):
    name: str
    description: str
    project_id: int
    data: str

class PromptUpdate(BaseModel):
    name: str
    description: str | None = None
    project_id: int | None = None
    data: str | None = None

class PromptDelete(BaseModel):
    id: int

class PromptOutput(BaseModel):
    id: int
    name:str
    description: str
    output_format: dict
    project_id: int
    data: str
    

    class Config:
        from_attributes = True                    
  

