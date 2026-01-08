import pika
import time 
import sys
import os



def main():

    rabbitmq_server = os.environ['rabbitmq_secert_key']
    connection = pika.BlockingConnection(pika.URLParameters(rabbitmq_server))
    channel = connection.channel()
    channel.queue_declare(queue='hello')


    def on_revcieve_message(ch, method, properties, body):
        message = body.decode("utf-8")
        print(f" [x] Received {message}")

    channel.basic_consume(queue='hello', on_message_callback=on_revcieve_message, auto_ack=True)

    print(' [*] Waiting for messages. To exit press CTRL+C')
    channel.start_consuming()

if __name__ == "__main__":

    try:
        main()
    except KeyboardInterrupt:
        print('Interrupted')
    try:
        sys.exit(0)
    except SystemExit:
        os._exit(0)