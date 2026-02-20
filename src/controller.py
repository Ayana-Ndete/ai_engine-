from payload.services.create import create_payload
from payload.services.update import update_payload
from payload.services.delete import delete_payload  
from project.services.create import create_project
from project.services.update import update_project
from project.services.delete import delete_project
from prompt.services.create import create_prompt
from prompt.services.update import prompt_update
from prompt.services.delete import delete_prompt    
from enum import Enum
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.config import get_db

router = APIRouter(
    prefix="/execute",
    tags=["execute"]
)

@router.post("/{domain}/{operation} ")
def setup(domain:str, operation:str, db:Session = Depends(get_db), payload:dict = None):
    if domain == "project":
        if operation == "create":
            return create_project(db, payload)
        elif operation == "update":
            return update_project(db, payload)
        elif operation == "delete":
            return delete_project(db, payload)
        else:
            raise HTTPException(status_code = 400 , detail = f"invalid operation {operation} for domain {domain}")
    
    elif domain == "prompt":
        if operation == "create":
            return create_prompt(db, payload)
        elif operation == "update":
            return prompt_update(db, payload)
        elif operation == "delete":
            return delete_prompt(db, payload)
        else:
            raise HTTPException(status_code = 400 , detail = f"invalid operation {operation} for domain {domain}")
    
    elif domain == "payload":
        if operation == "create":
            return create_payload(db, payload)
        elif operation == "update":
            return update_payload(db, payload)
        elif operation == "delete":
            return delete_payload(db, payload)
        else:
            raise HTTPException(status_code = 400 , detail = f"invalid operation {operation} for domain {domain}")
    
    else:
        raise HTTPException(status_code = 400 , detail = f"invalid domain {domain}")
        