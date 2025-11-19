from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from .base import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    price = Column(Integer, nullable=False)           
    quantity = Column(Integer, nullable=False, default=0)
    image_url = Column(String(500), nullable=True)
    is_available = Column(Boolean, default=True)

    farmer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    farmer = relationship("User", back_populates="products")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())