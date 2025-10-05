import os
import sys
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
import tweepy
import django

# --- Настройки Django ---
BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'scrapbot.scrapbot.settings')
django.setup()

# --- Загружаем .env ---
load_dotenv(dotenv_path="D:\\scrapbot2\\.env")

TOKEN = os.getenv("TOKEN")
TWITTER_API_KEY = os.getenv("TWITTER_API_KEY")
TWITTER_API_SECRET = os.getenv("TWITTER_API_SECRET")
TWITTER_ACCESS_TOKEN = os.getenv("TWITTER_ACCESS_TOKEN")
TWITTER_ACCESS_TOKEN_SECRET = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")

if not all([TWITTER_API_KEY, TWITTER_API_SECRET, TWITTER_ACCESS_TOKEN, TWITTER_ACCESS_TOKEN_SECRET]):
    raise ValueError("❌ Не найдены все ключи Twitter в .env")
if TOKEN is None:
    raise ValueError("TOKEN не найден! Проверь .env файл.")

# --- Инициализация Twitter ---
auth = tweepy.OAuth1UserHandler(
    TWITTER_API_KEY,
    TWITTER_API_SECRET,
    TWITTER_ACCESS_TOKEN,
    TWITTER_ACCESS_TOKEN_SECRET
)
twitter_client = tweepy.API(auth)

# --- Инициализация Telegram ---
bot = Bot(token=TOKEN)
dp = Dispatcher()

# --- Клавиатура ---
start_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="📈 Курс валют", callback_data="get_rate"),
            InlineKeyboardButton(text="🔔 Подписаться", callback_data="subscribe"),
        ],
        [
            InlineKeyboardButton(text="❌ Отписаться", callback_data="unsubscribe"),
        ]
    ]
)

# --- Хэндлеры ---
@dp.message(F.text == "/start")
async def start_handler(message: Message):
    await message.answer("Привет! Я бот для публикации курса валют 💸", reply_markup=start_kb)

@dp.callback_query(F.data == "get_rate")
async def callback_rate(callback: CallbackQuery):
    tweet_text = "Курс валют: 1 USD = 36.00 UAH"
    try:
        twitter_client.update_status(tweet_text)
        await callback.message.answer(f"✅ Курс опубликован в Twitter!\n\n{tweet_text}")
    except Exception as e:
        await callback.message.answer(f"❌ Ошибка при публикации в Twitter:\n{e}")
    await callback.answer()

@dp.callback_query(F.data == "subscribe")
async def subscribe_handler(callback: CallbackQuery):
    await callback.message.answer("🔔 Подписка активирована!")
    await callback.answer()

@dp.callback_query(F.data == "unsubscribe")
async def unsubscribe_handler(callback: CallbackQuery):
    await callback.message.answer("❌ Подписка отменена.")
    await callback.answer()

# --- Запуск ---
async def main():
    print("Бот запущен ✅")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
