# Quick Start Guide - Stream Kafka to Event Hubs

This is a quick reference for streaming your CDC data from Kafka to Azure Event Hubs.

## Your Current Setup

- **Event Hubs Namespace**: `rwg-ml-poc.servicebus.windows.net:9093` ✅
- **Source Topic**: `tos.SparcsN4_T2.dbo.argo_carrier_visit` ✅
- **Kafka Connect**: `http://rwg-dev-kafka.avlino.az:8083` ✅

## 3-Step Setup

### Step 1: Create Event Hub (5 minutes)

```powershell
# Run this PowerShell script
.\create-eventhub.ps1
```

This creates an Event Hub named `tos.SparcsN4_T2.dbo.argo_carrier_visit` in your namespace.

### Step 2: Get Connection String (2 minutes)

```powershell
az eventhubs namespace authorization-rule keys list `
  --resource-group RWG-ML-POC `
  --namespace-name rwg-ml-poc `
  --name RootManageSharedAccessKey `
  --query primaryConnectionString `
  --output tsv
```

Copy the output - you'll need it in Step 3.

### Step 3: Deploy MM2 Connector (5 minutes)

1. **Edit `mm2-connector-config.json`**:
   - Replace `<EVENTHUB_CONNECTION_STRING>` with the connection string from Step 2
   - Verify `source.bootstrap.servers` matches your Kafka broker

2. **Deploy via akHQ.IO**:
   - Go to **Connects** → **kafka-connect-1**
   - Click **New Connector**
   - Paste the JSON from `mm2-connector-config.json`
   - Click **Create**

3. **Verify**:
   - Check connector status shows `RUNNING`
   - Check Azure Portal → Event Hubs → Metrics for incoming messages

## Verify It's Working

### Option 1: Azure Portal
1. Go to **Event Hubs Namespace** → **rwg-ml-poc**
2. Select **Event Hub** → `tos.SparcsN4_T2.dbo.argo_carrier_visit`
3. Check **Metrics** → **Incoming Messages** (should show activity)

### Option 2: Test Consumer

```python
from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "tos.SparcsN4_T2.dbo.argo_carrier_visit",
    bootstrap_servers="rwg-ml-poc.servicebus.windows.net:9093",
    security_protocol='SASL_SSL',
    sasl_mechanism='PLAIN',
    sasl_plain_username='$ConnectionString',
    sasl_plain_password='YOUR_CONNECTION_STRING_HERE',
    group_id='test-consumer',
    auto_offset_reset='latest',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

print("Waiting for messages...")
for message in consumer:
    print(f"✓ Received: {message.value}")
    break
```

## Troubleshooting

**Connector not running?**
- Check Event Hub exists with correct name
- Verify connection string format
- Check Kafka Connect logs

**No messages arriving?**
- Verify source topic has messages
- Check connector status = RUNNING
- Verify network connectivity (port 9093)

**Need help?**
- See full [README.md](README.md) for detailed troubleshooting
- Check connector status in akHQ.IO
- Review Azure Event Hubs metrics

## Next Steps

Once streaming is working:
1. Monitor replication lag
2. Test downstream consumers
3. Add more topics if needed
4. Optimize throughput units based on volume

