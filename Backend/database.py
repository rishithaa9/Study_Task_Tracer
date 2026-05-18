from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url="postgresql://postgres:0907@localhost:5432/STT"
engine=create_engine(db_url)
session=sessionmaker(autoflush=False,autocommit=False,bind=engine)