from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.routers import auth, users
from app.db import Base, engine

Base.metadata.create_all(bind=engine)  # ok en dev; en prod préférer Alembic

app = FastAPI(title="MyApp API")

origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://[::1]:3000",  # IPv6 localhost (souvent utilisé par Next 15)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          # pas de wildcard si allow_credentials=True
    allow_credentials=True,         # requis si tu envoies des cookies
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth.router)
app.include_router(users.router)
