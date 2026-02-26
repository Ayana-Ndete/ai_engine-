from sqlalchemy.orm import Session
from ..models.project import Project
from ..models.payload import Payload
from ..models.prompt import Prompt
from ..models.audit import Audit
from typing import Optional

def get_audits(db:Session):
    return db.query(Audit).all()

def read_project(db:Session):
    return db.query(Project).where ( Project.deleted == False).all()

def read_prompts(db:Session):
    return db.query(Prompt).where(Prompt.deleted == False).all()

def read_payloads(db:Session ):
    return db.query(Payload).where  (Payload.deleted == False).all()
