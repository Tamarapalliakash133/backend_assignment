from fastapi import APIRouter, BackgroundTasks, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Enquiry, History
from app.schemas import *
from app.background_tasks import process_enquiry

router = APIRouter()

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/enquiry")
def create_enquiry(
    payload: EnquiryCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):

    enquiry = Enquiry(
        customer_name=payload.customer_name,
        channel=payload.channel,
        message=payload.message
    )

    db.add(enquiry)
    db.commit()
    db.refresh(enquiry)

    history = History(
        enquiry_id=enquiry.id,
        event="Enquiry created"
    )

    db.add(history)
    db.commit()

    background_tasks.add_task(
        process_enquiry,
        db,
        enquiry.id
    )

    return {
        "job_id": enquiry.id,
        "status": "processing"
    }


@router.post("/enquiry/{id}/follow-up")
def follow_up(id: int, payload: FollowUpRequest):

    return {
        "message": "Follow-up scheduled",
        "delay": payload.delay_minutes
    }


@router.post("/enquiry/{id}/escalate")
def escalate(id: int, payload: EscalateRequest):

    return {
        "message": "Enquiry escalated",
        "reason": payload.reason
    }


@router.get("/enquiry/{id}/history")
def history(id: int, db: Session = Depends(get_db)):

    enquiry = db.query(Enquiry).filter(
        Enquiry.id == id
    ).first()

    history = db.query(History).filter(
        History.enquiry_id == id
    ).all()

    return {
        "enquiry": enquiry,
        "history": history
    }


@router.get("/health")
def health():

    return {
        "status": "ok"
    }