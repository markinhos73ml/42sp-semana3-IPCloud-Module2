#!/bin/bash

source ../dev.env

echo "Listando filas SQS no LocalStack..."

aws --endpoint-url=${AWS_ENDPOINT_URL} \
    sqs list-queues