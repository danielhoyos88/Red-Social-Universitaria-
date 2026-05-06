from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db

router = APIRouter()

# TODO: Persona 1 - Implementar
# - Obtener perfil de usuario
# - Actualizar perfil
# - Subir foto de perfil
# - Gestionar intereses y hobbies

@router.get("/profile/{user_id}")
async def get_profile(user_id: int, db: Session = Depends(get_db)):
    # TODO: Implementar obtención de perfil
    return {"message": "Obtener perfil pendiente"}

@router.put("/profile")
async def update_profile(db: Session = Depends(get_db)):
    # TODO: Implementar actualización de perfil
    return {"message": "Actualizar perfil pendiente"}
