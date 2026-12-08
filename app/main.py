from app.tables import Base, engine
from fastapi import FastAPI

app = FastAPI(title="AI SOC Backend")
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Welcome to AI SOC Backend"}


@app.get("/health")
def health_check():
    return {"status": "running"}
