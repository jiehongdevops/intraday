from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.websocket.broadcast import manager

router = APIRouter()


@router.websocket("/ws/ticks")
async def ticks(websocket: WebSocket) -> None:
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        await manager.disconnect(websocket)

