from sqlalchemy.orm import Session
from ..models.project import Project
from ..models.payload import Payload
from ..models.prompt import Prompt
from typing import Optional

class SearchDTO:
    query: str
    page: int = 1
    page_size: int = 10
    created_at: Optional[str] = None
    
# search for a prompt by n
def search_prompt(db:Session, payload:SearchDTO):
    query = payload['query']
    page = payload.get('page', 1)
    page_size = payload.get('page_size', 10)    
    created_at = payload.get('created_at', None)
    return {
        "returning all ": db.query(Prompt).all(),
        "results": db.query(Prompt).filter(Prompt.name.ilike(f"%{query}%")).all()
    }

# search for a project by name
def search_project(db:Session, payload:SearchDTO):
    query = payload['query']
    page = payload.get('page', 1)
    page_size = payload.get('page_size', 10)   
    created_at = payload.get('created_at', None) 
    return{
        "returning all ": db.query(Project).all(),
        "results": db.query(Project).filter(Project.name.ilike(f"%{query}%")).all()
    }

# search for a payload by data
def search_payload(db:Session, payload:SearchDTO):
    query = payload['query']
    page = payload.get('page', 1)
    page_size = payload.get('page_size', 10)     
    created_at = payload.get('created_at', None)           
    return{ 
        "returning all ": db.query(Payload).all(),
        "results": db.query(Payload).filter(Payload.data.ilike(f"%{query}%")).all()
    }
