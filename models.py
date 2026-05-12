from sqlalchemy import Column, Integer, String, ForeignKey

from sqlalchemy.orm import relationship


from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    products = relationship("Product", back_populates="owner")

    def __str__(self):
        return self.name


class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    title = Column(String(255))
    price = Column(String(255))
    owner_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="products")

    def __str__(self):
        return self.title
