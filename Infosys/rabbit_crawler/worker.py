import pika, requests, os
from bs4 import BeautifulSoup
from urllib.parse import urljoin

os.makedirs("pages", exist_ok=True)

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

channel.queue_declare(queue='urls')

def callback(ch, method, properties, body):
    url = body.decode()
    print("Fetching:", url)

    try:
        r = requests.get(url, timeout=5)

        name = url.replace("https://", "").replace("/", "_")
        open(f"pages/{name}.html","w",encoding="utf8").write(r.text)

        soup = BeautifulSoup(r.text,"html.parser")

        for link in soup.find_all("a"):
            href = link.get("href")
            if href:
                full = urljoin(url, href)
                channel.basic_publish(exchange='', routing_key='urls', body=full)

    except:
        pass

channel.basic_consume(queue='urls', on_message_callback=callback, auto_ack=True)

print("Worker waiting...")
channel.start_consuming()
