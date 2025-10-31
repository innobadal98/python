from sqlalchemy import Integer, String, Column, ForeignKey
from app.database.connection import Base
from sqlalchemy.orm import relationship

class Company(Base):
    __tablename__ = "companies"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    description = Column(String(200), nullable=False)

    products = relationship("Product", back_populates="company")
    