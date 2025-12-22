# Streaming Kafka Data Through Azure Event Hubs

This guide explains how to use Azure Event Hubs as a Kafka endpoint to stream Kafka data, enabling seamless migration from Kafka to Azure Event Hubs.

## Overview

Azure Event Hubs provides a **Kafka-compatible endpoint** that allows you to use existing Kafka applications with Event Hubs without changing your code. This is perfect for migrating Kafka workloads to Azure.

## Prerequisites

1. **Event Hubs Namespace** with Kafka enabled
2. **Event Hub** (topic) created in the namespace
3. **Connection String** or **SAS Key** for authentication
4. **Kafka Client Libraries** (Java, Python, .NET, etc.)

## Event Hubs Configuration for Kafka

### Required Settings

| Setting | Value | Why |
|---------|-------|-----|
| **Kafka Enabled** | `true` | Required to enable Kafka protocol |
| **SKU** | `Standard` or `Premium` | Basic tier doesn't support Kafka |
| **Namespace Name** | Your namespace name | Used as Kafka broker address |
| **Event Hub Name** | Your event hub name | Used as Kafka topic name |

### Connection Details

- **Bootstrap Servers**: `{namespace-name}.servicebus.windows.net:9093`
- **Topic Name**: Event Hub name
- **Port**: `9093` (TLS/SSL required)
- **Protocol**: `SASL_SSL`
- **SASL Mechanism**: `PLAIN`

## Connection String Format

```
Endpoint=sb://{namespace-name}.servicebus.windows.net/;SharedAccessKeyName={policy-name};SharedAccessKey={key};EntityPath={event-hub-name}
```

## Code Examples

### 1. Python (kafka-python library)

```python
from kafka import KafkaProducer, KafkaConsumer
from kafka.errors import KafkaError
import json

# Event Hubs connection details
namespace = "your-namespace-name"
eventhub_name = "data-ingestion"
sas_key_name = "RootManageSharedAccessKey"  # or your custom policy
sas_key = "your-shared-access-key"

# Bootstrap server
bootstrap_servers = f"{namespace}.servicebus.windows.net:9093"

# Producer Configuration
producer_config = {
    'bootstrap_servers': bootstrap_servers,
    'security_protocol': 'SASL_SSL',
    'sasl_mechanism': 'PLAIN',
    'sasl_plain_username': f'$ConnectionString',
    'sasl_plain_password': f'Endpoint=sb://{namespace}.servicebus.windows.net/;SharedAccessKeyName={sas_key_name};SharedAccessKey={sas_key};EntityPath={eventhub_name}',
    'value_serializer': lambda v: json.dumps(v).encode('utf-8')
}

# Create Producer
producer = KafkaProducer(**producer_config)

# Send Messages
def send_message(topic, message):
    try:
        future = producer.send(topic, message)
        record_metadata = future.get(timeout=10)
        print(f"Message sent to partition {record_metadata.partition}, offset {record_metadata.offset}")
    except KafkaError as e:
        print(f"Error sending message: {e}")

# Example usage
message = {
    "timestamp": "2025-01-01T12:00:00Z",
    "data": "sample data",
    "source": "kafka-producer"
}
send_message(eventhub_name, message)

# Consumer Configuration
consumer_config = {
    'bootstrap_servers': bootstrap_servers,
    'security_protocol': 'SASL_SSL',
    'sasl_mechanism': 'PLAIN',
    'sasl_plain_username': '$ConnectionString',
    'sasl_plain_password': f'Endpoint=sb://{namespace}.servicebus.windows.net/;SharedAccessKeyName={sas_key_name};SharedAccessKey={sas_key};EntityPath={eventhub_name}',
    'group_id': 'consumer-group-1',
    'auto_offset_reset': 'earliest',
    'value_deserializer': lambda m: json.loads(m.decode('utf-8'))
}

# Create Consumer
consumer = KafkaConsumer(eventhub_name, **consumer_config)

# Consume Messages
def consume_messages():
    try:
        for message in consumer:
            print(f"Received: {message.value}")
            print(f"Partition: {message.partition}, Offset: {message.offset}")
    except KeyboardInterrupt:
        print("Stopping consumer...")
    finally:
        consumer.close()

# Start consuming
consume_messages()
```

### 2. Java (Apache Kafka Client)

