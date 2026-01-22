from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# --- User Schemas ---
class UserCreate(BaseModel):
    username: str
    password: str
    role: str = "client"

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    api_key: str  # We return this on register/login

    class Config:
        from_attributes = True

# --- Appointment Schemas ---
class AppointmentCreate(BaseModel):
    title: str
    description: str
    datetime: datetime

class AppointmentUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

class AppointmentResponse(AppointmentCreate):
    id: int
    status: str
    user_id: int

    class Config:
        from_attributes = True