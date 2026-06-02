import json

from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async

from .models import Room, Message


class ChatConsumer(AsyncWebsocketConsumer):

    async def connect(self):

        self.room_name = self.scope["url_route"]["kwargs"]["room_name"]
        self.room_group_name = f"chat_{self.room_name}"

        print("CONNECTED TO:", self.room_name)

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):

        print("DISCONNECTED")

        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):

        print("RECEIVED:", text_data)

        data = json.loads(text_data)

        message = data.get("message")

        if message:

            await self.save_message(message)

            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    "type": "chat_message",
                    "message": message,
                    "username": self.scope["user"].username
                }
            )

    async def chat_message(self, event):

        print("SENDING:", event["message"])

        await self.send(
            text_data=json.dumps({
                "message": event["message"],
                "username": event["username"]
            })
        )

    @database_sync_to_async
    def save_message(self, message):

        room, created = Room.objects.get_or_create(
            name=self.room_name
        )

        Message.objects.create(
            room=room,
            user=self.scope["user"],
            content=message
        )