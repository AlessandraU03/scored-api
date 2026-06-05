from fastapi import APIRouter, Depends
from app.infrastructure.schemas.auth_schemas import RegisterRequest, LoginRequest, TokenResponse, UserResponse
from app.infrastructure.http.dependencies import get_register_uc, get_login_uc

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register", response_model=UserResponse, status_code=201)
def register(body: RegisterRequest, uc=Depends(get_register_uc)):
    user = uc.execute(username=body.username, email=body.email, password=body.password)
    return user

@router.post("/login", response_model=TokenResponse)
def login(body: LoginRequest, uc=Depends(get_login_uc)):
    return uc.execute(email=body.email, password=body.password)
