from fastapi import APIRouter, UploadFile, File, Form, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Meeting
from fastapi.encoders import jsonable_encoder
# from ai_service import transcribe_audio
from ai_service import analyze_transcript 
import shutil
import os
import json 
from sqlalchemy import JSON
router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/meeting/create")
async def create_meeting(
    title: str = Form(...),
    meeting_type: str = Form(...),
    transcript: str = Form(None),
    file: UploadFile = File(None),
    db: Session = Depends(get_db)
):

    if file:
        os.makedirs("uploads", exist_ok=True)
        file_path = f"uploads/{file.filename}"

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # TODO: Add real transcription here
        # transcript = transcribe_audio(file_path)

    if not transcript:
        return {"error": "Transcript is required"}

    ai_response = analyze_transcript(transcript)

    meeting = Meeting(
        title=title,
        meeting_type=meeting_type,
        transcript=transcript,
        ai_output=ai_response,
    )

    db.add(meeting)
    db.commit()
    db.refresh(meeting)

    return meeting

# @router.get("/meetings")
# def get_meetings(db: Session = Depends(get_db)):
#     return db.query(Meeting).all()

@router.get("/meetings")
def get_meetings(db: Session = Depends(get_db)):
    meetings = db.query(Meeting).all()
    result = []

    for meeting in meetings:
        meeting_data = jsonable_encoder(meeting)

        ai_output = meeting_data.get("ai_output")

        # 🔥 Only parse if it's string
        if isinstance(ai_output, str):
            try:
                meeting_data["ai_output"] = json.loads(ai_output)
            except Exception:
                meeting_data["ai_output"] = None

        result.append(meeting_data)

    return result

@router.get("/meetings/{id}")
def get_meeting(id: int, db: Session = Depends(get_db)):
    return db.query(Meeting).filter(Meeting.id == id).first()

@router.delete("/meetings/{id}")
def delete_meeting(id: int, db: Session = Depends(get_db)):
    meeting = db.query(Meeting).filter(Meeting.id == id).first()
    db.delete(meeting)
    db.commit()
    return {"message": "Deleted"}