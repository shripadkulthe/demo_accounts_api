from fastapi import APIRouter, HTTPException
from .accounts_service import accounts_service
from .accounts_schemas import RegisterRequest, LoginRequest

router = APIRouter()


@router.post("/register")
def register(data: RegisterRequest):
    user = accounts_service.register(data.email, data.password)

    if not user:
        raise HTTPException(status_code=409, detail="User already exists")

    return {
        "id": user.id,
        "email": user.email,
    }


@router.post("/login")
def login(data: LoginRequest):
    user = accounts_service.login(data.email, data.password)

    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    return {
        "id": user.id,
        "email": user.email,
        "message": "Login successful",
    }