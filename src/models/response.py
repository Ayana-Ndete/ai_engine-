import datetime

from pydantic  import BaseModel, ConfigDict
from sqlalchemy import  Boolean, Column, ForeignKey, Integer, String,Integer, func
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database.config import Base


class Response(Base):
    __tablename__ = "response"
    __table_args__ = {"schema": "system"}
    id = Column(Integer, primary_key=True)
    data = Column(String , nullable=False)
    created_at = Column(String, default=func.now())
    prompt_id = Column(Integer, ForeignKey("system.prompt.id"), nullable=False)
    payload_id = Column(Integer, ForeignKey("system.payload.id"), nullable=False)

class ResponseCreate(BaseModel):
    data: str
    prompt_id: int
    payload_id: int

    class Config:
            model_config = ConfigDict(from_attributes=True)
