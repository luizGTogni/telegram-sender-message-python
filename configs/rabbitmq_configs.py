import os

rabbitmq_infos = {
    "RABBITMQ_HOST": os.getenv("RABBITMQ_HOST"),
    "RABBITMQ_PORT": os.getenv("RABBITMQ_PORT"),
    "RABBITMQ_USERNAME": os.getenv("RABBITMQ_USERNAME"),
    "RABBITMQ_PASSWORD": os.getenv("RABBITMQ_PASSWORD")
}
