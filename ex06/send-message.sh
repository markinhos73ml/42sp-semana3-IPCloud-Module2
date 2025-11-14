#!/bin/bash

source ../dev.env

QUEUE_NAME="42sp-amorgon--queue.fifo"

MESSAGE_BODY="Olá SQS!"

MESSAGE_GROUP_ID="grupo-principal"

echo "Enviando mensagem para a fila '${QUEUE_NAME}'..."

QUEUE_URL=$(aws --endpoint-url=${AWS_ENDPOINT_URL} sqs get-queue-url --queue-name ${QUEUE_NAME} --output text --query 'QueueUrl')

aws --endpoint-url=${AWS_ENDPOINT_URL} \
    sqs send-message \
    --queue-url "${QUEUE_URL}" \
    --message-body "${MESSAGE_BODY}" \
    --message-group-id "${MESSAGE_GROUP_ID}"

if [ $? -eq 0 ]; then
  echo "Mensagem enviada com sucesso!"
else
  echo "Falha ao enviar a mensagem."
fi