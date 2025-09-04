from fastapi import APIRouter, Depends
from app.schemas import UserRead
from app.deps import get_current_user
from app import models

router = APIRouter(prefix="", tags=["users"])

@router.get("/profile", response_model=UserRead)
def profile(me: models.User = Depends(get_current_user)):
    return me
