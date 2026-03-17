import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.queue_declare(queue='urls')

seed_urls = ["https://www.unishivaji.ac.in/"]


for url in seed_urls:
    channel.basic_publish(exchange='', routing_key='urls', body=url)
    print("Sent:", url)

connection.close()
