from fastapi import Depends
from rich.prompt import Prompt
from sqlalchemy import Column, Integer, String, JSON
from typer import models
from ..database.config import Base
from sqlalchemy.orm import Session
from ..models.payload import Payload, PayloadCreate
from ..models.project import Project, ProjectCreate
from ..models.prompt import Prompt, PromptCreate

#  create a project
def create_project(db:Session , project:ProjectCreate):
    project_create = Project(
        name = project["name"],
        description = project["description"]
    )
    print(f"Creating project with name: {project['name']}, description: {project['description']}")
    db.add(project_create)
    db.commit()
    db.refresh(project_create)
    return project_create

# create a prompt
def create_prompt(db:Session , prompt:PromptCreate):
    prompt_create = Prompt(
        name = prompt.name,
        description = prompt.description,
        project_id = prompt.project_id,
        data = prompt.data      
    )
    db.add(prompt_create)
    db.commit()
    db.refresh(prompt_create)
    return prompt_create

# create a payload
def create_payload(db:Session , payload_create:PayloadCreate):
    payload_create = Payload(
        name = payload_create.name,
        description = payload_create.description,
        project_id = payload_create.project_id,
        data = payload_create.data      
    )
    db.add(payload_create)
    db.commit()
    db.refresh(payload_create)
    return payload_create