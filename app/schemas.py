from pydantic import BaseModel
from typing import Optional

class EnquiryCreate(BaseModel):
    customer_name: str
    channel: str
    message: str

class FollowUpRequest(BaseModel):
    delay_minutes: int
    message_template: Optional[str] = None

class EscalateRequest(BaseModel):
    reason: str