

from sqlalchemy.orm import Session
from ..models.payload import Payload
from ..models.prompt import Prompt
from ..models.project import Project
import datetime

class FindDTO:
    id: int

# finding a prompt by id
def find_prompt(db:Session, payload:FindDTO):
    return db.query(Prompt).filter(Prompt.id == payload.id).first()
# finding a project by id
def find_project(db:Session, payload:FindDTO):
    return db.query(Project).filter(Project.id == payload.id).first()

# finding a payload by id
def find_payload(db:Session, payload:FindDTO):
    return db.query(Payload).filter(Payload.id == payload.id).first()

