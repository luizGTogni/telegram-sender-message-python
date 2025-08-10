import requests
from configs.telegram_configs import telegram_infos

def send_message(message: str) -> None:
    token = telegram_infos["BOT_TOKEN"]
    chat_id = telegram_infos["CHAT_ID"]

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message
    }
    requests.post(url, data=payload, timeout=None)
