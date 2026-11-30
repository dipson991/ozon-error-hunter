
import csv
import os
import requests

BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

THRESHOLD = 50

def send_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={
        "chat_id": CHAT_ID,
        "text": message
    }, timeout=20).raise_for_status()

with open("prices.csv", encoding="utf-8") as file:
    for item in csv.DictReader(file):
        reference = float(item["reference_price"])
        current = float(item["current_price"])

        if reference > 0:
            drop = (reference - current) / reference * 100

            if drop >= THRESHOLD:
                send_message(
                    "🚨 ЦЕНОВАЯ АНОМАЛИЯ!\n"
                    f"Товар: {item['product_name']}\n"
                    f"Обычная цена: {reference:.0f} ₽\n"
                    f"Текущая цена: {current:.0f} ₽\n"
                    f"Снижение: {drop:.0f}%\n"
                    f"{item['product_url']}"
                )

print("Проверка завершена")
