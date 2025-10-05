import requests
from bs4 import BeautifulSoup
import asyncio
from celery import shared_task
from .telegram_bot import send_message  # твоя асинхронная функция отправки сообщений

EXCHANGE_RATE_URL = 'https://minfin.com.ua/currency/'

def get_usd_rate():
    """
    Парсер курса USD с сайта Минфин.
    """
    response = requests.get(EXCHANGE_RATE_URL)
    soup = BeautifulSoup(response.text, 'html.parser')
    rows = soup.find_all('div', class_='currency-row')
    for row in rows:
        if 'USD' in row.text:
            span = row.find('span', class_='value')
            if span:
                return span.get_text(strip=True)
    return None


@shared_task
def auto_send_usd_rate(chat_id: int):
    """
    Фоновая задача Celery: отправка курса USD пользователю в Telegram.
    """
    rate = get_usd_rate()
    if not rate:
        return  # если не нашли курс, просто выходим

    # Асинхронно отправляем сообщение
    asyncio.run(send_message(chat_id, f"Курс USD: {rate} UAH"))
