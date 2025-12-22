# Event Hubs Namespace
resource "azurerm_eventhub_namespace" "events" {
  name                = "${var.event_hubs_namespace_name}-${var.project_name}-${var.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  sku                 = var.event_hubs_sku
  capacity            = var.event_hubs_capacity
  
  # Enable Kafka protocol
  kafka_enabled = true
  
  # Auto-inflate for scaling (0 = disabled for PoC)
  maximum_throughput_units = 0
  
  # Network rules
  network_rulesets {
    default_action = var.enable_private_endpoints ? "Deny" : "Allow"
  }
  
  tags = var.common_tags
}

# Event Hub (Topic)
resource "azurerm_eventhub" "data_ingestion" {
  name                = "data-ingestion"
  namespace_name      = azurerm_eventhub_namespace.events.name
  resource_group_name = azurerm_resource_group.rg.name
  partition_count     = 2  # Minimum partitions for PoC
  message_retention    = 1  # 1 day retention for PoC
  
  # Disable capture for PoC
  capture_description {
    enabled = false
  }
  
  tags = var.common_tags
}

# Authorization Rules
resource "azurerm_eventhub_authorization_rule" "producer" {
  name                = "producer"
  namespace_name      = azurerm_eventhub_namespace.events.name
  eventhub_name       = azurerm_eventhub.data_ingestion.name
  resource_group_name = azurerm_resource_group.rg.name
  
  listen = false
  send   = true
  manage = false
}

resource "azurerm_eventhub_authorization_rule" "consumer" {
  name                = "consumer"
  namespace_name      = azurerm_eventhub_namespace.events.name
  eventhub_name       = azurerm_eventhub.data_ingestion.name
  resource_group_name = azurerm_resource_group.rg.name
  
  listen = true
  send   = false
  manage = false
}

