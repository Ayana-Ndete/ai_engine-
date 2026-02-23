from ..models.payload import Payload, PayloadUpdate
from ..models.project import Project, ProjectUpdate

from ..models.prompt import Prompt, PromptUpdate
from sqlalchemy.orm import  Session
from fastapi import HTTPException   

# for the project



def update_project(db:Session, project_update:ProjectUpdate):
    project = db.query(Project).filter(Project.id == project_update.id).first()
    
    if not project:
        raise HTTPException(status_code = 404 , detail = "the project with the id {project_update.id} was not found")
    if project_update.name is not None:
        project.name = project_update.name
    if project_update.description is not None:
        project.description = project_update.description    
    if project_update.prompt_id is not None:
        project.prompt_id = project_update.prompt_id 

    db.commit()
    db.refresh(project)

    return project

# for the prompt


def prompt_update(db:Session, prompt_update:PromptUpdate):
    prompt = db.query(Prompt).filter(Prompt.id == prompt_update.id).first()

    if prompt.name is not None:
        prompt.name = prompt_update.name
    if prompt.description is not None:
        prompt.description = prompt_update.description
    if prompt.project_id is not None:
        prompt.project_id = prompt_update.project_id
    if prompt.data is not None:
        prompt.data = prompt_update.data

    db.commit()
    db.refresh(prompt)

    return prompt





#  for the payload
def update_payload(db:Session, payload_update:PayloadUpdate):
    payload = db.query(Payload).filter(Payload.id == payload_update.id).first()
    
    if not payload:
        raise HTTPException(status_code = 404, detail = f"payload not found: {payload_update.id}")
    
    if payload_update.data is not None:
        payload.data = payload_update.data
    if payload_update.prompt_id is not None:
        payload.prompt_id = payload_update.prompt_id

    db.commit()
    db.refresh(payload)

    return payload

