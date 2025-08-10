import json
from src.drivers import telegram_sender

def rabbitmq_callback(ch, method, properties, body) -> None:
    body_decoded = body.decode("utf-8")
    formatted_message = json.loads(body_decoded)
    telegram_message = formatted_message["msg"]
    telegram_sender.send_message(telegram_message)
