from sqlalchemy import Integer, String, Column
from app.database.connection import Base
from sqlalchemy.orm import relationship

class Category(Base):

    __tablename__ = "categores"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    products = relationship("Product", back_populates="categary")


