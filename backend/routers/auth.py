from fastapi import APIRouter, HTTPException, status
from datetime import timedelta
from models.schemas import UserLogin
from models.schemas import Token



from core.config import settings
from core.security import verify_password, create_access_token, get_password_hash

router = APIRouter(prefix="/auth", tags=["Authentication"])

# Mock user database (replace with real database in production)
USERS_DB = {
    "patient@example.com": {
        "email": "patient@example.com",
        "hashed_password": get_password_hash("patient123"),
        "role": "patient"
    },
    "doctor@example.com": {
        "email": "doctor@example.com",
        "hashed_password": get_password_hash("doctor123"),
        "role": "doctor"
    }
}

@router.post("/login", response_model=Token)
async def login(user_data: UserLogin):
    """Authenticate user and return JWT token"""
    user = USERS_DB.get(user_data.email)
    
    if not user or not verify_password(user_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["email"], "role": user["role"]},
        expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}
