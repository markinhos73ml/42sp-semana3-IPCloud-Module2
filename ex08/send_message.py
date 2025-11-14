#!/usr/bin/env python3
import os
import sys
import boto3
import uuid

def main():
    if len(sys.argv) != 3:
        print("Uso: python send_to_queue.py <QUEUE_URL> <MENSAGEM>")
        sys.exit(1)

    queue_url = sys.argv[1]
    message_body = sys.argv[2]

    sqs = boto3.client(
        "sqs"
    )

    sqs.send_message(
        QueueUrl=queue_url,
        MessageBody=message_body,
        MessageGroupId="grupo-principal",
        MessageDeduplicationId = str(uuid.uuid4())
    )


if __name__ == "__main__":
    main()
