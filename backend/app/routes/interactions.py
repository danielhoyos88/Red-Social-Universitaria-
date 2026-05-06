from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db

router = APIRouter()

# TODO: Persona 3 - Implementar
# - Dar like a un usuario
# - Pasar (skip) un usuario
# - Obtener matches
# - Sistema de calificación de interacción

@router.post("/like/{target_user_id}")
async def like_user(target_user_id: int, db: Session = Depends(get_db)):
    # TODO: Implementar like
    return {"message": "Like pendiente"}

@router.post("/pass/{target_user_id}")
async def pass_user(target_user_id: int, db: Session = Depends(get_db)):
    # TODO: Implementar pass
    return {"message": "Pass pendiente"}

@router.get("/matches")
async def get_matches(db: Session = Depends(get_db)):
    # TODO: Implementar obtención de matches
    return {"message": "Matches pendiente"}
