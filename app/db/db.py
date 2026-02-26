from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import setting


db_url=f"{setting.DB_URL}"

connect_args = {}
if db_url.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine=create_engine(url=db_url, connect_args=connect_args)

sessionlocal=sessionmaker(bind=engine,autoflush=False)

def get_db():
    db=sessionlocal()
    try:
        yield db
    finally:
        db.close()

        

