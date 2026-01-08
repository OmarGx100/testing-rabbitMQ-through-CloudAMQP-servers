import pika
import time 
import os

# you first need to get the mq server URL from the environment variables
rabbitmq_server = os.environ["rabbitmq_secert_key"]

# Connecting to the server
connection = pika.BlockingConnection(pika.URLParameters(rabbitmq_server))

# Creating channel to send data through
channel = connection.channel()

# creating a queue that we will then publish into called 'hello'
channel.queue_declare(queue='hello')

print("Sending data to the queue....")
time.sleep(1)
try:
    counter = 0
    while counter <= 33:
        counter += 1
        message = f'الله اكبر عليككككككك'
        channel.basic_publish(exchange='',
                            routing_key='hello',
                        body=message)
        print(f"Successfully published message : {message}")
        time.sleep(5)
        
    connection.close()
except Exception as e:
    print(f"An Error ocurred while sending the message to the queue : {e}")



