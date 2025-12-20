# Azure ML Workspace Provisioning Guide

## Resource Configuration for PoC

### 1. Basic Settings
```hcl
resource "azurerm_machine_learning_workspace" "aml_workspace" {
  name                    = "aml-ws-poc-${var.environment}"
  location                = var.location
  resource_group_name     = azurerm_resource_group.rg.name
  application_insights_id = azurerm_application_insights.aml_insights.id
  key_vault_id            = azurerm_key_vault.aml_kv.id
  storage_account_id      = azurerm_storage_account.aml_storage.id
  
  # Cost Optimization: Use Basic SKU for PoC
  sku_name = "Basic"
  
  # Enable public access for PoC (disable for production)
  public_network_access_enabled = true
  
  # Enable private endpoint for production
  # public_network_access_enabled = false
  # private_endpoint_enabled = true
}
```

### 2. Compute Instance (Development)
```hcl
resource "azurerm_machine_learning_compute_instance" "dev_compute" {
  name                          = "dev-compute"
  location                     = var.location
  machine_learning_workspace_id = azurerm_machine_learning_workspace.aml_workspace.id
  virtual_machine_size         = "Standard_DS2_v2"  # Smallest size for PoC
  
  # Auto-shutdown to save costs
  ssh {
    public_access_enabled = false
  }
  
  # Shutdown schedule (19:00 to 07:00 UTC+5:30)
  schedule {
    compute_start_time = "2025-01-01T07:00:00Z"
    time_zone          = "India Standard Time"
    status             = "Enabled"
  }
}
```

### 3. Compute Cluster (Training)
```hcl
resource "azurerm_machine_learning_compute_cluster" "training_cluster" {
  name                          = "training-cluster"
  location                     = var.location
  vm_priority                  = "LowPriority"  # 60-80% cheaper than Dedicated
  vm_size                      = "Standard_DS3_v2"
  machine_learning_workspace_id = azurerm_machine_learning_workspace.aml_workspace.id
  
  # Scale down to 0 when not in use
  scale_settings {
    min_node_count                       = 0
    max_node_count                       = 2
    scale_down_nodes_after_idle_duration = "PT15M"  # Scale down after 15 minutes
  }
  
  # Use spot instances for additional savings (can be preempted)
  node_public_ip_enabled = false
  ssh_public_access_enabled = false
}
```

## Cost Optimization Details

### 1. Workspace SKU
- **Basic (Recommended for PoC)**: $0/month
  - No direct workspace charge
  - Includes all core ML capabilities
  - No SLA (sufficient for PoC)
- **Enterprise**: $200+/month
  - Includes enterprise features (MLOps, AutoML UI)
  - 99.9% SLA

### 2. Compute Instance
- **Size Selection**:
  - `Standard_DS3_v2`: $0.272/hour
    - 4 vCPUs, 14GB RAM
    - Recommended for development and testing
  - **Estimated Monthly (70 hours)**: ~$19

### 3. Compute Cluster
- **Low Priority VMs**: 
  - `Standard_D4_v3`: $0.24/hour (60-80% cheaper than dedicated)
    - 4 vCPUs, 16GB RAM
    - Can be preempted with 30-second notice
    - Ideal for batch scoring and training
- **Auto-scaling**:
  - Scale to 0 when not in use
  - Scale up based on workload
  - **Estimated Monthly (100-200 node-hours)**: ~$24-48

### 4. Storage
- **Standard_LRS (Recommended for PoC)**: $0.018/GB/month
  - Locally redundant storage
  - Sufficient for PoC data
- **Premium_LRS**: $0.054/GB/month (3x cost)
  - Higher throughput
  - Only needed for production workloads

## Estimated Monthly Cost (PoC)

| Resource | Configuration | Estimated Cost |
|----------|---------------|----------------|
| Azure ML Workspace | Basic | $0 |
| Compute Instance | DS3_v2 (70 hrs) | ~$19 |
| Spark Cluster | D4_v3 (100-200 node-hrs) | ~$24-48 |
| **Total** | | **~$43-67** |

## Cleanup

After PoC completion, either:
1. Delete the entire resource group, or
2. Scale down resources:
   - Stop compute instances
   - Scale clusters to 0 nodes
   - Archive data to cold storage

## Next Steps
1. Configure networking and security
2. Set up monitoring and alerts
3. Create sample pipelines and models
