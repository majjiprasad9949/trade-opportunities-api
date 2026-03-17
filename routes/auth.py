from fastapi import APIRouter
from core.security import create_token

router = APIRouter()

@router.get("/login")
def login():
    return {"token": create_token("demo_user")}