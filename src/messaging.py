# cerinta Bonus I: publicare mesaje in RabbitMQ
import pika
import os
import json

RABBIT_URL = os.getenv("RABBITMQ_URL", "amqp://guest:guest@rabbitmq:5672/")

def publish_request(operation: str, payload: dict, result):
    """mesaj cu detalii request trimis in RabbitMQ"""
    params = pika.URLParameters(RABBIT_URL)
    connection = pika.BlockingConnection(params)
    channel = connection.channel()
    channel.queue_declare(queue='math_requests', durable=True)
    message = {
        "operation": operation,
        "input": payload,
        "result": result,
        "timestamp": payload.get("timestamp")  
    }
    channel.basic_publish(
        exchange='',
        routing_key='math_requests',
        body=json.dumps(message),
        properties=pika.BasicProperties(
            delivery_mode=2, 
        )
    )
    connection.close()
