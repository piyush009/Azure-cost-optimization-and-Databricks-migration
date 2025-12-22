# Storage Account for Azure ML
resource "azurerm_storage_account" "aml_storage" {
  name                     = "st${replace(var.project_name, "-", "")}${var.environment}001"
  resource_group_name      = azurerm_resource_group.rg.name
  location                 = azurerm_resource_group.rg.location
  account_tier             = "Standard"
  account_replication_type = "LRS"
  
  # Cost optimization: Use LRS for PoC
  min_tls_version = "TLS1_2"
  
  tags = var.common_tags
}

# Key Vault for Azure ML
resource "azurerm_key_vault" "aml_kv" {
  name                = "kv-${var.project_name}-${var.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  tenant_id           = data.azurerm_client_config.current.tenant_id
  sku_name            = "standard"
  
  # Enable soft delete for production
  soft_delete_retention_days = 7
  
  tags = var.common_tags
}

# Application Insights for Azure ML
resource "azurerm_application_insights" "aml_insights" {
  name                = "appi-${var.project_name}-${var.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  application_type    = "web"
  
  tags = var.common_tags
}

# Azure ML Workspace
resource "azurerm_machine_learning_workspace" "aml_workspace" {
  name                    = "${var.ml_workspace_name}-${var.environment}"
  location                = azurerm_resource_group.rg.location
  resource_group_name     = azurerm_resource_group.rg.name
  application_insights_id = azurerm_application_insights.aml_insights.id
  key_vault_id            = azurerm_key_vault.aml_kv.id
  storage_account_id      = azurerm_storage_account.aml_storage.id
  
  # Cost Optimization: Use Basic SKU for PoC
  sku_name = "Basic"
  
  # Enable public access for PoC (disable for production)
  public_network_access_enabled = !var.enable_private_endpoints
  
  identity {
    type = "SystemAssigned"
  }
  
  tags = var.common_tags
}

# Compute Instance for Development
resource "azurerm_machine_learning_compute_instance" "dev_compute" {
  name                          = "dev-compute"
  location                      = azurerm_resource_group.rg.location
  machine_learning_workspace_id = azurerm_machine_learning_workspace.aml_workspace.id
  virtual_machine_size          = var.ml_compute_instance_size
  
  # Auto-shutdown to save costs
  ssh {
    public_access_enabled = false
  }
  
  # Schedule shutdown (optional - configure as needed)
  # schedule {
  #   compute_start_time = "2025-01-01T07:00:00Z"
  #   time_zone          = "UTC"
  #   status             = "Enabled"
  # }
  
  tags = var.common_tags
}

# Compute Cluster for Training
resource "azurerm_machine_learning_compute_cluster" "training_cluster" {
  name                          = "training-cluster"
  location                      = azurerm_resource_group.rg.location
  vm_priority                   = "LowPriority"  # 60-80% cheaper than Dedicated
  vm_size                       = var.ml_compute_cluster_vm_size
  machine_learning_workspace_id = azurerm_machine_learning_workspace.aml_workspace.id
  
  # Scale down to 0 when not in use
  scale_settings {
    min_node_count                       = var.ml_compute_cluster_min_nodes
    max_node_count                       = var.ml_compute_cluster_max_nodes
    scale_down_nodes_after_idle_duration = "PT15M"  # Scale down after 15 minutes
  }
  
  # Use spot instances for additional savings
  node_public_ip_enabled    = false
  ssh_public_access_enabled = false
  
  identity {
    type = "SystemAssigned"
  }
  
  tags = var.common_tags
}

# Data source for current client config
data "azurerm_client_config" "current" {}

