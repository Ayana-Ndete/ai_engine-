from sqlalchemy import Column, Integer,ForeignKey,String, create_engine , JSON
from sqlalchemy.orm import declarative_base , sessionmaker

SQLALCHEMY_DATABASE_URL = "postgresql+psycopg2://ai_admin:ai_admin@207.154.2200.0:5432/llama_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL,
                       connect_args= {"options": "-csearch_path=system"})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()