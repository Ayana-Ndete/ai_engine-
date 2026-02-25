from sqlalchemy import Column, Integer, String, Enum
from ..database.config import Base
from pydantic import BaseModel, ConfigDict
from ..constants import SAEnum , Operation, Domain
class Audit(Base):
    __tablename__ = "audit"
    __table_args__ = {"schema": "system"}
    id = Column(Integer, primary_key=True)
    data = Column(String, nullable=False)
    operation = Column(
        SAEnum(Operation)
    )
    domain = Column(
        SAEnum(Domain)
    )


class AuditOutput(BaseModel):
    id: int
    data: str
    operation: str
    domain: str

    class Config:
            model_config = ConfigDict(from_attributes=True)
        