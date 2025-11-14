#!/usr/bin/env python3
import os
import sys
import boto3

def main():
    if len(sys.argv) != 3:
        print("Uso: python send_to_queue.py <QUEUE_URL> <MENSAGEM>")
        sys.exit(1)

    queue_url = sys.argv[1]
    message_body = sys.argv[2]

    endpoint_url = os.getenv("AWS_ENDPOINT_URL", "http://localhost:4566")
    region_name = os.getenv("AWS_DEFAULT_REGION", "us-east-1")
    aws_access_key_id = os.getenv("AWS_ACCESS_KEY_ID", "dummy")
    aws_secret_access_key = os.getenv("AWS_SECRET_ACCESS_KEY", "dummy")

    sqs = boto3.client(
        "sqs",
        endpoint_url=endpoint_url,
        region_name=region_name,
        aws_access_key_id=aws_access_key_id,
        aws_secret_access_key=aws_secret_access_key,
    )

    sqs.send_message(
        QueueUrl=queue_url,
        MessageBody=message_body,
        MessageGroupId="grupo-principal"
    )


if __name__ == "__main__":
    main()
