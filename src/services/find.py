

from sqlalchemy.orm import Session
from ..models.payload import Payload
from ..models.prompt import Prompt
from ..models.project import Project

# finding a prompt by id
def find_prompt(db:Session, prompt_id:int):
    return db.query(Prompt).filter(Prompt.id == prompt_id).first()
# finding a project by id
def find_project(db:Session, project_id:int):
    return db.query(Project).filter(Project.id == project_id).first()

# finding a payload by id
def find_payload(db:Session, payload_id:int):
    return db.query(Payload).filter(Payload.id == payload_id).first()

