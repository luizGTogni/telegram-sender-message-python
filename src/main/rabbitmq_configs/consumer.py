import json
import pika
from pika.adapters.blocking_connection import BlockingChannel
from configs.rabbitmq_configs import rabbitmq_infos

def rabbitmq_callback(ch, method, properties, body) -> None:
    message = body.decode("utf-8")
    formatted_message = json.loads(message)
    print(formatted_message)

class RabbitMQConsumer:
    def __init__(self) -> None:
        self.__host = rabbitmq_infos["RABBITMQ_HOST"]
        self.__port = rabbitmq_infos["RABBITMQ_PORT"]
        self.__username = rabbitmq_infos["RABBITMQ_USERNAME"]
        self.__password = rabbitmq_infos["RABBITMQ_PASSWORD"]
        self.__queue = "my_queue"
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
        channel.queue_declare(
            queue=self.__queue,
            durable=True
        )
        channel.basic_consume(
            queue=self.__queue,
            auto_ack=True,
            on_message_callback=rabbitmq_callback
        )
        return channel

    def start(self) -> None:
        print("Connected to RabbitMQ")
        self.__channel.start_consuming()
