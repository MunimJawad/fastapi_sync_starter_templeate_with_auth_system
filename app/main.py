from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.core.dependencies import get_db
from app.core.database import engine
from app.core.base import Base
import app.modules
from app.core.router import all_router

app = FastAPI()

for router in all_router:
    app.include_router(router)

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Hello World"}


@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    return {"message": "DB connected"}