```java
import org.apache.kafka.clients.producer.*;
import org.apache.kafka.clients.consumer.*;
import org.apache.kafka.common.serialization.StringSerializer;
import org.apache.kafka.common.serialization.StringDeserializer;
import java.util.Properties;
import java.util.Collections;

public class EventHubsKafkaExample {
    
    private static final String NAMESPACE = "your-namespace-name";
    private static final String EVENTHUB_NAME = "data-ingestion";
    private static final String SAS_KEY_NAME = "RootManageSharedAccessKey";
    private static final String SAS_KEY = "your-shared-access-key";
    private static final String BOOTSTRAP_SERVERS = NAMESPACE + ".servicebus.windows.net:9093";
    
    // Producer Configuration
    public static Properties getProducerProperties() {
        Properties props = new Properties();
        props.put("bootstrap.servers", BOOTSTRAP_SERVERS);
        props.put("security.protocol", "SASL_SSL");
        props.put("sasl.mechanism", "PLAIN");
        props.put("sasl.jaas.config", 
            "org.apache.kafka.common.security.plain.PlainLoginModule required " +
            "username=\"$ConnectionString\" " +
            "password=\"Endpoint=sb://" + NAMESPACE + ".servicebus.windows.net/;" +
            "SharedAccessKeyName=" + SAS_KEY_NAME + ";" +
            "SharedAccessKey=" + SAS_KEY + ";" +
            "EntityPath=" + EVENTHUB_NAME + "\";");
        props.put("key.serializer", StringSerializer.class.getName());
        props.put("value.serializer", StringSerializer.class.getName());
        return props;
    }
    
    // Send Message
    public static void sendMessage(String message) {
        Producer<String, String> producer = new KafkaProducer<>(getProducerProperties());
        ProducerRecord<String, String> record = new ProducerRecord<>(EVENTHUB_NAME, message);
        
        producer.send(record, new Callback() {
            @Override
            public void onCompletion(RecordMetadata metadata, Exception exception) {
                if (exception != null) {
                    System.err.println("Error sending message: " + exception.getMessage());
                } else {
                    System.out.println("Message sent to partition " + metadata.partition() + 
                                     ", offset " + metadata.offset());
                }
            }
        });
        
        producer.flush();
        producer.close();
    }
    
    // Consumer Configuration
    public static Properties getConsumerProperties() {
        Properties props = new Properties();
        props.put("bootstrap.servers", BOOTSTRAP_SERVERS);
        props.put("security.protocol", "SASL_SSL");
        props.put("sasl.mechanism", "PLAIN");
        props.put("sasl.jaas.config", 
            "org.apache.kafka.common.security.plain.PlainLoginModule required " +
            "username=\"$ConnectionString\" " +
            "password=\"Endpoint=sb://" + NAMESPACE + ".servicebus.windows.net/;" +
            "SharedAccessKeyName=" + SAS_KEY_NAME + ";" +
            "SharedAccessKey=" + SAS_KEY + ";" +
            "EntityPath=" + EVENTHUB_NAME + "\";");
        props.put("group.id", "consumer-group-1");
        props.put("auto.offset.reset", "earliest");
        props.put("key.deserializer", StringDeserializer.class.getName());
        props.put("value.deserializer", StringDeserializer.class.getName());
        return props;
    }
    
    // Consume Messages
    public static void consumeMessages() {
        Consumer<String, String> consumer = new KafkaConsumer<>(getConsumerProperties());
        consumer.subscribe(Collections.singletonList(EVENTHUB_NAME));
        
        try {
            while (true) {
                ConsumerRecords<String, String> records = consumer.poll(100);
                for (ConsumerRecord<String, String> record : records) {
                    System.out.println("Received: " + record.value());
                    System.out.println("Partition: " + record.partition() + 
                                     ", Offset: " + record.offset());
                }
            }
        } finally {
            consumer.close();
        }
    }
    
    public static void main(String[] args) {
        // Send a test message
        sendMessage("Hello from Kafka producer!");
        
        // Consume messages
        consumeMessages();
    }
}
```

### 3. .NET (Confluent.Kafka)

