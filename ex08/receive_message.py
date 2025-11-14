#!/usr/bin/env python3
import os
import sys
import time
import boto3
from botocore.exceptions import ClientError


def main():
    if len(sys.argv) != 2:
        print("Uso: python receive_messages.py <QUEUE_URL>")
        sys.exit(1)

    queue_url = sys.argv[1]

    sqs = boto3.client(
        "sqs"
    )

    print(f"Lendo mensagens da fila: {queue_url}")
    print("Pressione Ctrl+C para sair.\n")

    try:
        while True:
            try:
                response = sqs.receive_message(
                    QueueUrl=queue_url,
                    MaxNumberOfMessages=3,
                    WaitTimeSeconds=5,
                )

                messages = response.get("Messages", [])
                if not messages:
                    print("Aguardando mensagens...")
                else:
                    for msg in messages:
                        body = msg["Body"]
                        receipt_handle = msg["ReceiptHandle"]

                        print("Mensagem recebida: {'message': '" + body + "'}")

                        sqs.delete_message(
                            QueueUrl=queue_url,
                            ReceiptHandle=receipt_handle
                        )

            except ClientError as e:
                print(f"Erro ao ler mensagens: {e}")

            time.sleep(10)

    except KeyboardInterrupt:
        print("Execução interrompida pelo usuário.")


if __name__ == "__main__":
    main()
