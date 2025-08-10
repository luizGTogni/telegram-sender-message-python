import json
import pika
from pika.adapters.blocking_connection import BlockingChannel
from configs.rabbitmq_configs import rabbitmq_infos

class RabbitMQPublisher:
    def __init__(self) -> None:
        self.__host = rabbitmq_infos["RABBITMQ_HOST"]
        self.__port = rabbitmq_infos["RABBITMQ_PORT"]
        self.__username = rabbitmq_infos["RABBITMQ_USERNAME"]
        self.__password = rabbitmq_infos["RABBITMQ_PASSWORD"]
        self.__exchange = "my_exchange"
        self.__routing_key = ""
        self.__channel = self.create_channel()

    def create_channel(self) -> BlockingChannel:
        connection_parameters = pika.ConnectionParameters(
            host=self.__host,
            port=self.__port,
            credentials=pika.PlainCredentials(
                username=self.__username,
                password=self.__password
            )
        )
        channel = pika.BlockingConnection(connection_parameters).channel()
        return channel

    def send_message(self, body: dict) -> None:
        self.__channel.basic_publish(
            exchange=self.__exchange,
            routing_key=self.__routing_key,
            body=json.dumps(body),
            properties=pika.BasicProperties(
                delivery_mode=2
            )
        )

rabbitmq_publisher = RabbitMQPublisher()
rabbitmq_publisher.send_message({ "msg": "I'm here in the consumer" })
