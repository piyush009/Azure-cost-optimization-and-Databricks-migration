#!/bin/bash

# Script to create Event Hub matching Kafka topic name
# This ensures the Event Hub exists before deploying MM2 connector

set -e

# Configuration
RESOURCE_GROUP="RWG-ML-POC"
NAMESPACE="rwg-ml-poc"
TOPIC_NAME="tos.SparcsN4_T2.dbo.argo_carrier_visit"
PARTITION_COUNT=2
MESSAGE_RETENTION=1

echo "Creating Event Hub for topic: $TOPIC_NAME"
echo "=========================================="

# Check if Event Hub already exists
echo "Checking if Event Hub already exists..."
EXISTING=$(az eventhubs eventhub show \
  --resource-group $RESOURCE_GROUP \
  --namespace-name $NAMESPACE \
  --name $TOPIC_NAME \
  2>/dev/null || echo "not found")

if [ "$EXISTING" != "not found" ]; then
    echo "✓ Event Hub '$TOPIC_NAME' already exists"
    echo "$EXISTING" | jq '.'
else
    echo "Creating Event Hub..."
    az eventhubs eventhub create \
      --resource-group $RESOURCE_GROUP \
      --namespace-name $NAMESPACE \
      --name "$TOPIC_NAME" \
      --partition-count $PARTITION_COUNT \
      --message-retention $MESSAGE_RETENTION
    
    echo "✓ Event Hub created successfully!"
fi

# Get connection string
echo ""
echo "Getting connection string..."
CONNECTION_STRING=$(az eventhubs namespace authorization-rule keys list \
  --resource-group $RESOURCE_GROUP \
  --namespace-name $NAMESPACE \
  --name RootManageSharedAccessKey \
  --query primaryConnectionString \
  --output tsv)

echo "Connection String:"
echo "$CONNECTION_STRING"
echo ""
echo "Add this to your MM2 connector configuration as <EVENTHUB_CONNECTION_STRING>"

