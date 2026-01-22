from fastapi import FastAPI
from .database import engine, Base
from .routers import users, appointments

# Create tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Appointment System API",
    description="Milestone 4: Security Implementation"
)

app.include_router(users.router)
app.include_router(appointments.router)

@app.get("/")
def home():
    return {"message": "System is running"}