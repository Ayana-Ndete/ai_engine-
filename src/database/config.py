from sqlalchemy import Column, Integer,ForeignKey,String, create_engine , JSON
from sqlalchemy.orm import declarative_base , sessionmaker

sql_alchemy_url = "postgresql+psycopg2://ai_admin:ai_admin@127.0.0.1:5432/llama_db"

engine = create_engine(sql_alchemy_url, connect_args={"options": "-csearch_path=system"})

Session = sessionmaker(bind=engine)

# used to create the tables associated with the models
Base = declarative_base()

# creating a session to interact with the database and closing it after use
def  get_db():
    db = Session()
    try: 
        yield db
    finally:
        db.close()



