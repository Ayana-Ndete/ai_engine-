from sqlalchemy import Column, Integer, String, JSON
from database.config import Base

class audit(Base):
    __tablename__ = "audit"

    id = Column(Integer, primary_key=True)
    domain = Column(String)
    operation = Column(String)
    data = Column(JSON , nullable=False)

  