```csharp
using Confluent.Kafka;
using System;
using System.Text.Json;

class Program
{
    private static string namespaceName = "your-namespace-name";
    private static string eventHubName = "data-ingestion";
    private static string sasKeyName = "RootManageSharedAccessKey";
    private static string sasKey = "your-shared-access-key";
    private static string bootstrapServers = $"{namespaceName}.servicebus.windows.net:9093";
    
    // Producer Configuration
    static ProducerConfig GetProducerConfig()
    {
        var connectionString = $"Endpoint=sb://{namespaceName}.servicebus.windows.net/;" +
                             $"SharedAccessKeyName={sasKeyName};" +
                             $"SharedAccessKey={sasKey};" +
                             $"EntityPath={eventHubName}";
        
        return new ProducerConfig
        {
            BootstrapServers = bootstrapServers,
            SecurityProtocol = SecurityProtocol.SaslSsl,
            SaslMechanism = SaslMechanism.Plain,
            SaslUsername = "$ConnectionString",
            SaslPassword = connectionString
        };
    }
    
    // Send Message
    static async Task SendMessageAsync(string message)
    {
        using var producer = new ProducerBuilder<string, string>(GetProducerConfig())
            .Build();
        
        try
        {
            var result = await producer.ProduceAsync(eventHubName, 
                new Message<string, string> { Value = message });
            
            Console.WriteLine($"Message sent to partition {result.Partition}, offset {result.Offset}");
        }
        catch (ProduceException<string, string> e)
        {
            Console.WriteLine($"Error sending message: {e.Error.Reason}");
        }
    }
    
    // Consumer Configuration
    static ConsumerConfig GetConsumerConfig()
    {
        var connectionString = $"Endpoint=sb://{namespaceName}.servicebus.windows.net/;" +
                             $"SharedAccessKeyName={sasKeyName};" +
                             $"SharedAccessKey={sasKey};" +
                             $"EntityPath={eventHubName}";
        
        return new ConsumerConfig
        {
            BootstrapServers = bootstrapServers,
            SecurityProtocol = SecurityProtocol.SaslSsl,
            SaslMechanism = SaslMechanism.Plain,
            SaslUsername = "$ConnectionString",
            SaslPassword = connectionString,
            GroupId = "consumer-group-1",
            AutoOffsetReset = AutoOffsetReset.Earliest
        };
    }
    
    // Consume Messages
    static void ConsumeMessages()
    {
        using var consumer = new ConsumerBuilder<string, string>(GetConsumerConfig())
            .Build();
        
        consumer.Subscribe(eventHubName);
        
        try
        {
            while (true)
            {
                var result = consumer.Consume(TimeSpan.FromSeconds(1));
                if (result != null)
                {
                    Console.WriteLine($"Received: {result.Message.Value}");
                    Console.WriteLine($"Partition: {result.Partition}, Offset: {result.Offset}");
                }
            }
        }
        catch (ConsumeException e)
        {
            Console.WriteLine($"Error consuming message: {e.Error.Reason}");
        }
        finally
        {
            consumer.Close();
        }
    }
    
    static async Task Main(string[] args)
    {
        // Send a test message
        await SendMessageAsync("Hello from .NET Kafka producer!");
        
        // Consume messages
        ConsumeMessages();
    }
}
```

## Configuration Steps

### Step 1: Create Event Hubs Namespace with Kafka Enabled

```bash
# Using Azure CLI
az eventhubs namespace create \
  --resource-group rg-databricks-migration-poc \
  --name evhns-poc \
  --location westeurope \
  --sku Standard \
  --enable-kafka true
```

### Step 2: Create Event Hub (Kafka Topic)

```bash
# Create Event Hub
az eventhubs eventhub create \
  --resource-group rg-databricks-migration-poc \
  --namespace-name evhns-poc \
  --name data-ingestion \
  --partition-count 2 \
  --message-retention 1
```

### Step 3: Get Connection String

```bash
# Get connection string
az eventhubs namespace authorization-rule keys list \
  --resource-group rg-databricks-migration-poc \
  --namespace-name evhns-poc \
  --name RootManageSharedAccessKey
```

### Step 4: Configure Kafka Client

Use the connection details:
- **Bootstrap Servers**: `{namespace-name}.servicebus.windows.net:9093`
- **Topic**: Event Hub name
- **Security**: SASL_SSL with PLAIN mechanism
- **Connection String**: Use as SASL password

## Key Differences from Standard Kafka

| Aspect | Standard Kafka | Azure Event Hubs (Kafka) |
|--------|---------------|-------------------------|
| **Bootstrap Servers** | `localhost:9092` | `{namespace}.servicebus.windows.net:9093` |
| **Port** | `9092` (plain) or `9093` (SSL) | `9093` (SSL required) |
| **Authentication** | SASL/PLAIN, SSL | SASL/PLAIN with connection string |
| **Topic Name** | Any name | Event Hub name |
| **Consumer Groups** | Standard | Event Hub consumer groups |
| **Partitions** | Configurable | Event Hub partitions |

## Best Practices

### 1. Connection String Management
- **PoC**: Use connection string directly
- **Production**: Use Azure Key Vault or Managed Identity
- **Never commit** connection strings to code repositories

### 2. Error Handling
```python
# Implement retry logic
from kafka import KafkaProducer
from kafka.errors import KafkaError
import time

def send_with_retry(producer, topic, message, max_retries=3):
    for attempt in range(max_retries):
        try:
            future = producer.send(topic, message)
            return future.get(timeout=10)
        except KafkaError as e:
            if attempt == max_retries - 1:
                raise
            time.sleep(2 ** attempt)  # Exponential backoff
```

### 3. Batch Processing
```python
# Batch messages for better throughput
producer = KafkaProducer(
    **producer_config,
    batch_size=16384,  # 16KB
    linger_ms=10,      # Wait 10ms for batching
    compression_type='gzip'
)
```

