from fastapi import APIRouter
from models import Dispute
from database import disputes_collection
from agents.violation_detector import detect_violation
from agents.notice_generator import generate_notice
from agents.negotiation_agent import negotiate

router = APIRouter()

@router.post("/")
def create_dispute(dispute: Dispute):
    disputes_collection.insert_one(dispute.dict())
    violation = detect_violation({}, dispute.issue_type)
    notice = generate_notice(violation, "Opposing Party")
    strategy = negotiate(violation)
    return {
        "status": "Dispute Created",
        "violation": violation,
        "notice": notice,
        "negotiation_strategy": strategy
    }
