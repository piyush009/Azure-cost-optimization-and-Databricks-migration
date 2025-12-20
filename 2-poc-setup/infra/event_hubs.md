# Azure Event Hubs Provisioning Guide

## Resource Configuration for PoC

### 1. Event Hubs Namespace (Standard Tier)
```hcl
resource "azurerm_eventhub_namespace" "events_poc" {
  name                = "evhns-poc-${var.environment}"
  location            = var.location
  resource_group_name = azurerm_resource_group.rg.name
  
  # Standard tier for PoC (Basic doesn't support Kafka)
  sku                 = "Standard"
  capacity            = 1  # 1 TU (Throughput Unit)
  
  # Enable Kafka protocol
  kafka_enabled       = true
  
  # Auto-inflate for scaling (0 = disabled)
  maximum_throughput_units = 0  # Set to 0 for PoC to control costs
  
  # Network rules (open for PoC, restrict for production)
  network_rulesets {
    default_action = "Allow"
    
    # For production, use:
    # default_action = "Deny"
    # virtual_network_rule {
    #   subnet_id = azurerm_subnet.eventhubs.id
    # }
  }
  
  # Retention period (1 day for PoC, 7 days recommended for production)
  retention_in_days = 1
  
  tags = {
    Environment = "PoC"
    CostCenter  = "R&D"
  }
}
```

### 2. Event Hub (Topic)
```hcl
resource "azurerm_eventhub" "data_ingestion" {
  name                = "data-ingestion"
  namespace_name      = azurerm_eventhub_namespace.events_poc.name
  resource_group_name = azurerm_resource_group.rg.name
  partition_count     = 2  # Minimum partitions for PoC
  message_retention   = 1  # 1 day retention for PoC
  
  capture_description {
    enabled             = false  # Disable capture for PoC
    # For production, enable capture to ADLS
    # enabled             = true
    # encoding            = "Avro"
    # interval_in_seconds = 300
    # size_limit_in_bytes = 314572800
    # destination {
    #   name                = "EventHubArchive.AzureBlockBlob"
    #   archive_name_format = "{Namespace}/{EventHub}/P{PartitionId}-{Year}-{Month}-{Day}-{Hour}-{Minute}-{Second}"
    #   storage_account_id  = azurerm_storage_account.archival.id
    #   blob_container_name = azurerm_storage_container.eventhubs.name
    # }
  }
}
```

### 3. Authorization Rules
```hcl
# Shared access policy for producers
resource "azurerm_eventhub_authorization_rule" "producer" {
  name                = "producer"
  namespace_name      = azurerm_eventhub_namespace.events_poc.name
  eventhub_name       = azurerm_eventhub.data_ingestion.name
  resource_group_name = azurerm_resource_group.rg.name
  
  # Minimal permissions needed
  listen = false
  send   = true
  manage = false
}

# Shared access policy for consumers
resource "azurerm_eventhub_authorization_rule" "consumer" {
  name                = "consumer"
  namespace_name      = azurerm_eventhub_namespace.events_poc.name
  eventhub_name       = azurerm_eventhub.data_ingestion.name
  resource_group_name = azurerm_resource_group.rg.name
  
  listen = true
  send   = false
  manage = false
}
```

## Cost Optimization Details

### 1. Tier Selection
- **Basic**: $0.028/hour ($20/month)
  - No Kafka support
  - 1MB/s ingress, 2MB/s egress
  - Not recommended for most PoCs

- **Standard (Recommended for PoC)**: $0.041/hour ($30/month)
  - Includes Kafka support
  - 1MB/s ingress, 2MB/s egress per TU
  - Auto-inflate available

- **Premium**: $0.20/hour ($146/month)
  - Higher throughput
  - Dedicated clusters
  - Not needed for PoC

### 2. Throughput Units (TU)
- 1 TU = 1MB/s ingress, 2MB/s egress
- Start with 1 TU for PoC
- Enable auto-inflate for production

### 3. Retention Period
- Default: 1 day (included in price)
- Maximum: 7 days (Standard), 90 days (Premium)
- Each additional day adds ~$0.077/GB/month

## Estimated Monthly Cost (PoC)

| Component | Configuration | Estimated Cost |
|-----------|---------------|----------------|
| Standard Namespace | 1 TU | $30 |
| Ingress | 10GB/month | $0.10 |
| Egress | 20GB/month | $0.20 |
| **Total** | | **~$30.30** |

## Monitoring and Optimization

1. **Metrics to Watch**:
   - Throttled Requests
   - Incoming/Outgoing Messages
   - Server Errors

2. **Cost Optimization**:
   - Monitor message volume
   - Adjust TU as needed
   - Clean up unused event hubs

## Cleanup

1. Delete the event hub namespace when not in use
2. Remove any unused authorization rules
3. Archive captured data if enabled

## Next Steps
1. Set up monitoring and alerts
2. Implement proper security controls
3. Configure disaster recovery if needed
