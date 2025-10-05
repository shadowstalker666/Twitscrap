import requests
from bs4 import BeautifulSoup
import asyncio
from celery import shared_task
from aiogram import Bot
from dotenv import load_dotenv
import os
from .tasks_utils import rate_handler  # импортируем функцию хэндлера
from aiogram.types import Message

load_dotenv()
TOKEN = os.getenv("TOKEN")
bot = Bot(token=TOKEN)

@shared_task
def auto_send_rates(chat_id: int):
    """
    Автоматическая отправка курсов USD и EUR в Telegram.
    """
    # Создаём фейковое сообщение для передачи в rate_handler
    class DummyMessage:
        def __init__(self, chat_id):
            self.chat = type('Chat', (), {'id': chat_id})()
        async def reply(self, text):
            await bot.send_message(chat_id, text)

    message = DummyMessage(chat_id)
    
    # Запускаем асинхронно rate_handler
    asyncio.run(rate_handler(message))
