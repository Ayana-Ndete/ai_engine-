from enum import Enum
from sqlalchemy import Column, Enum as SAEnum 

class Domain (str, Enum):
    project = "project"
    prompt = "prompt"
    payload = "payload"

class Operation (str, Enum):
    create = "create"
    read = "read"
    update = "update"
    delete = "delete"
    submit = "submit"

class ProcessStatus (str, Enum):
    pending = "pending"
    processing = "processing"
    completed = "completed"
    ai_failed = "ai_failed"
    callback_failed = "callback_failed"
