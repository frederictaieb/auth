from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session
from app.schemas import UserCreate, UserLogin, UserRead
from app.core.security import hash_password, verify_password, create_access_token, create_refresh_token, decode_token
from app.db import get_db
from app import models

router = APIRouter(prefix="/auth", tags=["auth"])

COOKIE_SETTINGS = {"httponly": True, "samesite": "lax"}  # en prod: secure=True sur HTTPS

@router.post("/signup", response_model=UserRead, status_code=201)
def signup(data: UserCreate, db: Session = Depends(get_db)):
    if db.query(models.User).filter(models.User.email == data.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    user = models.User(email=data.email, full_name=data.full_name, hashed_password=hash_password(data.password))
    db.add(user); db.commit(); db.refresh(user)
    return user

@router.post("/signin")
def signin(data: UserLogin, response: Response, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == data.email).first()
    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    access = create_access_token(user.email)
    refresh = create_refresh_token(user.email)
    response.set_cookie("access_token", access, **COOKIE_SETTINGS)
    response.set_cookie("refresh_token", refresh, **COOKIE_SETTINGS)
    return {"message": "signed in"}

@router.post("/signout")
def signout(response: Response):
    response.delete_cookie("access_token")
    response.delete_cookie("refresh_token")
    return {"message": "signed out"}

@router.post("/refresh")
def refresh_token(response: Response, refresh_token: str | None = None):
    # refresh_token peut venir d'un cookie ou du body si nécessaire
    if not refresh_token:
        # privilégie le cookie
        # (FastAPI ne donne pas Request ici; plus simple: utiliser Response + dépendance si besoin)
        # Pour garder simple, on attend qu'il soit passé dans le body si pas en cookie côté client
        raise HTTPException(status_code=400, detail="No refresh token provided")
    payload = decode_token(refresh_token)
    if not payload or payload.get("type") != "refresh":
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    access = create_access_token(payload["sub"])
    response.set_cookie("access_token", access, **COOKIE_SETTINGS)
    return {"message": "access refreshed"}