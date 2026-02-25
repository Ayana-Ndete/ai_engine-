from datetime import datetime
import json
from ..models.audit import Audit
from sqlalchemy.orm import Session 
from ..database.config import Base
from requests import Session
from ..constants import Operation, Domain

def log_audit(db:Session, data:str, operation:Operation, domain:Domain):
    audit_log = Audit(
        data = data,
        operation = operation,
        domain = domain 

    )
    db.add(audit_log)
    db.commit()
    db.refresh(audit_log)
    return audit_log