### 4. Consumer Group Management
- Use meaningful consumer group names
- Monitor consumer lag
- Implement proper offset management

### 5. Partition Strategy
- **PoC**: 2 partitions (minimum)
- **Production**: 8-32 partitions based on throughput
- More partitions = better parallelism

## Monitoring and Troubleshooting

### Check Event Hubs Metrics
```bash
# Monitor incoming messages
az monitor metrics list \
  --resource /subscriptions/{sub-id}/resourceGroups/{rg}/providers/Microsoft.EventHub/namespaces/{namespace} \
  --metric "IncomingMessages"
```

### Common Issues and Solutions

#### 1. Connection Timeout
**Issue**: Cannot connect to Event Hubs  
**Solution**: 
- Verify namespace name is correct
- Check firewall rules (if using private endpoints)
- Ensure port 9093 is open

#### 2. Authentication Failed
**Issue**: SASL authentication error  
**Solution**:
- Verify connection string format
- Check SAS key permissions (Send/Listen)
- Ensure EntityPath includes Event Hub name

#### 3. Topic Not Found
**Issue**: Topic/Event Hub not found  
**Solution**:
- Verify Event Hub name matches exactly
- Check Event Hub exists in the namespace
- Ensure Event Hub is active

#### 4. Consumer Lag
**Issue**: High consumer lag  
**Solution**:
- Increase consumer instances
- Optimize message processing
- Check network latency

## Migration from Kafka to Event Hubs

### Step-by-Step Migration

1. **Create Event Hubs Namespace** with Kafka enabled
2. **Create Event Hubs** matching your Kafka topics
3. **Update Connection Strings** in your applications
4. **Test with Dual Write** (write to both Kafka and Event Hubs)
5. **Switch Consumers** to Event Hubs
6. **Decommission Kafka** cluster

### Code Changes Required

**Minimal Changes Needed:**
- Update bootstrap servers
- Update authentication configuration
- No changes to message format or business logic

**Example Migration:**
```python
# Before (Standard Kafka)
bootstrap_servers = "kafka-broker:9092"
security_protocol = "PLAINTEXT"

# After (Event Hubs)
bootstrap_servers = "evhns-poc.servicebus.windows.net:9093"
security_protocol = "SASL_SSL"
sasl_mechanism = "PLAIN"
sasl_plain_password = connection_string
```

## Cost Considerations

### Event Hubs Pricing (Kafka)
- **Namespace**: $0 (base cost)
- **Throughput Units**: $30/month per TU (Standard)
- **Message Retention**: 1 day included, additional days cost extra
- **Data Transfer**: Ingress/egress charges apply

### Optimization Tips
1. **Right-size Throughput Units**: Monitor usage and adjust
2. **Use Auto-Inflate**: Automatic scaling based on demand
3. **Optimize Message Size**: Smaller messages = better throughput
4. **Batch Messages**: Reduce number of API calls

## Security Best Practices

### 1. Use Managed Identity (Production)
```python
# Use Managed Identity instead of connection strings
from azure.identity import DefaultAzureCredential
from azure.eventhub import EventHubProducerClient

credential = DefaultAzureCredential()
producer = EventHubProducerClient(
    fully_qualified_namespace=f"{namespace}.servicebus.windows.net",
    eventhub_name=eventhub_name,
    credential=credential
)
```

### 2. Private Endpoints (Production)
- Use Private Endpoints for network isolation
- Disable public network access
- Configure VNet integration

### 3. Access Control
- Use least privilege SAS keys
- Rotate keys regularly
- Use separate keys for producers and consumers

## Testing Your Setup

### Test Producer
```python
# Simple test script
producer = KafkaProducer(**producer_config)
test_message = {"test": "message", "timestamp": "2025-01-01T12:00:00Z"}
producer.send(eventhub_name, json.dumps(test_message).encode('utf-8'))
producer.flush()
print("Test message sent successfully!")
```

### Test Consumer
```python
# Simple test script
consumer = KafkaConsumer(eventhub_name, **consumer_config)
for message in consumer:
    print(f"Received: {message.value}")
    break  # Exit after first message
consumer.close()
```

## Next Steps

1. **Set up Event Hubs** with Kafka enabled
2. **Test connection** with a simple producer/consumer
3. **Migrate applications** one at a time
4. **Monitor performance** and adjust as needed
5. **Optimize costs** based on actual usage

## Additional Resources

- [Azure Event Hubs for Kafka Documentation](https://docs.microsoft.com/azure/event-hubs/event-hubs-for-kafka-ecosystem-overview)
- [Kafka Protocol Support](https://docs.microsoft.com/azure/event-hubs/event-hubs-kafka-connect-tutorial)
- [Event Hubs Pricing](https://azure.microsoft.com/pricing/details/event-hubs/)

