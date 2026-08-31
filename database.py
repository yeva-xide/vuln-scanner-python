from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("mysql+pymysql://root:0000@localhost:3306/vuln_scanner")

Base = declarative_base()

SessionLocal = sessionmaker(bind=engine)