from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
 
engine = create_engine("mysql+pymysql://root:0000@localhost:3306/vuln_scanner")
 
class Base(DeclarativeBase):
    pass
 
SessionLocal = sessionmaker(bind=engine)

