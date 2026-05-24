from sqlalchemy.orm import Session
from app.models import Enquiry, History
from app.sop_engine import match_sop

def process_enquiry(db: Session, enquiry_id: int):

    enquiry = db.query(Enquiry).filter(
        Enquiry.id == enquiry_id
    ).first()

    result = match_sop(enquiry.message)

    if result:
        enquiry.sop_matched = result["sop"]
        enquiry.suggested_response = result["response"]

        history = History(
            enquiry_id=enquiry.id,
            event=f"SOP matched: {result['sop']}"
        )

        db.add(history)

    else:
        enquiry.status = "escalated"
        enquiry.escalation_reason = "No SOP matched"

        history = History(
            enquiry_id=enquiry.id,
            event="Escalated automatically"
        )

        db.add(history)

    db.commit()