from fastapi import Depends
from sqlalchemy import Column, Integer, String, JSON
from database.config import Base
from sqlalchemy.orm import Session
from project.model import Project, ProjectCreate, ProjectOutput 

def create_project(db:Session , project:ProjectCreate):
    project_create = Project(
        name = project.name,
        description = project.description
    )
    db.add(project_create)
    db.commit()
    db.refresh(project_create)

    return project_create




