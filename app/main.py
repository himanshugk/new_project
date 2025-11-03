from fastapi import FastAPI
from loguru import logger

from app.routes.user import router as user_router
from app.db.base import Base
from app.db.session import engine

# Create FastAPI app
app = FastAPI(title="Base Project API")

# Include routes
app.include_router(user_router)

# Create tables automatically at startup
@app.on_event("startup")
def on_startup():
    logger.info("Starting up the app...")
    Base.metadata.create_all(bind=engine)
    logger.info("✅ Database tables created or already exist.")

@app.get("/")
def root():
    logger.info("Root endpoint accessed")
    return {"message": "Backend is connected and logging successfully!"}
