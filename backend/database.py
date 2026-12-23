import os
from dotenv import load_dotenv
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()
DATABASE_URL=os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL environment variable is not set.")
engnine=create_engine(DATABASE_URL, pool_pre_ping=True)

#create a database session factory
SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engnine
    
)

Base=declarative_base()
#database session dependency
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()



