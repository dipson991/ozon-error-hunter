
import os
import json
import urllib.request

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

message = (
    "🚀 Ozon Error Hunter подключён!\n\n"
    "✅ Telegram работает.\n"
    "✅ Облачный запуск работает.\n\n"
    "Следующий этап — подключение поиска "
    "аномальных цен Ozon."
)

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

data = json.dumps({
    "chat_id": CHAT_ID,
    "text": message
}).encode("utf-8")

request = urllib.request.Request(
    url,
    data=data,
    headers={"Content-Type": "application/json"},
    method="POST"
)

with urllib.request.urlopen(request, timeout=20) as response:
    result = json.loads(response.read())

if not result.get("ok"):
    raise RuntimeError("Telegram не подтвердил отправку")

print("Сообщение успешно отправлено!")
