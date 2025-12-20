# Azure Data Factory Provisioning Guide

## Resource Configuration for PoC

### 1. Basic ADF Setup
```hcl
resource "azurerm_data_factory" "adf_poc" {
  name                = "adf-poc-${var.environment}"
  location            = var.location
  resource_group_name = azurerm_resource_group.rg.name
  
  # Use V2 for latest features and better performance
  public_network_enabled = true  # Disable for production with private endpoints
  
  # Managed Virtual Network (Required for IR)
  managed_virtual_network_enabled = true
  
  # GitHub configuration for CI/CD (recommended)
  github_configuration {
    account_name    = var.github_account
    branch_name     = "main"
    repository_name = var.github_repo
    root_folder     = "/data-factory"
  }
}
```

### 2. Integration Runtime (IR)
```hcl
resource "azurerm_data_factory_integration_runtime_azure" "adf_ir" {
  name                = "adf-ir-poc"
  data_factory_id     = azurerm_data_factory.adf_poc.id
  location            = var.location
  
  # Auto-scale settings
  time_to_live_min = 30  # Shut down after 30 minutes of inactivity
  
  # Size for PoC (smallest available)
  node_size = "Standard_D2_v3"
  
  # Number of nodes (1 for PoC)
  number_of_nodes = 1
  
  # Auto-pause settings
  auto_pause {
    delay_in_minutes = 30  # Pause after 30 minutes of inactivity
  }
}
```

### 3. Linked Services (Example: ADLS Gen2)
```hcl
resource "azurerm_data_factory_linked_service_azure_blob_storage" "adls_linked_service" {
  name                = "adls_linked_service"
  data_factory_id     = azurerm_data_factory.adf_poc.id
  
  # Use managed identity for authentication (most secure and cost-effective)
  use_managed_identity = true
  
  # Storage account details
  sas_uri = "https://${azurerm_storage_account.adls.name}.blob.core.windows.net"
  
  # For production, use Key Vault references
  # key_vault_sas_token {
  #   linked_service_name = azurerm_data_factory_linked_service_key_vault.kv_linked_service.name
  #   secret_name        = "storage-sas-token"
  # }
}
```

## Cost Optimization Details

### 1. ADF Cost Components
- **Azure IR Runtime**: $0.25/hour
  - Billed per hour of usage
  - Auto-pause when not in use
  - **Estimated Monthly (50 hours)**: ~$12.50

- **Activity Runs**: $10.00 per 10,000 runs
  - Pipeline activities
  - Data flow activities
  - **Estimated Monthly (10,000 runs)**: ~$10.00

- **DIU Hours**: $0.25/DIU/hour
  - Data Integration Units for data movement
  - **Estimated Monthly (10 DIU-hours)**: ~$2.50

### 2. Integration Runtime Sizing
- **Node Size**:
  - `Standard_D2_v3` (Recommended for PoC): $0.10/hour
    - 2 vCPUs, 8GB RAM
    - Sufficient for most PoC workloads
  - `Standard_D4_v3`: $0.20/hour (2x cost)
    - 4 vCPUs, 16GB RAM
    - Only needed for large data volumes

### 3. Data Movement Optimization
- **Copy Activity**:
  - Use binary copy when possible (faster and cheaper)
  - Enable staging for large datasets
  - Set appropriate parallel copies (2-4 for PoC)

- **Pipeline Design**:
  - Minimize pipeline activities
  - Use lookups and conditionals to avoid unnecessary processing
  - Implement proper error handling to avoid retry costs

## Estimated Monthly Cost (PoC)

| Component | Configuration | Estimated Cost |
|-----------|---------------|----------------|
| Azure IR Runtime | 50 hours | $12.50 |
| Activity Runs | 10,000 runs | $10.00 |
| DIU Hours | 10 hours | $2.50 |
| Pipeline Hours | 10 hours | $0.05 |
| External Pipeline Hours | 10 hours | $0.01 |
| **Total** | | **~$25.06** |

## Cleanup

To minimize costs after PoC:
1. Pause the ADF instance when not in use
2. Scale down or delete the Integration Runtime
3. Clean up test pipelines and datasets

## Monitoring and Optimization

1. **Monitor Costs**:
   - Use Azure Cost Management
   - Set up budget alerts
   - Review ADF monitoring metrics

2. **Optimization Tips**:
   - Use Tumbling Window triggers instead of Schedule triggers
   - Implement proper error handling to avoid retry costs
   - Monitor pipeline durations and optimize long-running activities

## Next Steps
1. Set up source control integration
2. Configure monitoring and alerts
3. Implement proper security controls
