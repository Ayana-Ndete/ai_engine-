
from enum import Enum
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..services.create import create_payload, create_project, create_prompt
from ..services.delete import delete_payload, delete_project, delete_prompt
from ..services.update import prompt_update, update_payload, update_project
from ..database.config import get_db

router = APIRouter()

@router.post("/{domain}/{operation}")
def setup(domain:str, operation:str, payload:dict, db:Session = Depends(get_db)):
    print(f"domain: {domain}, operation: {operation}, payload: {payload}")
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
        