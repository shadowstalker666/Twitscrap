from aiogram import types
from aiogram.dispatcher import Dispatcher
from .tasks_utils import get_usd_rate
from .models import Subscriber
from django.db import IntegrityError

async def start_handler(message: types.Message):
    await message.reply("Привет! Пиши /subscribe чтобы подписаться на автообновления курса, /unsubscribe — чтобы отписаться, /rate — узнать сейчас.")

async def rate_handler(message: types.Message):
    rate = get_usd_rate()
    if rate:
        await message.reply(f"💱 Курс USD: {rate} грн")
    else:
        await message.reply("Не удалось получить курс 😔")

async def subscribe_handler(message: types.Message):
    chat_id = message.chat.id
    try:
        Subscriber.objects.create(chat_id=chat_id)
        await message.reply("✅ Подписка оформлена. Буду присылать курс периодически.")
    except IntegrityError:
        await message.reply("Ты и так уже подписан(а).")
    except Exception as e:
        await message.reply(f"Ошибка при подписке: {e}")

async def unsubscribe_handler(message: types.Message):
    chat_id = message.chat.id
    deleted, _ = Subscriber.objects.filter(chat_id=chat_id).delete()
    if deleted:
        await message.reply("✅ Отписался(ась).")
    else:
        await message.reply("Ты не был(а) в подписчиках.")
