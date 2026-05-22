import type { TickPayload } from '../types/trading';

export function connectTickStream(onTick: (tick: TickPayload) => void): WebSocket {
  const protocol = window.location.protocol === 'https:' ? 'wss' : 'ws';
  const socket = new WebSocket(`${protocol}://${window.location.host}/ws/ticks`);
  socket.addEventListener('message', (event) => {
    const payload = JSON.parse(event.data) as TickPayload;
    if (payload.type === 'tick') {
      onTick(payload);
    }
  });
  return socket;
}

