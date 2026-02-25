from sqlalchemy import JSON, Boolean, Column, Integer, String, ForeignKey , JSON
from pydantic  import BaseModel, ConfigDict
from ..constants import SAEnum, ProcessStatus

from ..database.config import Base
from typing import Optional

class Payload(Base):
    __tablename__="payload"
    __table_args__ = {"schema": "system"}
    id = Column(Integer, primary_key=True)
    data = Column(String , nullable=False)
    prompt_id = Column(Integer, ForeignKey("system.prompt.id"))
    status = Column(
        SAEnum(ProcessStatus),
        default=ProcessStatus.pending,
    )
    deleted = Column(Boolean, default=False)
    callback_url = Column(String, nullable=True)



class PayloadCreate(BaseModel):
    data: dict
    prompt_id: int
    status: ProcessStatus
    callback_url: Optional[str] = None  

class PayloadUpdate(BaseModel):
    data: Optional[dict] = None
    prompt_id: Optional[int] = None
    status: Optional[ProcessStatus] = None
    callback_url: Optional[str] = None

class PayloadDelete(BaseModel):
    id: int 

class PayloadOutput(BaseModel):
    id: int
    data: dict
    prompt_id: int
    status: ProcessStatus

    class Config:
            model_config = ConfigDict(from_attributes=True)

        