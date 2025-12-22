# Kafka to Azure Event Hubs Migration - CDC Data Streaming

This guide shows how to stream CDC (Change Data Capture) data from your Kafka cluster to Azure Event Hubs using MirrorMaker 2.

## Your Setup

- **Source Kafka**: `rwg-dev-kafka.avlino.az` (on-premises/self-hosted)
- **Source Topic**: `tos.SparcsN4_T2.dbo.argo_carrier_visit` (SQL Server CDC via Debezium)
- **Target Event Hubs**: `rwg-ml-poc.servicebus.windows.net:9093`
- **Data Type**: CDC events from SQL Server (Debezium format)

## Architecture

```
┌─────────────────────────┐         ┌──────────────────┐         ┌─────────────────────┐
│  Source Kafka Cluster  │         │  MirrorMaker 2    │         │  Azure Event Hubs   │
│  rwg-dev-kafka.avlino  │────────▶│  Connector        │────────▶│  rwg-ml-poc         │
│                         │         │  (Kafka Connect)  │         │                     │
│  Topic:                 │         │                   │         │  Event Hub:          │
│  argo_carrier_visit     │         │                   │         │  argo_carrier_visit  │
└─────────────────────────┘         └──────────────────┘         └─────────────────────┘
```

## Prerequisites

1. ✅ **Azure Event Hubs Namespace**: `rwg-ml-poc` (already created, Kafka enabled)
2. ✅ **Kafka Connect Cluster**: Running at `rwg-dev-kafka.avlino.az:8010`
3. ✅ **Source Topic**: `tos.SparcsN4_T2.dbo.argo_carrier_visit` exists in source Kafka
4. ⚠️ **Event Hub**: Needs to be created (matching topic name)

## Step 1: Create Event Hub

The Event Hub name must match your Kafka topic name. Run one of these scripts:

### PowerShell (Windows)
```powershell
.\create-eventhub.ps1
```

### Bash (Linux/Mac)
```bash
chmod +x create-eventhub.sh
./create-eventhub.sh
```

Or manually via Azure CLI:
```bash
az eventhubs eventhub create \
  --resource-group RWG-ML-POC \
  --namespace-name rwg-ml-poc \
  --name "tos.SparcsN4_T2.dbo.argo_carrier_visit" \
  --partition-count 2 \
  --message-retention 1
```

## Step 2: Get Event Hubs Connection String

```bash
az eventhubs namespace authorization-rule keys list \
  --resource-group RWG-ML-POC \
  --namespace-name rwg-ml-poc \
  --name RootManageSharedAccessKey \
  --query primaryConnectionString \
  --output tsv
```

The connection string format will be:
```
Endpoint=sb://rwg-ml-poc.servicebus.windows.net/;SharedAccessKeyName=RootManageSharedAccessKey;SharedAccessKey=...
```

## Step 3: Configure MM2 Connector

1. **Edit `mm2-connector-config.json`** and replace placeholders:

```json
{
  "name": "kafka-to-eventhub-mm2",
  "config": {
    "connector.class": "org.apache.kafka.connect.mirror.MirrorSourceConnector",
    "tasks.max": "1",
    "source.cluster.alias": "source",
    "target.cluster.alias": "target",
    "topics": "tos.SparcsN4_T2.dbo.argo_carrier_visit",
    "source.bootstrap.servers": "rwg-dev-kafka.avlino.az:9092",
    "source.security.protocol": "PLAINTEXT",
    
    "target.bootstrap.servers": "rwg-ml-poc.servicebus.windows.net:9093",
    "target.security.protocol": "SASL_SSL",
    "target.sasl.mechanism": "PLAIN",
    "target.sasl.jaas.config": "org.apache.kafka.common.security.plain.PlainLoginModule required username=\"$ConnectionString\" password=\"<YOUR_CONNECTION_STRING_HERE>\";",
    "target.client.dns.lookup": "use_all_dns_ips",
    
    "replication.policy.class": "org.apache.kafka.connect.mirror.IdentityReplicationPolicy"
  }
}
```

**Replace:**
- `<YOUR_CONNECTION_STRING_HERE>` with the connection string from Step 2
- `source.bootstrap.servers` with your actual Kafka broker address (if different)

## Step 4: Deploy MM2 Connector

### Option A: Using akHQ.IO UI

1. Navigate to **Connects** → **kafka-connect-1** in akHQ.IO
2. Click **New Connector**
3. Paste the JSON configuration from `mm2-connector-config.json`
4. Click **Create**

### Option B: Using REST API

```bash
curl -X POST http://rwg-dev-kafka.avlino.az:8083/connectors \
  -H "Content-Type: application/json" \
  -d @mm2-connector-config.json
```

### Option C: Using PowerShell

```powershell
$config = Get-Content mm2-connector-config.json -Raw | ConvertFrom-Json
Invoke-RestMethod -Uri "http://rwg-dev-kafka.avlino.az:8083/connectors" `
  -Method Post `
  -ContentType "application/json" `
  -Body ($config | ConvertTo-Json -Depth 10)
```

## Step 5: Verify Deployment

### Check Connector Status

```bash
curl http://rwg-dev-kafka.avlino.az:8083/connectors/kafka-to-eventhub-mm2/status
```

Or in akHQ.IO: **Connects** → **kafka-connect-1** → **kafka-to-eventhub-mm2**

Expected status: `"state": "RUNNING"`

### Monitor in Azure Portal

1. Navigate to **Event Hubs Namespace** → **rwg-ml-poc**
2. Select **Event Hub** → `tos.SparcsN4_T2.dbo.argo_carrier_visit`
3. Check **Metrics**:
   - **Incoming Messages**: Should show activity
   - **Incoming Bytes**: Data volume

### Test with Consumer

Create a test consumer to verify data is arriving:

```python
from kafka import KafkaConsumer
import json

