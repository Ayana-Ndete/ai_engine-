from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database.config import Base

# creating the tbles in the database

class Project(Base):
    __tablename__ = "project"
     
    id = Column(Integer, primary_key=True)
    name = Column(String , nullable=False)
    description = Column(String)
    prompt_id = Column(Integer, ForeignKey("system.prompt.id"), nullable=False)
    created_at = Column(String).datetime.now()
    prompts = relationship("prompt", back_populates="projects" , cascade="all, delete-orphan")
    payloads = relationship("payload", back_populates="projects" , cascade="all, delete-orphan")    
    deleted = Column(bool, default=False)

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
        orm_mode = True 
        
