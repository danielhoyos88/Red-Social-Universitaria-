from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.config.database import get_db
from pydantic import BaseModel, EmailStr

router = APIRouter()

# TODO: Persona 1 - Implementar
# - Registro de usuario
# - Login con JWT
# - Validación de tokens
# - Refresh tokens

class UserRegister(BaseModel):
    email: EmailStr
    username: str
    password: str
    full_name: str
    university: str
    career: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

@router.post("/register")
async def register(user: UserRegister, db: Session = Depends(get_db)):
    # TODO: Implementar registro
    return {"message": "Registro pendiente de implementación"}

@router.post("/login")
async def login(credentials: UserLogin, db: Session = Depends(get_db)):
    # TODO: Implementar login
    return {"message": "Login pendiente de implementación"}
