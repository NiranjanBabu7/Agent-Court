from fastapi import APIRouter
from models import Contract
from database import contracts_collection

router = APIRouter()

@router.post("/")
def upload_contract(contract: Contract):
    contracts_collection.insert_one(contract.dict())
    return {"message": "Contract uploaded successfully"}
