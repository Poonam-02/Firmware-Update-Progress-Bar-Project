# deploy/consumers.py

import asyncio
import json
from channels.generic.websocket import AsyncWebsocketConsumer

class DeploymentConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        await self.accept()
        print("WebSocket Connected")
        self.progress_task = asyncio.create_task(self.send_progress())

    async def disconnect(self, close_code):
        print("WebSocket Disconnected")
        if hasattr(self, "progress_task"):
            self.progress_task.cancel()

    async def send_progress(self):
        try:
            for percent in range(0, 101, 20):
                await asyncio.sleep(2)
                print("Sending:", percent)
                await self.send(text_data=json.dumps({
                    "percentage": percent
                }))
        except asyncio.CancelledError:
            pass