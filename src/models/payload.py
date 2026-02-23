from sqlalchemy import JSON, Boolean, Column, Integer, String, ForeignKey , JSON
from pydantic.v1 import BaseModel

from ..database.config import Base

class Payload(Base):
    __tablename__="payload"
    __table_args__ = {"schema": "system"}
    id = Column(Integer, primary_key=True)
    data = Column(JSON , nullable=False)
    prompt_id = Column(Integer, ForeignKey("system.prompt.id"))
    deleted = Column(Boolean, default=False)


class PayloadCreate(BaseModel):
    data: dict
    prompt_id: int

class PayloadUpdate(BaseModel):
    data: dict | None = None
    prompt_id: int | None = None

class PayloadDelete(BaseModel):
    id: int 

class PayloadOutput(BaseModel):
    id: int
    data: dict
    prompt_id: int


    class Config:
        from_attributes = True

        