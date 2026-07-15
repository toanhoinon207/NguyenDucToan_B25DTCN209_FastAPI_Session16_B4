from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base

DATABASE_URL = "mysql+pymysql://root:Toanidol*123@localhost:3306/session16"
engine = create_engine(DATABASE_URL)
Base = declarative_base()