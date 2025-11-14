#!/bin/bash

QUEUE_NAME="42sp-amorgon--queue.fifo"

source ../dev.env

echo "Criando fila SQS '${QUEUE_NAME}' no LocalStack..."

aws --endpoint-url=${AWS_ENDPOINT_URL} \
    --region ${AWS_DEFAULT_REGION} \
    sqs create-queue \
    --queue-name ${QUEUE_NAME} \
    --attributes FifoQueue=true,ContentBasedDeduplication=true

if [ $? -eq 0 ]; then
  echo "Fila '${QUEUE_NAME}' criada com sucesso!"
else
  echo "Falha ao criar a fila."
fi