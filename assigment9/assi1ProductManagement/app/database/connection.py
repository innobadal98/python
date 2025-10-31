import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dev.db")
engine = create_engine(DATABASE_URL, future=True, echo=True)
sessionlocal = sessionmaker(bind=engine, autoflush=False,autocommit=False, future=True)

Base = declarative_base()


def init_db():
    from app.models import product, company, category
    Base.metadata.create_all(bind = engine)
