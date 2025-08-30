from fastapi import APIRouter
from utils.twilio_client import send_sms

router = APIRouter()

@router.post("/send/{phone}")
def notify_user(phone: str, msg: str):
    send_sms(phone, msg)
    return {"message": "Notification sent"}
