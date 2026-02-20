
from pydantic.v1 import BaseModel
from sqlalchemy import JSON, Column, ForeignKey, Integer, String,Integer
from sqlalchemy.orm import relationship

from database.config import Base


class Prompt(Base):
    __tablename__ = "prompt"
    id = Column(Integer, primary_key=True)
    name = Column(String , nullable=False)
    description = Column(String)
    output_format = Column(String , nullable=False)
    project_id = Column(Integer, ForeignKey("system.project.id"), nullable=False)
    payload_id = Column(Integer, ForeignKey("system.payload.id"), nullable=False)
    data = Column(String , nullable=False)
    projects = relationship("project", back_populates="prompts" )
    payloads = relationship("payload", back_populates="prompts") 
    deleted = Column(bool, default=False)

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
    payload_id: list[int]
    data: str
    

    class Config:
        orm_mode = True                    
  

