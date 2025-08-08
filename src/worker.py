# afiseaza in consola mesajele primite de la RabbitMQ

import pika
import json

def callback(ch, method, properties, body):
    data = json.loads(body)
    print("AM PRIMIT:", data)
    ch.basic_ack(delivery_tag=method.delivery_tag)

def main():
    params = pika.URLParameters("amqp://guest:guest@rabbitmq:5672/")
    connection = pika.BlockingConnection(params)
    channel = connection.channel()
    channel.queue_declare(queue='math_requests', durable=True)
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume('math_requests', callback)
    print("Astept mesaje...")
    channel.start_consuming()

if __name__ == '__main__':
    main()
