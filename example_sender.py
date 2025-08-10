import requests
from configs.telegram_configs import telegram_infos

def send_telegram_message(token: str, chat_id: int, message: str) -> None:
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message
    }
    requests.post(url, data=payload, timeout=None)

send_telegram_message(
    token=telegram_infos["BOT_TOKEN"],
    chat_id=int(telegram_infos["CHAT_ID"]),
    message="Hello World!!!"
)
