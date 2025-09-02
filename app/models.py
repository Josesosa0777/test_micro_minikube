from sqlalchemy import Column, Integer, String, Float
from pydantic import BaseModel, ConfigDict
from app.db import Base

# SQLAlchemy model
class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    balance = Column(Float, default=0.0)

# Pydantic schema
class AccountCreate(BaseModel):
    name: str
    balance: float

class AccountResponse(BaseModel):
    id: int
    name: str
    balance: float

    model_config = ConfigDict(from_attributes=True)
