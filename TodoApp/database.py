from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base
from urllib.parse import quote_plus
"""
password=quote_plus("#Shishi@3456789")
SQLALCHEMY_DATABASE_URL = f"postgresql://postgres:{password}@localhost/TodoApplicationDatabase

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:test1234@127.0.0.1:3306/todoapplicationdatabase"
"""
SQLALCHEMY_DATABASE_URL = "sqlite:///./todosapp.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
#engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()