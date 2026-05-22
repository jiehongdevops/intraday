import asyncio

import pytest

from app.schemas.trading import TickPayload
from app.websocket.broadcast import BroadcastManager, TickQueueBridge


class FakeManager(BroadcastManager):
    def __init__(self) -> None:
        super().__init__()
        self.payloads: list[dict] = []

    async def broadcast_json(self, payload: dict) -> None:
        self.payloads.append(payload)


@pytest.mark.asyncio
async def test_tick_bridge_moves_callback_payload_to_async_broadcast() -> None:
    manager = FakeManager()
    bridge = TickQueueBridge(manager)
    assert bridge.on_shioaji_tick(TickPayload(code="2454", close="1250", volume=120))
    await bridge.start()
    while not manager.payloads:
        await asyncio.sleep(0.01)
    await bridge.stop()
    assert manager.payloads[0]["type"] == "tick"
    assert manager.payloads[0]["code"] == "2454"
