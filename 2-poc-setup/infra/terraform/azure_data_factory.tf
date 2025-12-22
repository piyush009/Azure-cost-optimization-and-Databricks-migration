# Azure Data Factory
resource "azurerm_data_factory" "adf" {
  name                = "${var.adf_name}-${var.project_name}-${var.environment}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  
  # Use V2 for latest features
  public_network_enabled = !var.enable_private_endpoints
  
  # Managed Virtual Network (Required for IR)
  managed_virtual_network_enabled = true
  
  # GitHub configuration (optional - configure as needed)
  # github_configuration {
  #   account_name    = var.github_account
  #   branch_name     = "main"
  #   repository_name = var.github_repo
  #   root_folder     = "/data-factory"
  # }
  
  identity {
    type = "SystemAssigned"
  }
  
  tags = var.common_tags
}

# Azure Integration Runtime
resource "azurerm_data_factory_integration_runtime_azure" "adf_ir" {
  name            = "adf-ir-${var.environment}"
  data_factory_id = azurerm_data_factory.adf.id
  location        = azurerm_resource_group.rg.location
  
  # Auto-shutdown after inactivity (in minutes)
  time_to_live_min = 30
  
  tags = var.common_tags
}

