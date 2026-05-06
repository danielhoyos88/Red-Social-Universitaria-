from fastapi import APIRouter, Depends, WebSocket
from sqlalchemy.orm import Session
from app.config.database import get_db

router = APIRouter()

# TODO: Persona 4 - Implementar
# - Enviar mensaje
# - Obtener mensajes de un match
# - WebSocket para chat en tiempo real
# - Notificaciones

@router.post("/send")
async def send_message(db: Session = Depends(get_db)):
    # TODO: Implementar envío de mensaje
    return {"message": "Envío pendiente"}

@router.get("/{match_id}")
async def get_messages(match_id: int, db: Session = Depends(get_db)):
    # TODO: Implementar obtención de mensajes
    return {"message": "Obtener mensajes pendiente"}

@router.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: int):
    # TODO: Implementar WebSocket
    await websocket.accept()
    await websocket.send_text("WebSocket pendiente de implementación")
