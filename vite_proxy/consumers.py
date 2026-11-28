import asyncio
import logging

import websockets
from channels.generic.websocket import AsyncWebsocketConsumer

logger = logging.getLogger(__name__)

VITE_DEV_SERVER = "http://vite:5173"
VITE_WS_SERVER = "ws://vite:5173"


class ViteWebSocketProxy(AsyncWebsocketConsumer):
    async def connect(self):
        # Build Vite WebSocket URL
        # Strip /static/ or /hmr prefix since Vite's WebSocket server is at root
        path = self.scope["path"]
        if path.startswith("/static/"):
            path = path[len("/static/") :]
        elif path == "/static" or path == "/hmr":
            path = ""

        # Vite's WebSocket server is at root, so we connect to root
        self.vite_ws_url = f"{VITE_WS_SERVER}/"
        self.vite_ws = None
        self.tasks = []

        # Accept the client connection
        await self.accept()

        # Connect to Vite
        try:
            self.vite_ws = await websockets.connect(self.vite_ws_url)

            # Start forwarding messages in both directions
            self.tasks.append(asyncio.create_task(self.forward_client_to_vite()))
            self.tasks.append(asyncio.create_task(self.forward_vite_to_client()))
        except Exception:
            logger.exception("Failed to connect to Vite WebSocket")
            await self.close()

    async def forward_client_to_vite(self):
        try:
            while True:
                message = await self.receive()
                if self.vite_ws:
                    if "text" in message:
                        await self.vite_ws.send(message["text"])
                    elif "bytes" in message:
                        await self.vite_ws.send(message["bytes"])
        except Exception:
            logger.debug("client→vite forwarding stopped", exc_info=True)

    async def forward_vite_to_client(self):
        try:
            async for message in self.vite_ws:
                if isinstance(message, str):
                    await self.send(text_data=message)
                else:
                    await self.send(bytes_data=message)
        except Exception:
            logger.debug("vite→client forwarding stopped", exc_info=True)

    async def disconnect(self, close_code):
        for task in self.tasks:
            task.cancel()
        if self.vite_ws:
            await self.vite_ws.close()