# Event Hubs connection
namespace = "rwg-ml-poc"
eventhub_name = "tos.SparcsN4_T2.dbo.argo_carrier_visit"
connection_string = "Endpoint=sb://rwg-ml-poc.servicebus.windows.net/;SharedAccessKeyName=RootManageSharedAccessKey;SharedAccessKey=YOUR_KEY;EntityPath=tos.SparcsN4_T2.dbo.argo_carrier_visit"

consumer = KafkaConsumer(
    eventhub_name,
    bootstrap_servers=f"{namespace}.servicebus.windows.net:9093",
    security_protocol='SASL_SSL',
    sasl_mechanism='PLAIN',
    sasl_plain_username='$ConnectionString',
    sasl_plain_password=connection_string,
    group_id='test-consumer-group',
    auto_offset_reset='latest',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

print("Waiting for messages...")
for message in consumer:
    print(f"Received: {message.value}")
    break  # Exit after first message
```

## Configuration Details

### Source Configuration (Your Kafka)
- **Bootstrap Servers**: `rwg-dev-kafka.avlino.az:9092` (adjust if needed)
- **Security Protocol**: `PLAINTEXT` (change to `SASL_SSL` if your Kafka requires authentication)
- **Topic**: `tos.SparcsN4_T2.dbo.argo_carrier_visit`

### Target Configuration (Event Hubs)
- **Bootstrap Servers**: `rwg-ml-poc.servicebus.windows.net:9093`
- **Security Protocol**: `SASL_SSL` (required for Event Hubs)
- **SASL Mechanism**: `PLAIN`
- **Connection String**: Use as password in JAAS config

### Replication Policy
- **IdentityReplicationPolicy**: Keeps the same topic name in target
- Event Hub name will be: `tos.SparcsN4_T2.dbo.argo_carrier_visit`

## Troubleshooting

### Issue: Connector fails to start

**Check:**
1. Event Hub exists with correct name
2. Connection string is valid
3. Network connectivity to Event Hubs (port 9093)
4. Kafka Connect has MM2 plugin installed

**Solution:**
```bash
# Check connector logs
curl http://rwg-dev-kafka.avlino.az:8083/connectors/kafka-to-eventhub-mm2/status

# Check connector tasks
curl http://rwg-dev-kafka.avlino.az:8083/connectors/kafka-to-eventhub-mm2/tasks
```

### Issue: No messages arriving in Event Hubs

**Check:**
1. Source topic has messages
2. Connector is running (status = RUNNING)
3. Check replication lag in MM2 internal topics
4. Verify Event Hubs metrics show incoming messages

**Solution:**
```bash
# Check if source topic has messages
# Use akHQ.IO to view topic data

# Check connector metrics
curl http://rwg-dev-kafka.avlino.az:8083/connectors/kafka-to-eventhub-mm2/status | jq '.tasks[0]'
```

### Issue: Authentication failed

**Error**: `SASL authentication failed`

**Solution:**
- Verify connection string format
- Ensure connection string includes `EntityPath` if needed
- Check SAS key has Send/Listen permissions

### Issue: Topic name mismatch

**Error**: `Topic does not exist`

**Solution:**
- Event Hub name must exactly match Kafka topic name
- Case-sensitive
- Create Event Hub if it doesn't exist

## Monitoring

### Azure Event Hubs Metrics

Monitor in Azure Portal:
- **Incoming Messages**: Messages per second
- **Incoming Bytes**: Data volume
- **Throttled Requests**: Indicates throughput limits
- **Server Errors**: Connection/authentication issues

### MM2 Internal Topics

MM2 creates internal topics for tracking:
- `mm2-offsets.source.target.internal`
- `mm2-configs.source.target.internal`
- `mm2-status.source.target.internal`

Monitor these in akHQ.IO to check replication status.

## Performance Tuning

### Increase Throughput

For high-volume CDC streams:

```json
{
  "tasks.max": "4",  // Increase parallel tasks
  "replication.factor": "3"
}
```

### Adjust Event Hubs Throughput Units

If you see throttling:
1. Go to Azure Portal → Event Hubs Namespace
2. **Scale** → Increase **Throughput Units**
3. Or enable **Auto-inflate**

Current: 1 TU = 1MB/s ingress, 2MB/s egress

## Cost Considerations

**Current Setup:**
- Event Hubs Namespace: Standard tier
- Throughput Units: 1 ($30/month)
- Message Retention: 1 day (included)
- **Estimated Cost**: ~$30/month

**If scaling needed:**
- 2 TUs: $60/month
- 5 TUs: $150/month
- Enable Auto-inflate for automatic scaling

## Next Steps

1. ✅ Create Event Hub matching topic name
2. ✅ Deploy MM2 connector
3. ✅ Verify data replication
4. ⏭️ Monitor replication lag
5. ⏭️ Test downstream consumers
6. ⏭️ Plan migration of other topics (if needed)

## Additional Topics

If you need to replicate multiple topics:

```json
{
  "topics": "tos.SparcsN4_T2.dbo.argo_carrier_visit,tos.SparcsN4_T2.dbo.other_table"
}
```

Or use pattern matching:
```json
{
  "topics": "tos.SparcsN4_T2.dbo.*",
  "topics.exclude": ".*internal.*"
}
```

Remember to create Event Hubs for each topic name!

## Support

For issues:
1. Check connector status in akHQ.IO
2. Review Azure Event Hubs metrics
3. Check Kafka Connect logs
4. Verify network connectivity

