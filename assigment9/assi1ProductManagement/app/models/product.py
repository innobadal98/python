from sqlalchemy import Integer, String, Column, ForeignKey, Float
from app.database.connection import Base
from sqlalchemy.orm import relationship

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    description = Column(String(100), nullable=False)

    category_id = Column(Integer, ForeignKey("categores.id"))
    company_id = Column(Integer, ForeignKey("companies.id"))

    categary = relationship("Category", back_populates="products")

    company = relationship("Company", back_populates="products")