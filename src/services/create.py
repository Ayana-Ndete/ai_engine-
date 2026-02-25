from fastapi import Depends
from sqlalchemy import Column, Integer, String, JSON
from typer import models
from ..services.audit import log_audit
from ..database.config import Base
from sqlalchemy.orm import Session
from ..models.payload import Payload, PayloadCreate
from ..models.prompt import Prompt, PromptCreate
from ..constants import  Operation, Domain
from ..models.project import Project, ProjectCreate
from ..models.prompt import Prompt   
from ..models.response import Response, ResponseCreate 

#  create a project
def create_project(db:Session , project:ProjectCreate):
    project_create = Project(
        name = project["name"],
        description = project["description"]
    )
    log_audit(
        db,
        data = f"Project{project_create.id} created",   
        operation= Operation.create,
        domain = Domain.project
    )
    db.add(project_create)
    db.commit()
    db.refresh(project_create)
    return project_create
    

# create a prompt
def create_prompt(db:Session , prompt:dict):
    prompt_create = Prompt(
        name = prompt['name'],
        description = prompt['description'],
        output_format = prompt['output_format'],
        project_id = prompt['project_id'],
        data = prompt['data']      
    )
    log_audit(
        db,
        data = f"Prompt{prompt_create.id} created",   
        operation= Operation.create,
        domain = Domain.prompt
    )
    db.add(prompt_create)
    db.commit()
    db.refresh(prompt_create)
    return prompt_create

# create a payload
def create_payload(db:Session , payload_create:PayloadCreate):
    payload_create = Payload(
        prompt_id = payload_create['prompt_id'],
        data = payload_create['data']        
    )
    log_audit(
        db,
        data = f"Payload{payload_create.id} created",   
        operation= Operation.create,
        domain = Domain.payload
    )
    db.add(payload_create)
    db.commit()
    db.refresh(payload_create)
    return payload_create

def create_response(db:Session, response_create:ResponseCreate):
    response_create = Response(
        data = response_create.data,
        prompt_id = response_create.prompt_id,
        payload_id = response_create.payload_id
    )
    log_audit(
        db,
        data = f"Response{response_create.id} created",   
        operation= Operation.create,
        domain = Domain.response
    )
    db.add(response_create)
    db.commit()
    db.refresh(response_create)
    return response_create