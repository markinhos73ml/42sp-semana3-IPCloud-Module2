#!/bin/bash
# Script para receber até 3 mensagens da fila SQS no LocalStack

source ../dev.env

QUEUE_NAME="42sp-amorgon--queue.fifo"

echo "Recuperando até 3 mensagens da fila '${QUEUE_NAME}'..."

QUEUE_URL=$(aws --endpoint-url=${AWS_ENDPOINT_URL} sqs get-queue-url --queue-name ${QUEUE_NAME} --query 'QueueUrl' --output text)

aws --endpoint-url=${AWS_ENDPOINT_URL} \
    sqs receive-message \
    --queue-url "${QUEUE_URL}" \
    --max-number-of-messages 3