from sqlalchemy.orm import Session
from ..models.project import Project
from ..models.payload import Payload
from ..models.prompt import Prompt

# search for a prompt by n
def search_prompt(db:Session, query:str):
    return db.query(Prompt).filter(Prompt.name.contains(query)).all()

# search for a project by name
def search_project(db:Session, query:str):
    return db.query(Project).filter(Project.name.contains(query)).all()

# search for a payload by data
def search_payload(db:Session, query:str):
    return db.query(Payload).filter(Payload.data.contains(query)).all()

