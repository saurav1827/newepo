from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
import secrets
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)  # In production, hash this!
    role = Column(String, default="client")  # 'admin' or 'client'
    # Each user gets a unique API Key
    api_key = Column(String, unique=True, index=True, default=lambda: secrets.token_hex(16))

    appointments = relationship("Appointment", back_populates="owner")

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    datetime = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="scheduled")  # scheduled, cancelled, completed
    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="appointments")