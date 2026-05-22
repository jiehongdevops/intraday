import asyncio
import queue
from contextlib import suppress
from typing import Any

from fastapi import WebSocket

from app.schemas.trading import TickPayload


class BroadcastManager:
    def __init__(self) -> None:
        self._clients: set[WebSocket] = set()
        self._lock = asyncio.Lock()

    async def connect(self, websocket: WebSocket) -> None:
        await websocket.accept()
        async with self._lock:
            self._clients.add(websocket)

    async def disconnect(self, websocket: WebSocket) -> None:
        async with self._lock:
            self._clients.discard(websocket)

    async def broadcast_json(self, payload: dict[str, Any]) -> None:
        async with self._lock:
            clients = list(self._clients)
        stale: list[WebSocket] = []
        for client in clients:
            try:
                await client.send_json(payload)
            except Exception:
                stale.append(client)
        if stale:
            async with self._lock:
                for client in stale:
                    self._clients.discard(client)


class TickQueueBridge:
    def __init__(self, manager: BroadcastManager, maxsize: int = 1000) -> None:
        self.manager = manager
        self.queue: queue.Queue[TickPayload] = queue.Queue(maxsize=maxsize)
        self._task: asyncio.Task[None] | None = None
        self._running = False

    def on_shioaji_tick(self, payload: TickPayload) -> bool:
        try:
            self.queue.put_nowait(payload)
            return True
        except queue.Full:
            return False

    async def start(self) -> None:
        if self._task is not None:
            return
        self._running = True
        self._task = asyncio.create_task(self._consume())

    async def stop(self) -> None:
        self._running = False
        if self._task is not None:
            self._task.cancel()
            with suppress(asyncio.CancelledError):
                await self._task
            self._task = None

    async def _consume(self) -> None:
        while self._running:
            try:
                payload = await asyncio.to_thread(self.queue.get, True, 0.25)
            except queue.Empty:
                await asyncio.sleep(0.01)
                continue
            await self.manager.broadcast_json(payload.model_dump(mode="json"))


manager = BroadcastManager()
tick_bridge = TickQueueBridge(manager)

