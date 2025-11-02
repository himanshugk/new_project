from fastapi import FastAPI
from loguru import logger

app = FastAPI(title="Base Project API")

@app.get("/")
def root():
    logger.info("Root endpoint accessed")
    return {"message": "Hello, Production!"}
