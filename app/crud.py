from sqlalchemy.orm import Session
from . import models, schemas

# User Ops
def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(username=user.username, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Appointment Ops
def create_appointment(db: Session, appointment: schemas.AppointmentCreate):
    db_appt = models.Appointment(**appointment.model_dump())
    db.add(db_appt)
    db.commit()
    db.refresh(db_appt)
    return db_appt

def get_appointment(db: Session, appointment_id: int):
    return db.query(models.Appointment).filter(models.Appointment.id == appointment_id).first()

def delete_appointment(db: Session, appointment_id: int):
    db_appt = get_appointment(db, appointment_id)
    if db_appt:
        db.delete(db_appt)
        db.commit()
    return db_appt