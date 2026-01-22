from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, database, dependencies

router = APIRouter(prefix="/appointments", tags=["Appointments"])

# 1. Create (Protect with API Key)
@router.post("/", response_model=schemas.AppointmentResponse)
def create_appointment(
    appt: schemas.AppointmentCreate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(dependencies.get_current_user)
):
    new_appt = models.Appointment(**appt.dict(), user_id=current_user.id)
    db.add(new_appt)
    db.commit()
    db.refresh(new_appt)
    return new_appt

# 2. Retrieve (Public or Protected - let's protect it)
@router.get("/", response_model=List[schemas.AppointmentResponse])
def get_appointments(
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(dependencies.get_current_user)
):
    # Admins see all, Users see their own (Business Logic)
    if current_user.role == "admin":
        return db.query(models.Appointment).all()
    return db.query(models.Appointment).filter(models.Appointment.user_id == current_user.id).all()

# 3. Update (MILESTONE 4: PROTECTED)
@router.put("/{appt_id}", response_model=schemas.AppointmentResponse)
def update_appointment(
    appt_id: int,
    appt_update: schemas.AppointmentUpdate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(dependencies.get_current_user)
):
    appt = db.query(models.Appointment).filter(models.Appointment.id == appt_id).first()
    
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")
        
    # Authorization: Only owner or admin can update
    if appt.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to update this appointment")

    # Update fields
    for key, value in appt_update.dict(exclude_unset=True).items():
        setattr(appt, key, value)
        
    db.commit()
    db.refresh(appt)
    return appt

# 4. Cancel/Delete (MILESTONE 4: PROTECTED)
@router.delete("/{appt_id}", status_code=status.HTTP_204_NO_CONTENT)
def cancel_appointment(
    appt_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(dependencies.get_current_user)
):
    appt = db.query(models.Appointment).filter(models.Appointment.id == appt_id).first()
    
    if not appt:
        raise HTTPException(status_code=404, detail="Appointment not found")

    if appt.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to cancel this appointment")
        
    db.delete(appt)
    db.commit()
    return None