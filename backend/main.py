from fastapi import FastAPI
from database import engine
from models import Base   # 👈 import Base
import models   
# from ai_service import transcribe_audio 
from routers import router  
from fastapi.middleware.cors import CORSMiddleware
# from utils.audio import transcribe_audio 
# import models 
app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

Base.metadata.create_all(bind=engine)
# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from database import engine
# from models import Base
# from  backend.routers import router

# Base.metadata.create_all(bind=engine)

# app = FastAPI()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router)