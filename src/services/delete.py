from src.constants import Domain, Operation
from src.services.audit import log_audit

from ..models.payload import Payload, PayloadDelete
from ..models.prompt import Prompt, PromptDelete
from sqlalchemy.orm import Session
from fastapi import HTTPException
from  ..models.project import Project, ProjectDelete


# for the prompt


def delete_prompt(db:Session, prompt_delete:PromptDelete):
    prompt = db.query(Prompt).filter(Prompt.id == prompt_delete['id']).first()
    if prompt:
        db.delete(prompt)
        db.commit() 
        return{
            "message": f"the prompt with id {prompt_delete['id']} has been deleted successfully"
        }
    log_audit(
        db,
        data = f"Prompt{prompt_delete['id']} deleted",   
        operation=Operation.delete,
        domain = Domain.prompt
    )   
    
    raise HTTPException(status_code = 404, detail = f"prompt not found: {prompt_delete['id']}")

# for the project
  

def delete_project(db:Session , project_delete:ProjectDelete):
    project = db.query(Project).filter(Project.id == project_delete['id']).first()
    if project:
        db.delete(project)
        db.commit()
        return {
            "message": f"the project with id {project_delete['id']} has been deleted successfully"
        }
    log_audit(
        db,
        data = f"Project{project_delete['id']} deleted",   
        operation=Operation.delete,
        domain = Domain.project
    )
    raise HTTPException(status_code= 404, detail = f"the project with id {project_delete['id']} does not exist")
    
#  for the payload 
def delete_payload(db:Session, payload_delete:PayloadDelete) :
    payload = db.query(Payload).filter(Payload.id == payload_delete['id']).first()
    if payload:
        db.delete(payload)
        db.commit() 
        return{
            "message": f"the payload with id {payload_delete['id']} has been deleted successfully"
        }
    log_audit(
        db,
        data = f"Payload{payload_delete['id']} deleted",   
        operation=Operation.delete,
        domain = Domain.payload
    )
    raise HTTPException(status_code = 404, detail = f"payload not found: {payload_delete['id']}")


