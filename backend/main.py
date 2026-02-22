from fastapi import FastAPI
from database import engine
from models import Base  
import models   
from routers import router  
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

Base.metadata.create_all(bind=engine)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router)