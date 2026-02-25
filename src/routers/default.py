
from enum import Enum
from fastapi import APIRouter, Depends, HTTPException 
from sqlalchemy.orm import Session
from ..models.audit import Audit
from ..models.prompt import Prompt  , PromptOutput
from ..models.project import Project  , ProjectOutput
from ..models.payload import Payload , PayloadOutput
from src.services.find import find_payload
from src.services.search import search_payload
from src.services.submit import prompt_submit
from ..services.create import create_payload, create_project, create_prompt
from ..services.delete import delete_payload, delete_project, delete_prompt
from ..services.update import prompt_update, update_payload, update_project
from ..database.config import  get_db

router = APIRouter()


@router.post("/callback")
def callback(payload: dict, db: Session = Depends(get_db)):
    print("Received callback:", payload)
    prompt_id = payload.get("prompt_id")
    result = payload.get("response")
    if prompt_id and result:
        log = db.query(Prompt).filter(Prompt.id == prompt_id).first()
        if log:
            log.output = result
            db.commit()
    return {"status": "ok"}

@router.get("/audits")
def get_audits(db:Session = Depends(get_db)):
    return db.query(Audit).all()

@router.get("/projects", response_model = list[ProjectOutput])
def read_project(db:Session = Depends(get_db)):
    return db.query(Project).all()

@router.get("/prompts" , response_model = list[PromptOutput])
def read_prompts(db:Session= Depends(get_db)):
    return db.query(Prompt).all()

@router.get("/payloads", response_model = list[PayloadOutput])
def read_payloads(db:Session = Depends(get_db)):
    return db.query(Payload).all()


@router.post("/{domain}/{operation}")
def setup(domain:str, operation:str, payload:dict, db:Session = Depends(get_db)):
    print(f"domain: {domain}, operation: {operation}, payload: {payload}")
    # create_audit()
    if domain == "project":
        if operation == "create":
            return create_project(db, payload)
        elif operation == "update":
            return update_project(db, payload)
        elif operation == "delete":
            return delete_project(db, payload)
        elif operation == "search":
            return search_payload(db, payload)
        elif operation == "find":
            return find_payload(db, payload)    
        else:
            raise HTTPException(status_code = 400 , detail = f"invalid operation {operation} for domain {domain}")
    
    elif domain == "prompt":
        if operation == "create":
            return create_prompt(db, payload)
        elif operation == "update":
            return prompt_update(db, payload)
        elif operation == "delete":
            return delete_prompt(db, payload)
        elif operation == "submit":
            return prompt_submit(db, payload)
        elif operation == "search":
            return search_payload(db, payload)
        elif operation == "find":
            return find_payload(db, payload)
        else:
            raise HTTPException(status_code = 400 , detail = f"invalid operation {operation} for domain {domain}")
    
    elif domain == "payload":
        if operation == "create":         
            return create_payload(db, payload)
        elif operation == "update":
            return update_payload(db, payload)
        elif operation == "delete":
            return delete_payload(db, payload)
        elif operation == "search":
            return search_payload(db, payload)
        elif operation == "find":
            return find_payload(db, payload)
        else:
            raise HTTPException(status_code = 400 , detail = f"invalid operation {operation} for domain {domain}")
    
    else:
        raise HTTPException(status_code = 400 , detail = f"invalid domain {domain}")


