# Complete Resource Configuration Guide: All Fields Explained

This document provides a comprehensive guide to **ALL fields** available for each Azure resource, explaining what to choose, why, and the cost implications for both PoC and Production environments.

## 📋 Quick Reference: Individual Parameter Guides

For consolidated parameter summaries with PoC vs Production quick reference tables, see the individual guides:

- **[Event Hubs Parameters Guide](EVENT_HUBS_PARAMETERS_GUIDE.md)** - Quick reference for Event Hubs configuration
- **[Azure ML Workspace Parameters Guide](AZURE_ML_WORKSPACE_PARAMETERS_GUIDE.md)** - Quick reference for ML workspace
- **[Azure ML Compute Parameters Guide](AZURE_ML_COMPUTE_PARAMETERS_GUIDE.md)** - Quick reference for compute resources
- **[Azure Data Factory Parameters Guide](AZURE_DATA_FACTORY_PARAMETERS_GUIDE.md)** - Quick reference for ADF
- **[Storage Account Parameters Guide](STORAGE_ACCOUNT_PARAMETERS_GUIDE.md)** - Quick reference for storage
- **[Key Vault Parameters Guide](KEY_VAULT_PARAMETERS_GUIDE.md)** - Quick reference for Key Vault
- **[Application Insights Parameters Guide](APPLICATION_INSIGHTS_PARAMETERS_GUIDE.md)** - Quick reference for monitoring
- **[Networking Parameters Guide](NETWORKING_PARAMETERS_GUIDE.md)** - Quick reference for networking

> **Note**: This comprehensive guide provides detailed field-by-field explanations. The individual parameter guides above provide quick reference tables and consolidated summaries.

## ⚠️ Important: Regional Pricing Note

**This guide uses pricing for the West Europe region.** Azure pricing varies by region, and the costs shown here are specific to **West Europe (Netherlands)**. 

- **Regional Variations**: Prices can vary by 5-15% between regions
- **Currency**: All prices are in **USD**
- **Pricing Date**: Based on 2024-2025 Azure pricing
- **Verify Current Prices**: Always check [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/) for the most current West Europe pricing

**West Europe Region Benefits:**
- GDPR compliance (data residency in EU)
- Low latency for European users
- Competitive pricing compared to other EU regions
- Excellent connectivity to European data centers

## Table of Contents

1. [Azure ML Workspace - All Fields](#azure-ml-workspace---all-fields) - [Quick Reference](AZURE_ML_WORKSPACE_PARAMETERS_GUIDE.md)
2. [Azure ML Compute Instance - All Fields](#azure-ml-compute-instance---all-fields) - [Quick Reference](AZURE_ML_COMPUTE_PARAMETERS_GUIDE.md#azure-ml-compute-instance-parameters)
3. [Azure ML Compute Cluster - All Fields](#azure-ml-compute-cluster---all-fields) - [Quick Reference](AZURE_ML_COMPUTE_PARAMETERS_GUIDE.md#azure-ml-compute-cluster-parameters)
4. [Azure Data Factory - All Fields](#azure-data-factory---all-fields) - [Quick Reference](AZURE_DATA_FACTORY_PARAMETERS_GUIDE.md)
5. [Event Hubs Namespace - All Fields](#event-hubs-namespace---all-fields) - [Quick Reference](EVENT_HUBS_PARAMETERS_GUIDE.md#event-hubs-namespace-parameters)
6. [Event Hub - All Fields](#event-hub---all-fields) - [Quick Reference](EVENT_HUBS_PARAMETERS_GUIDE.md#event-hub-topic-parameters)
7. [Storage Account - All Fields](#storage-account---all-fields) - [Quick Reference](STORAGE_ACCOUNT_PARAMETERS_GUIDE.md)
8. [Key Vault - All Fields](#key-vault---all-fields) - [Quick Reference](KEY_VAULT_PARAMETERS_GUIDE.md)
9. [Application Insights - All Fields](#application-insights---all-fields) - [Quick Reference](APPLICATION_INSIGHTS_PARAMETERS_GUIDE.md)
10. [Virtual Network - All Fields](#virtual-network---all-fields) - [Quick Reference](NETWORKING_PARAMETERS_GUIDE.md#virtual-network-parameters)
11. [Network Security Group - All Fields](#network-security-group---all-fields) - [Quick Reference](NETWORKING_PARAMETERS_GUIDE.md#network-security-group-parameters)
12. [Private Endpoint - All Fields](#private-endpoint---all-fields) - [Quick Reference](NETWORKING_PARAMETERS_GUIDE.md#private-endpoint-parameters)

---

## Azure ML Workspace - All Fields

> **📋 Quick Reference**: See [Azure ML Workspace Parameters Guide](AZURE_ML_WORKSPACE_PARAMETERS_GUIDE.md) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Name of the workspace |
| `location` | string | Yes | Azure region |
| `resource_group_name` | string | Yes | Resource group name |
| `sku_name` | string | Yes | SKU tier (Basic/Enterprise) |
| `application_insights_id` | string | Yes | Application Insights resource ID |
| `key_vault_id` | string | Yes | Key Vault resource ID |
| `storage_account_id` | string | Yes | Storage account resource ID |
| `identity` | object | No | Managed identity configuration |
| `public_network_access_enabled` | bool | No | Enable public network access |
| `image_build_compute_name` | string | No | Compute target for image builds |
| `primary_user_assigned_identity` | string | No | Primary user-assigned identity |
| `v1_legacy_mode_enabled` | bool | No | Enable v1 legacy mode |
| `encryption` | object | No | Encryption configuration |
| `high_business_impact` | bool | No | Enable HBI workspace |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: `"aml-ws-poc"` or `"aml-ws-${environment}"`
- **Production**: `"aml-ws-prod"` or `"aml-ws-${environment}"`
- **Why**: Descriptive naming for resource identification and management
- **Cost Impact**: None

#### 2. `location`
- **PoC**: `"West Europe"` (Netherlands)
- **Production**: `"West Europe"` or multi-region for DR (e.g., `"North Europe"` for paired region)
- **Why**: 
  - **West Europe**: GDPR compliance, EU data residency, competitive pricing
  - **Production**: Same region as users/data sources, or paired region for DR
- **Cost Impact**: West Europe pricing is typically 5-10% higher than US regions, but competitive within EU

#### 3. `resource_group_name`
- **PoC**: `"rg-databricks-migration-poc"`
- **Production**: `"rg-databricks-migration-prod"`
- **Why**: Logical grouping, easier management and cleanup
- **Cost Impact**: None

#### 4. `sku_name`
- **PoC**: `"Basic"`
- **Production**: `"Enterprise"`
- **Why**:
  - **Basic**: Free, includes all core ML features, sufficient for PoC
  - **Enterprise**: 99.9% SLA, MLOps, AutoML UI, enterprise support, required for production
- **Cost Impact**:
  - Basic: $0/month
  - Enterprise: ~$200/month
- **Difference**: +$200/month for production

#### 5. `application_insights_id`
- **PoC**: Reference to existing Application Insights resource (if available) or create new
- **Production**: Same, but with extended retention
- **Why**: Required for logging, monitoring, and diagnostics
- **Cost Impact**: 
  - **If using existing**: $0 (already paid for)
  - **If creating new**: See Application Insights section

#### 6. `key_vault_id`
- **PoC**: Reference to Key Vault resource
- **Production**: Same, but with enhanced security
- **Why**: Required for secure credential and secret management
- **Cost Impact**: See Key Vault section

#### 7. `storage_account_id`
- **PoC**: Reference to existing Storage Account resource (if available) or create new Standard LRS storage
- **Production**: GRS or ZRS for redundancy
- **Why**: Required for workspace data storage
- **Cost Impact**: 
  - **If using existing**: $0 (already paid for)
  - **If creating new**: See Storage Account section

#### 8. `identity` (Object)
- **PoC**: 
  ```hcl
  identity {
    type = "SystemAssigned"
  }
  ```
- **Production**: 
  ```hcl
  identity {
    type = "SystemAssigned"
    # OR for advanced scenarios:
    # type = "UserAssigned"
    # identity_ids = [azurerm_user_assigned_identity.aml.id]
  }
  ```
- **Why**:
  - **SystemAssigned**: Automatic, no management overhead, sufficient for most cases
  - **UserAssigned**: Advanced scenarios with cross-resource identity sharing
- **Cost Impact**: None (managed identities are free)

#### 9. `public_network_access_enabled`
- **PoC**: `true`
- **Production**: `false` (use Private Endpoints)
- **Why**:
  - **PoC**: Simplifies connectivity, no VPN/private endpoint setup
  - **Production**: Security, network isolation, compliance requirements
- **Cost Impact**: 
  - PoC: $0
  - Production: +$7.30/month per private endpoint

#### 10. `image_build_compute_name`
- **PoC**: Not set (use default)
- **Production**: Specify dedicated compute for image builds
- **Why**: 
  - PoC: Default is sufficient
  - Production: Dedicated compute for faster, more reliable builds
- **Cost Impact**: Additional compute costs if specified

#### 11. `primary_user_assigned_identity`
- **PoC**: Not set
- **Production**: Set if using UserAssigned identity
- **Why**: Required only when using UserAssigned identity type
- **Cost Impact**: None

#### 12. `v1_legacy_mode_enabled`
- **PoC**: `false`
- **Production**: `false` (unless legacy compatibility needed)
- **Why**: Disable v1 API support unless specifically required
- **Cost Impact**: None

#### 13. `encryption` (Object)
- **PoC**: Not set (uses default encryption)
- **Production**: 
  ```hcl
  encryption {
    key_vault_id = azurerm_key_vault.aml.id
    key_id       = azurerm_key_vault_key.encryption.id
    user_assigned_identity_id = azurerm_user_assigned_identity.aml.id
  }
  ```
- **Why**:
  - PoC: Default encryption sufficient
  - Production: Customer-managed keys for compliance and control
- **Cost Impact**: Key Vault key costs (~$1/month per key)

#### 14. `high_business_impact`
- **PoC**: `false`
- **Production**: `true` (if handling sensitive data)
- **Why**: 
  - PoC: Not needed for testing
  - Production: Required for HIPAA, PCI-DSS, and other compliance requirements
- **Cost Impact**: None (feature flag, no additional charge)

#### 15. `tags`
- **PoC**: 
  ```hcl
  tags = {
    Environment = "PoC"
    CostCenter  = "R&D"
    Project     = "Databricks-Migration"
  }
  ```
- **Production**: 
  ```hcl
  tags = {
    Environment     = "Production"
    CostCenter      = "Engineering"
    Project         = "Databricks-Migration"
    Compliance      = "HIPAA"
    BackupRequired  = "Yes"
  }
  ```
- **Why**: Resource organization, cost tracking, compliance tracking
- **Cost Impact**: None

---

## Azure ML Compute Instance - All Fields

> **📋 Quick Reference**: See [Azure ML Compute Parameters Guide](AZURE_ML_COMPUTE_PARAMETERS_GUIDE.md#azure-ml-compute-instance-parameters) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Name of compute instance |
| `location` | string | Yes | Azure region |
| `machine_learning_workspace_id` | string | Yes | ML workspace resource ID |
| `virtual_machine_size` | string | Yes | VM size (e.g., Standard_DS3_v2) |
| `identity` | object | No | Managed identity |
| `ssh` | object | No | SSH configuration |
| `subnet_resource_id` | string | No | Subnet for VNet integration |
| `authorization_type` | string | No | Authorization type |
| `assign_to_user` | object | No | User assignment |
| `description` | string | No | Description |
| `local_auth_enabled` | bool | No | Enable local authentication |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: `"dev-compute"` or `"compute-instance-${environment}"`
- **Production**: `"prod-compute-${team-name}"` or descriptive name
- **Why**: Clear identification of compute purpose
- **Cost Impact**: None

#### 2. `location`
- **PoC**: `"West Europe"` (same as workspace)
- **Production**: `"West Europe"` (same as workspace, required)
- **Why**: Must be in same region as workspace
- **Cost Impact**: None

#### 3. `machine_learning_workspace_id`
- **PoC**: Reference to workspace
- **Production**: Same
- **Why**: Required association
- **Cost Impact**: None

#### 4. `virtual_machine_size`
- **PoC**: `"Standard_DS3_v2"` (4 vCPU, 14GB RAM)
- **Production**: `"Standard_DS4_v2"` or `"Standard_DS5_v2"` (based on workload)
- **Why**:
  - **PoC**: Sufficient for development, cost-effective
  - **Production**: Better performance, multiple users, larger datasets
- **Cost Impact (West Europe)**:
  - DS3_v2: $0.27/hour
  - DS4_v2: $0.54/hour
  - DS5_v2: $1.09/hour
- **Difference**: 2x-4x cost for production

#### 5. `identity` (Object)
- **PoC**: 
  ```hcl
  identity {
    type = "SystemAssigned"
  }
  ```
- **Production**: Same
- **Why**: Required for accessing workspace resources
- **Cost Impact**: None

#### 6. `ssh` (Object)
- **PoC**: 
  ```hcl
  ssh {
    public_access_enabled = false
  }
  ```
- **Production**: 
  ```hcl
  ssh {
    public_access_enabled = false  # Use Azure Bastion or VPN
  }
  ```
- **Why**: 
  - **PoC**: Disable public SSH for security
  - **Production**: Always disable, use secure access methods
- **Cost Impact**: None

#### 7. `subnet_resource_id`
- **PoC**: Not set (public access)
- **Production**: Set to private subnet ID
- **Why**:
  - **PoC**: Not needed for public access
  - **Production**: VNet integration for network isolation
- **Cost Impact**: None (but requires VNet setup)

#### 8. `authorization_type`
- **PoC**: Not set (default: "personal")
- **Production**: `"personal"` or `"managed"`
- **Why**:
  - **personal**: Each user gets their own instance
  - **managed**: Shared instance with access control
- **Cost Impact**: None (affects access, not cost)

#### 9. `assign_to_user`
- **PoC**: Not set
- **Production**: Set for managed authorization
- **Why**: Required when authorization_type is "managed"
- **Cost Impact**: None

#### 10. `description`
- **PoC**: `"Development compute instance for PoC"`
- **Production**: `"Production compute instance for ${team}"`
- **Why**: Documentation and clarity
- **Cost Impact**: None

#### 11. `local_auth_enabled`
- **PoC**: `true` (default)
- **Production**: `false` (use Azure AD only)
- **Why**:
  - **PoC**: Simplifies access
  - **Production**: Enhanced security, single sign-on
- **Cost Impact**: None

#### 12. `tags`
- **PoC**: 
  ```hcl
  tags = {
    Environment = "PoC"
    Purpose     = "Development"
  }
  ```
- **Production**: 
  ```hcl
  tags = {
    Environment = "Production"
    Team        = "DataScience"
    CostCenter  = "Engineering"
  }
  ```
- **Why**: Resource management and cost tracking
- **Cost Impact**: None

---

## Azure ML Compute Cluster - All Fields

> **📋 Quick Reference**: See [Azure ML Compute Parameters Guide](AZURE_ML_COMPUTE_PARAMETERS_GUIDE.md#azure-ml-compute-cluster-parameters) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Cluster name |
| `location` | string | Yes | Azure region |
| `machine_learning_workspace_id` | string | Yes | ML workspace ID |
| `vm_priority` | string | Yes | VM priority (Dedicated/LowPriority) |
| `vm_size` | string | Yes | VM size |
| `scale_settings` | object | Yes | Auto-scaling configuration |
| `identity` | object | No | Managed identity |
| `ssh_public_access_enabled` | bool | No | Enable SSH public access |
| `node_public_ip_enabled` | bool | No | Enable public IPs on nodes |
| `subnet_resource_id` | string | No | Subnet for VNet integration |
| `description` | string | No | Description |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: `"training-cluster"` or `"cluster-${environment}"`
- **Production**: `"prod-training-cluster"` or descriptive name
- **Why**: Clear identification
- **Cost Impact**: None

#### 2. `location`
- **PoC**: `"West Europe"` (same as workspace)
- **Production**: `"West Europe"` (same as workspace)
- **Why**: Must match workspace region
- **Cost Impact**: None

#### 3. `machine_learning_workspace_id`
- **PoC**: Reference to workspace
- **Production**: Same
- **Why**: Required association
- **Cost Impact**: None

#### 4. `vm_priority`
- **PoC**: `"LowPriority"`
- **Production**: `"Dedicated"` (or `"LowPriority"` for non-critical)
- **Why**:
  - **LowPriority**: 60-80% cheaper, can be preempted (acceptable for PoC)
  - **Dedicated**: Guaranteed availability, no preemption (required for production)
- **Cost Impact**:
  - LowPriority: 60-80% discount
  - Dedicated: Full price
- **Difference**: 60-80% cost savings with LowPriority

#### 5. `vm_size`
- **PoC**: `"Standard_D4_v3"` (4 vCPU, 16GB RAM)
- **Production**: `"Standard_D8_v3"` or `"Standard_NC6s_v3"` (GPU)
- **Why**:
  - **PoC**: Sufficient for testing, cost-effective
  - **Production**: Better performance, GPU for deep learning
- **Cost Impact (West Europe)**:
  - D4_v3: $0.22/hour (LowPriority) or $0.44/hour (Dedicated)
  - D8_v3: $0.44/hour (LowPriority) or $0.88/hour (Dedicated)
  - NC6s_v3: $0.83/hour (GPU, LowPriority)
- **Difference**: 2x-4x cost for larger VMs

#### 6. `scale_settings` (Object)
- **PoC**: 
  ```hcl
  scale_settings {
    min_node_count                       = 0
    max_node_count                       = 2
    scale_down_nodes_after_idle_duration = "PT15M"
  }
  ```
- **Production**: 
  ```hcl
  scale_settings {
    min_node_count                       = 1  # Or 0 for cost optimization
    max_node_count                       = 10  # Based on workload
    scale_down_nodes_after_idle_duration = "PT10M"  # Faster scale-down
  }
  ```
- **Why**:
  - **min_node_count = 0**: Scale to zero when idle (cost optimization)
  - **min_node_count = 1**: Faster startup, but always running cost
  - **max_node_count**: Limits maximum cost exposure
  - **scale_down_nodes_after_idle_duration**: How quickly to scale down
- **Cost Impact**: 
  - min=0: No idle costs
  - min=1: ~$350/month (1 node always running)
  - Faster scale-down: Better cost optimization

#### 7. `identity` (Object)
- **PoC**: 
  ```hcl
  identity {
    type = "SystemAssigned"
  }
  ```
- **Production**: Same
- **Why**: Required for workspace access
- **Cost Impact**: None

#### 8. `ssh_public_access_enabled`
- **PoC**: `false`
- **Production**: `false`
- **Why**: Security best practice, use Azure Bastion or VPN
- **Cost Impact**: None

#### 9. `node_public_ip_enabled`
- **PoC**: `false`
- **Production**: `false`
- **Why**: Security, network isolation
- **Cost Impact**: None (but public IPs have small cost if enabled)

#### 10. `subnet_resource_id`
- **PoC**: Not set
- **Production**: Set to private subnet
- **Why**: VNet integration for network isolation
- **Cost Impact**: None

#### 11. `description`
- **PoC**: `"Training cluster for PoC"`
- **Production**: `"Production training cluster"`
- **Why**: Documentation
- **Cost Impact**: None

#### 12. `tags`
- **PoC**: 
  ```hcl
  tags = {
    Environment = "PoC"
    Purpose     = "Training"
  }
  ```
- **Production**: 
  ```hcl
  tags = {
    Environment = "Production"
    Team        = "ML"
    CostCenter  = "Engineering"
  }
  ```
- **Why**: Resource management
- **Cost Impact**: None

---

## Azure Data Factory - All Fields

> **📋 Quick Reference**: See [Azure Data Factory Parameters Guide](AZURE_DATA_FACTORY_PARAMETERS_GUIDE.md) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Data Factory name |
| `location` | string | Yes | Azure region |
| `resource_group_name` | string | Yes | Resource group name |
| `public_network_enabled` | bool | No | Enable public network access |
| `managed_virtual_network_enabled` | bool | No | Enable managed VNet |
| `identity` | object | No | Managed identity |
| `github_configuration` | object | No | GitHub integration |
| `vsts_configuration` | object | No | Azure DevOps integration |
| `global_parameter` | list(object) | No | Global parameters |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: `"adf-poc"` or `"adf-${environment}"`
- **Production**: `"adf-prod"` or `"adf-${environment}"`
- **Why**: Clear identification
- **Cost Impact**: None

#### 2. `location`
- **PoC**: `"West Europe"` (Netherlands)
- **Production**: `"West Europe"` (same region as data sources)
- **Why**: Latency optimization, GDPR compliance, EU data residency
- **Cost Impact**: West Europe pricing is competitive within EU regions

#### 3. `resource_group_name`
- **PoC**: Reference to resource group
- **Production**: Same
- **Why**: Logical grouping
- **Cost Impact**: None

#### 4. `public_network_enabled`
- **PoC**: `true`
- **Production**: `false` (use Private Endpoints)
- **Why**:
  - **PoC**: Simplifies connectivity
  - **Production**: Security, network isolation
- **Cost Impact**: 
  - PoC: $0
  - Production: +$7.30/month per private endpoint

#### 5. `managed_virtual_network_enabled`
- **PoC**: `true`
- **Production**: `true` (required for Integration Runtime)
- **Why**: Required for Azure Integration Runtime, provides network isolation
- **Cost Impact**: None

#### 6. `identity` (Object)
- **PoC**: 
  ```hcl
  identity {
    type = "SystemAssigned"
  }
  ```
- **Production**: Same
- **Why**: Required for secure authentication to other Azure services
- **Cost Impact**: None

#### 7. `github_configuration` (Object)
- **PoC**: Not set
- **Production**: 
  ```hcl
  github_configuration {
    account_name    = "your-org"
    branch_name     = "main"
    repository_name = "data-factory"
    root_folder     = "/"
    git_url         = "https://github.com"
  }
  ```
- **Why**:
  - **PoC**: Manual pipeline development sufficient
  - **Production**: Version control, CI/CD, collaboration
- **Cost Impact**: None

#### 8. `vsts_configuration` (Object)
- **PoC**: Not set
- **Production**: Alternative to GitHub, if using Azure DevOps
- **Why**: Same as GitHub, but for Azure DevOps
- **Cost Impact**: None

#### 9. `global_parameter` (List)
- **PoC**: Not set
- **Production**: 
  ```hcl
  global_parameter {
    name  = "Environment"
    type  = "String"
    value = "Production"
  }
  ```
- **Why**: Environment-specific configuration, easier management
- **Cost Impact**: None

#### 10. `tags`
- **PoC**: 
  ```hcl
  tags = {
    Environment = "PoC"
    Project     = "Databricks-Migration"
  }
  ```
- **Production**: 
  ```hcl
  tags = {
    Environment = "Production"
    Project     = "Databricks-Migration"
    Compliance  = "GDPR"
  }
  ```
- **Why**: Resource management
- **Cost Impact**: None

---

## Event Hubs Namespace - All Fields

> **📋 Quick Reference**: See [Event Hubs Parameters Guide](EVENT_HUBS_PARAMETERS_GUIDE.md#event-hubs-namespace-parameters) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Namespace name |
| `location` | string | Yes | Azure region |
| `resource_group_name` | string | Yes | Resource group name |
| `sku` | string | Yes | SKU tier (Basic/Standard/Premium) |
| `capacity` | int | Yes | Throughput units (1-20) |
| `auto_inflate_enabled` | bool | No | Enable auto-inflate |
| `maximum_throughput_units` | int | No | Max throughput units for auto-inflate |
| `kafka_enabled` | bool | No | Enable Kafka protocol |
| `zone_redundant` | bool | No | Enable zone redundancy |
| `network_rulesets` | object | No | Network access rules |
| `minimum_tls_version` | string | No | Minimum TLS version |
| `local_authentication_enabled` | bool | No | Enable local authentication |
| `public_network_access_enabled` | bool | No | Enable public network access |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: `"evhns-poc"` or `"evhns-${environment}"`
- **Production**: `"evhns-prod"` or `"evhns-${environment}"`
- **Why**: Clear identification
- **Cost Impact**: None

#### 2. `location`
- **PoC**: `"West Europe"` (Netherlands)
- **Production**: `"West Europe"` (same region as consumers/producers)
- **Why**: Latency optimization, GDPR compliance, EU data residency
- **Cost Impact**: West Europe pricing is competitive within EU regions

#### 3. `resource_group_name`
- **PoC**: Reference to resource group
- **Production**: Same
- **Why**: Logical grouping
- **Cost Impact**: None

#### 4. `sku`
- **PoC**: `"Standard"`
- **Production**: `"Standard"` or `"Premium"`
- **Why**:
  - **Basic**: No Kafka support, limited features ($20/month)
  - **Standard**: Kafka support, sufficient for most cases ($30/month per TU in West Europe)
  - **Premium**: Higher throughput, dedicated clusters ($146/month base in West Europe)
- **Cost Impact (West Europe)**:
  - Basic: $20/month
  - Standard: $30/month per TU
  - Premium: $146/month base + $0.18/hour per capacity unit
- **Difference**: Premium is 5x more expensive

#### 5. `capacity` (Throughput Units)
- **PoC**: `1`
- **Production**: `2-10` (based on throughput needs)
- **Why**:
  - **PoC**: 1 TU = 1MB/s ingress, 2MB/s egress (sufficient for testing)
  - **Production**: Higher throughput requirements
- **Cost Impact**: Linear scaling ($30/month per TU for Standard)

#### 6. `auto_inflate_enabled`
- **PoC**: `false` (or `true` with `maximum_throughput_units = 0`)
- **Production**: `true`
- **Why**:
  - **PoC**: Prevent unexpected cost increases
  - **Production**: Automatic scaling based on demand
- **Cost Impact**: Enables automatic cost increases when demand spikes

#### 7. `maximum_throughput_units`
- **PoC**: `0` (disabled) or `2` (if auto-inflate enabled)
- **Production**: `10-20` (based on peak load)
- **Why**: Limits maximum cost exposure
- **Cost Impact**: Caps maximum monthly cost

#### 8. `kafka_enabled`
- **PoC**: `true`
- **Production**: `true` (if using Kafka protocol)
- **Why**: Required for Kafka protocol compatibility
- **Cost Impact**: None (feature flag)

#### 9. `zone_redundant`
- **PoC**: `false`
- **Production**: `true` (for high availability)
- **Why**:
  - **PoC**: Not needed for testing
  - **Production**: Zone-level redundancy, 99.95% SLA
- **Cost Impact**: None (feature flag, but requires Premium SKU)

#### 10. `network_rulesets` (Object)
- **PoC**: 
  ```hcl
  network_rulesets {
    default_action = "Allow"
  }
  ```
- **Production**: 
  ```hcl
  network_rulesets {
    default_action = "Deny"
    virtual_network_rule {
      subnet_id = azurerm_subnet.eventhubs.id
    }
    ip_rule {
      ip_mask = "10.0.0.0/24"
      action  = "Allow"
    }
  }
  ```
- **Why**:
  - **PoC**: Public access simplifies connectivity
  - **Production**: Network isolation, security, compliance
- **Cost Impact**: None

#### 11. `minimum_tls_version`
- **PoC**: `"1.2"` (default)
- **Production**: `"1.2"` (minimum required)
- **Why**: Security compliance
- **Cost Impact**: None

#### 12. `local_authentication_enabled`
- **PoC**: `true` (default)
- **Production**: `false` (use Azure AD only)
- **Why**: Enhanced security
- **Cost Impact**: None

#### 13. `public_network_access_enabled`
- **PoC**: `true` (default)
- **Production**: `false` (use Private Endpoints)
- **Why**: Security, network isolation
- **Cost Impact**: 
  - PoC: $0
  - Production: +$7.30/month per private endpoint

#### 14. `tags`
- **PoC**: 
  ```hcl
  tags = {
    Environment = "PoC"
    Purpose     = "Event Streaming"
  }
  ```
- **Production**: 
  ```hcl
  tags = {
    Environment = "Production"
    Purpose     = "Event Streaming"
    Compliance  = "GDPR"
  }
  ```
- **Why**: Resource management
- **Cost Impact**: None

---

## Event Hub - All Fields

> **📋 Quick Reference**: See [Event Hubs Parameters Guide](EVENT_HUBS_PARAMETERS_GUIDE.md#event-hub-topic-parameters) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Event Hub name |
| `namespace_name` | string | Yes | Namespace name |
| `resource_group_name` | string | Yes | Resource group name |
| `partition_count` | int | Yes | Number of partitions (2-32) |
| `message_retention` | int | Yes | Retention in days (1-7 Standard, 1-90 Premium) |
| `status` | string | No | Status (Active/Disabled) |
| `capture_description` | object | No | Capture configuration |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: `"data-ingestion"` or descriptive name
- **Production**: `"prod-data-ingestion"` or descriptive name
- **Why**: Clear identification
- **Cost Impact**: None

#### 2. `namespace_name`
- **PoC**: Reference to namespace
- **Production**: Same
- **Why**: Required association
- **Cost Impact**: None

#### 3. `resource_group_name`
- **PoC**: Reference to resource group
- **Production**: Same
- **Why**: Logical grouping
- **Cost Impact**: None

#### 4. `partition_count`
- **PoC**: `2` (minimum)
- **Production**: `8-32` (based on throughput)
- **Why**:
  - **PoC**: Minimum sufficient for testing
  - **Production**: More partitions = higher throughput, better parallelism
- **Cost Impact**: None (feature, not costed separately)

#### 5. `message_retention`
- **PoC**: `1` (minimum)
- **Production**: `7` (Standard) or `90` (Premium)
- **Why**:
  - **PoC**: Minimize storage costs
  - **Production**: Longer retention for replay, analytics, compliance
- **Cost Impact**: 
  - 1 day: Included in base price
  - 7 days: ~$0.077/GB/month additional
  - 90 days: ~$0.077/GB/month additional

#### 6. `status`
- **PoC**: `"Active"` (default)
- **Production**: `"Active"`
- **Why**: Controls if hub is active or disabled
- **Cost Impact**: None (disabled hubs still incur namespace costs)

#### 7. `capture_description` (Object)
- **PoC**: Not set (disabled)
- **Production**: 
  ```hcl
  capture_description {
    enabled             = true
    encoding            = "Avro"
    interval_in_seconds = 300
    size_limit_in_bytes = 314572800
    destination {
      name                = "EventHubArchive.AzureBlockBlob"
      archive_name_format = "{Namespace}/{EventHub}/P{PartitionId}-{Year}-{Month}-{Day}-{Hour}-{Minute}-{Second}"
      storage_account_id  = azurerm_storage_account.archive.id
      blob_container_name  = "eventhub-archive"
    }
  }
  ```
- **Why**:
  - **PoC**: Not needed, adds storage costs
  - **Production**: Enables archival, analytics, compliance
- **Cost Impact**: 
  - Storage costs: ~$0.018/GB/month (LRS)
  - Additional processing: Minimal

#### 8. `tags`
- **PoC**: 
  ```hcl
  tags = {
    Environment = "PoC"
  }
  ```
- **Production**: 
  ```hcl
  tags = {
    Environment = "Production"
    DataClass   = "PII"
  }
  ```
- **Why**: Resource management
- **Cost Impact**: None

---

## Storage Account - All Fields

> **⚠️ PoC Note**: If you already have a Storage Account in place, you can reference the existing resource instead of creating a new one. In this case, **Storage costs for PoC = $0** as the resource already exists and is being paid for separately.

> **📋 Quick Reference**: See [Storage Account Parameters Guide](STORAGE_ACCOUNT_PARAMETERS_GUIDE.md) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Storage account name (unique globally) |
| `location` | string | Yes | Azure region |
| `resource_group_name` | string | Yes | Resource group name |
| `account_tier` | string | Yes | Tier (Standard/Premium) |
| `account_replication_type` | string | Yes | Replication (LRS/GRS/RAGRS/ZRS) |
| `account_kind` | string | No | Account kind (Storage/StorageV2/BlobStorage) |
| `access_tier` | string | No | Access tier (Hot/Cool) |
| `enable_https_traffic_only` | bool | No | Require HTTPS |
| `min_tls_version` | string | No | Minimum TLS version |
| `allow_nested_items_to_be_public` | bool | No | Allow public access |
| `shared_access_key_enabled` | bool | No | Enable shared access keys |
| `network_rules` | object | No | Network access rules |
| `blob_properties` | object | No | Blob service properties |
| `queue_properties` | object | No | Queue service properties |
| `table_properties` | object | No | Table service properties |
| `identity` | object | No | Managed identity |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: `"st${project}${env}001"` (must be globally unique, lowercase, alphanumeric)
- **Production**: `"st${project}${env}001"` or descriptive name
- **Why**: Globally unique identifier
- **Cost Impact**: None

#### 2. `location`
- **PoC**: `"West Europe"` (Netherlands)
- **Production**: `"West Europe"` or multi-region for DR (e.g., `"North Europe"` for paired region)
- **Why**: GDPR compliance, EU data residency, latency optimization
- **Cost Impact**: West Europe storage pricing is competitive within EU

#### 3. `resource_group_name`
- **PoC**: Reference to resource group
- **Production**: Same
- **Why**: Logical grouping
- **Cost Impact**: None

#### 4. `account_tier`
- **PoC**: `"Standard"` (or use existing storage - **$0 cost**)
- **Production**: `"Standard"` or `"Premium"` (for high IOPS)
- **Why**:
  - **PoC with existing storage**: No additional cost, reuse existing resource
  - **Standard**: Lower cost, sufficient for most workloads
  - **Premium**: Higher IOPS, lower latency (for high-performance workloads)
- **Cost Impact (West Europe)**:
  - **Using existing storage**: $0 (already paid for)
  - **New Standard**: $0.018/GB/month (LRS)
  - **New Premium**: $0.054/GB/month (LRS) - 3x more expensive

#### 5. `account_replication_type`
- **PoC**: `"LRS"` (Locally Redundant Storage)
- **Production**: `"GRS"` (Geo-Redundant) or `"ZRS"` (Zone-Redundant)
- **Why**:
  - **LRS**: Cheapest, 3 copies in single datacenter (sufficient for PoC)
  - **GRS**: 6 copies across 2 regions (disaster recovery) - West Europe paired with North Europe
  - **ZRS**: 3 copies across 3 availability zones (high availability)
- **Cost Impact (West Europe)**:
  - LRS: $0.018/GB/month
  - GRS: $0.036/GB/month - 2x
  - ZRS: $0.024/GB/month - 1.33x

#### 6. `account_kind`
- **PoC**: `"StorageV2"` (default)
- **Production**: `"StorageV2"` (recommended)
- **Why**: StorageV2 includes all features (hierarchical namespace, etc.)
- **Cost Impact**: None

#### 7. `access_tier`
- **PoC**: `"Hot"` (default)
- **Production**: `"Hot"` (frequent access) or `"Cool"` (infrequent access)
- **Why**:
  - **Hot**: Immediate access, lowest cost for frequent access
  - **Cool**: 50% cheaper, but higher access costs (for archival data)
- **Cost Impact (West Europe)**:
  - Hot: $0.018/GB/month (LRS)
  - Cool: $0.009/GB/month (LRS) - 50% cheaper storage, but $0.009/GB read cost

#### 8. `enable_https_traffic_only`
- **PoC**: `true` (default, recommended)
- **Production**: `true` (required)
- **Why**: Security best practice, encrypts data in transit
- **Cost Impact**: None

#### 9. `min_tls_version`
- **PoC**: `"TLS1_2"` (default)
- **Production**: `"TLS1_2"` (minimum required)
- **Why**: Security compliance
- **Cost Impact**: None

#### 10. `allow_nested_items_to_be_public`
- **PoC**: `false` (default, recommended)
- **Production**: `false` (required for security)
- **Why**: Security best practice, prevents public blob access
- **Cost Impact**: None

#### 11. `shared_access_key_enabled`
- **PoC**: `true` (default, for simplicity)
- **Production**: `false` (use Managed Identity only)
- **Why**: Enhanced security, eliminates key management
- **Cost Impact**: None

#### 12. `network_rules` (Object)
- **PoC**: Not set (allow all networks)
- **Production**: 
  ```hcl
  network_rules {
    default_action = "Deny"
    virtual_network_subnet_ids = [azurerm_subnet.storage.id]
    ip_rules = ["10.0.0.0/24"]
    bypass = ["AzureServices"]
  }
  ```
- **Why**:
  - **PoC**: Simplifies connectivity
  - **Production**: Network isolation, security
- **Cost Impact**: None

#### 13. `blob_properties` (Object)
- **PoC**: Not set
- **Production**: 
  ```hcl
  blob_properties {
    versioning_enabled       = true
    change_feed_enabled      = true
    default_service_version  = "2020-06-12"
    delete_retention_policy {
      days = 7
    }
    container_delete_retention_policy {
      days = 7
    }
    cors_rule {
      allowed_origins    = ["https://example.com"]
      allowed_methods   = ["GET", "POST"]
      allowed_headers   = ["*"]
      exposed_headers   = ["*"]
      max_age_in_seconds = 3600
    }
  }
  ```
- **Why**: Versioning, change feed, soft delete, CORS
- **Cost Impact**: 
  - Versioning: ~$0.018/GB/month additional
  - Change feed: Minimal
  - Soft delete: ~$0.018/GB/month additional

#### 14. `queue_properties`
- **PoC**: Not set
- **Production**: Configure if using Queue storage
- **Why**: Queue-specific settings
- **Cost Impact**: None (unless using queues)

#### 15. `table_properties`
- **PoC**: Not set
- **Production**: Configure if using Table storage
- **Why**: Table-specific settings
- **Cost Impact**: None (unless using tables)

#### 16. `identity` (Object)
- **PoC**: 
  ```hcl
  identity {
    type = "SystemAssigned"
  }
  ```
- **Production**: Same
- **Why**: Required for secure access from other Azure services
- **Cost Impact**: None

#### 17. `tags`
- **PoC**: 
  ```hcl
  tags = {
    Environment = "PoC"
    Purpose     = "ML Workspace Storage"
  }
  ```
- **Production**: 
  ```hcl
  tags = {
    Environment = "Production"
    Purpose     = "ML Workspace Storage"
    Backup      = "Required"
  }
  ```
- **Why**: Resource management
- **Cost Impact**: None

---

## Key Vault - All Fields

> **📋 Quick Reference**: See [Key Vault Parameters Guide](KEY_VAULT_PARAMETERS_GUIDE.md) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Key Vault name (globally unique) |
| `location` | string | Yes | Azure region |
| `resource_group_name` | string | Yes | Resource group name |
| `sku_name` | string | Yes | SKU (standard/premium) |
| `tenant_id` | string | Yes | Azure AD tenant ID |
| `enabled_for_deployment` | bool | No | Enable for VM deployment |
| `enabled_for_template_deployment` | bool | No | Enable for ARM templates |
| `enabled_for_disk_encryption` | bool | No | Enable for disk encryption |
| `enable_rbac_authorization` | bool | No | Use RBAC instead of access policies |
| `soft_delete_retention_days` | int | No | Soft delete retention (7-90 days) |
| `purge_protection_enabled` | bool | No | Enable purge protection |
| `network_acls` | object | No | Network access rules |
| `public_network_access_enabled` | bool | No | Enable public network access |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: `"kv-${project}-${env}"` (must be globally unique)
- **Production**: `"kv-${project}-${env}"` or descriptive name
- **Why**: Globally unique identifier
- **Cost Impact**: None

#### 2. `location`
- **PoC**: `"West Europe"` (Netherlands)
- **Production**: `"West Europe"` (same region as resources using it)
- **Why**: Latency optimization, GDPR compliance
- **Cost Impact**: None

#### 3. `resource_group_name`
- **PoC**: Reference to resource group
- **Production**: Same
- **Why**: Logical grouping
- **Cost Impact**: None

#### 4. `sku_name`
- **PoC**: `"standard"`
- **Production**: `"standard"` or `"premium"` (for HSM keys)
- **Why**:
  - **Standard**: Software-protected keys, sufficient for most cases
  - **Premium**: HSM-protected keys (FIPS 140-2 Level 3), required for compliance
- **Cost Impact**:
  - Standard: $0.03 per 10,000 operations
  - Premium: $0.15 per 10,000 HSM operations (5x more expensive)

#### 5. `tenant_id`
- **PoC**: Data source reference (e.g., `data.azurerm_client_config.current.tenant_id`)
- **Production**: Same
- **Why**: Required for Azure AD integration
- **Cost Impact**: None

#### 6. `enabled_for_deployment`
- **PoC**: `false`
- **Production**: `true` (if VMs need Key Vault access)
- **Why**: Allows VMs to retrieve secrets during deployment
- **Cost Impact**: None

#### 7. `enabled_for_template_deployment`
- **PoC**: `false`
- **Production**: `true` (if using ARM templates)
- **Why**: Allows ARM templates to access secrets
- **Cost Impact**: None

#### 8. `enabled_for_disk_encryption`
- **PoC**: `false`
- **Production**: `true` (if using Azure Disk Encryption)
- **Why**: Required for VM disk encryption
- **Cost Impact**: None

#### 9. `enable_rbac_authorization`
- **PoC**: `false` (use access policies)
- **Production**: `true` (recommended)
- **Why**: 
  - **Access Policies**: Legacy method, simpler
  - **RBAC**: Modern, better integration with Azure AD, recommended
- **Cost Impact**: None

#### 10. `soft_delete_retention_days`
- **PoC**: `7` (minimum)
- **Production**: `90` (maximum)
- **Why**:
  - **PoC**: Minimize storage costs
  - **Production**: Maximum protection period, compliance
- **Cost Impact**: 
  - 7 days: Minimal storage
  - 90 days: ~3x storage cost (but still minimal)

#### 11. `purge_protection_enabled`
- **PoC**: `false`
- **Production**: `true` (recommended)
- **Why**:
  - **PoC**: Can be recreated if accidentally deleted
  - **Production**: Prevents permanent deletion, compliance requirement
- **Cost Impact**: None (feature flag)

#### 12. `network_acls` (Object)
- **PoC**: Not set (allow all networks)
- **Production**: 
  ```hcl
  network_acls {
    default_action = "Deny"
    virtual_network_subnet_ids = [azurerm_subnet.keyvault.id]
    ip_rules = ["10.0.0.0/24"]
    bypass = "AzureServices"
  }
  ```
- **Why**:
  - **PoC**: Simplifies connectivity
  - **Production**: Network isolation, security
- **Cost Impact**: None

#### 13. `public_network_access_enabled`
- **PoC**: `true` (default)
- **Production**: `false` (use Private Endpoints)
- **Why**: Security, network isolation
- **Cost Impact**: 
  - PoC: $0
  - Production: +$7.30/month per private endpoint

#### 14. `tags`
- **PoC**: 
  ```hcl
  tags = {
    Environment = "PoC"
    Purpose     = "Secrets Management"
  }
  ```
- **Production**: 
  ```hcl
  tags = {
    Environment = "Production"
    Purpose     = "Secrets Management"
    Compliance  = "HIPAA"
  }
  ```
- **Why**: Resource management
- **Cost Impact**: None

---

## Application Insights - All Fields

> **⚠️ PoC Note**: If you already have Application Insights or monitoring resources in place, you can reference the existing resource instead of creating a new one. In this case, **Monitoring costs for PoC = $0** as the resource already exists and is being paid for separately.

> **📋 Quick Reference**: See [Application Insights Parameters Guide](APPLICATION_INSIGHTS_PARAMETERS_GUIDE.md) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Application Insights name |
| `location` | string | Yes | Azure region |
| `resource_group_name` | string | Yes | Resource group name |
| `application_type` | string | Yes | Application type (web/other) |
| `workspace_id` | string | No | Log Analytics workspace ID |
| `retention_in_days` | int | No | Data retention (30-730 days) |
| `daily_data_cap_in_gb` | float | No | Daily data ingestion cap |
| `daily_data_cap_notifications_disabled` | bool | No | Disable daily cap notifications |
| `sampling_percentage` | float | No | Sampling percentage (0-100) |
| `disable_ip_masking` | bool | No | Disable IP masking |
| `local_authentication_disabled` | bool | No | Disable local authentication |
| `internet_ingestion_enabled` | bool | No | Enable internet ingestion |
| `internet_query_enabled` | bool | No | Enable internet query |
| `force_customer_storage_for_profiler` | bool | No | Force customer storage for profiler |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: `"appi-${project}-${env}"`
- **Production**: `"appi-${project}-${env}"` or descriptive name
- **Why**: Clear identification
- **Cost Impact**: None

#### 2. `location`
- **PoC**: `"West Europe"` (Netherlands)
- **Production**: `"West Europe"` (same region as application)
- **Why**: Latency optimization, GDPR compliance
- **Cost Impact**: None

#### 3. `resource_group_name`
- **PoC**: Reference to resource group
- **Production**: Same
- **Why**: Logical grouping
- **Cost Impact**: None

#### 4. `application_type`
- **PoC**: `"web"` (default)
- **Production**: `"web"` or `"other"`
- **Why**: Determines default configuration
- **Cost Impact**: None

#### 5. `workspace_id`
- **PoC**: Reference to existing Log Analytics workspace (if available) or not set (classic mode)
- **Production**: Reference to Log Analytics workspace (workspace mode)
- **Why**:
  - **PoC with existing monitoring**: Use existing workspace - **$0 cost**
  - **Classic**: Simpler, but limited features
  - **Workspace Mode**: Better integration, cost optimization (30-50% savings)
- **Cost Impact**: 
  - **Using existing monitoring**: $0 (already paid for)
  - **New Classic**: Standard pricing ($12 for 10GB/month)
  - **New Workspace Mode**: 30-50% cost reduction

#### 6. `retention_in_days`
- **PoC**: `90` (default)
- **Production**: `90` or `730` (for compliance)
- **Why**:
  - **90 days**: Sufficient for most analysis
  - **730 days**: Compliance, long-term analysis
- **Cost Impact**: 
  - 90 days: Included in base price
  - 730 days: Additional storage costs (~$0.10/GB/month)

#### 7. `daily_data_cap_in_gb`
- **PoC**: `100` (default)
- **Production**: Set based on expected volume
- **Why**: Prevents unexpected cost spikes
- **Cost Impact**: Caps daily ingestion costs

#### 8. `daily_data_cap_notifications_disabled`
- **PoC**: `false` (receive notifications)
- **Production**: `false` (monitor daily caps)
- **Why**: Alerts when approaching daily cap
- **Cost Impact**: None

#### 9. `sampling_percentage`
- **PoC**: `100` (no sampling, full data)
- **Production**: `50` or `25` (adaptive sampling)
- **Why**:
  - **PoC**: Complete data for analysis
  - **Production**: Reduces costs while maintaining data quality
- **Cost Impact**: 
  - 100%: Full cost
  - 50%: 50% cost reduction
  - 25%: 75% cost reduction

#### 10. `disable_ip_masking`
- **PoC**: `false` (mask IPs by default)
- **Production**: `false` (privacy compliance)
- **Why**: Privacy compliance (GDPR, etc.)
- **Cost Impact**: None

#### 11. `local_authentication_disabled`
- **PoC**: `false` (allow local auth)
- **Production**: `true` (Azure AD only)
- **Why**: Enhanced security
- **Cost Impact**: None

#### 12. `internet_ingestion_enabled`
- **PoC**: `true` (default)
- **Production**: `false` (use Private Endpoints)
- **Why**: Security, network isolation
- **Cost Impact**: 
  - PoC: $0
  - Production: +$7.30/month per private endpoint

#### 13. `internet_query_enabled`
- **PoC**: `true` (default)
- **Production**: `false` (use Private Endpoints)
- **Why**: Security, network isolation
- **Cost Impact**: 
  - PoC: $0
  - Production: +$7.30/month per private endpoint

#### 14. `force_customer_storage_for_profiler`
- **PoC**: `false`
- **Production**: `false` (unless specific requirements)
- **Why**: Use customer storage for profiler data
- **Cost Impact**: Additional storage costs if enabled

#### 15. `tags`
- **PoC**: 
  ```hcl
  tags = {
    Environment = "PoC"
    Purpose     = "ML Monitoring"
  }
  ```
- **Production**: 
  ```hcl
  tags = {
    Environment = "Production"
    Purpose     = "ML Monitoring"
    Compliance  = "SOC2"
  }
  ```
- **Why**: Resource management
- **Cost Impact**: None

---

## Virtual Network - All Fields

> **📋 Quick Reference**: See [Networking Parameters Guide](NETWORKING_PARAMETERS_GUIDE.md#virtual-network-parameters) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | VNet name |
| `location` | string | Yes | Azure region |
| `resource_group_name` | string | Yes | Resource group name |
| `address_space` | list(string) | Yes | Address space (CIDR) |
| `dns_servers` | list(string) | No | Custom DNS servers |
| `ddos_protection_plan` | object | No | DDoS protection plan |
| `bgp_community` | string | No | BGP community |
| `edge_zone` | string | No | Edge zone |
| `flow_timeout_in_minutes` | int | No | Flow timeout |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: `"vnet-${project}-${env}"`
- **Production**: `"vnet-${project}-${env}"` or descriptive name
- **Why**: Clear identification
- **Cost Impact**: None

#### 2. `location`
- **PoC**: `"West Europe"` (Netherlands)
- **Production**: `"West Europe"` (same region as resources)
- **Why**: Must be in same region as resources
- **Cost Impact**: None

#### 3. `resource_group_name`
- **PoC**: Reference to resource group
- **Production**: Same
- **Why**: Logical grouping
- **Cost Impact**: None

#### 4. `address_space`
- **PoC**: `["10.0.0.0/16"]`
- **Production**: `["10.0.0.0/16"]` or larger with proper subnetting
- **Why**: 
  - **10.0.0.0/16**: 65,536 IP addresses (sufficient for most cases)
  - **Larger**: More addresses if needed
- **Cost Impact**: None (VNet is free regardless of region)

#### 5. `dns_servers`
- **PoC**: Not set (use Azure default)
- **Production**: Set custom DNS if required
- **Why**: 
  - **Default**: Azure-provided DNS (sufficient for most cases)
  - **Custom**: Required for on-premises integration
- **Cost Impact**: None

#### 6. `ddos_protection_plan` (Object)
- **PoC**: Not set (or Basic if available)
- **Production**: 
  ```hcl
  ddos_protection_plan {
    id     = azurerm_network_ddos_protection_plan.ddos.id
    enable = true
  }
  ```
- **Why**:
  - **PoC**: Basic (free) sufficient for testing
  - **Production**: Standard required for DDoS protection
- **Cost Impact**: 
  - Basic: Free
  - Standard: ~$2,944/month (fixed cost)

#### 7. `bgp_community`
- **PoC**: Not set
- **Production**: Set if using BGP routing
- **Why**: BGP community tags for routing
- **Cost Impact**: None

#### 8. `edge_zone`
- **PoC**: Not set
- **Production**: Set if using edge zones
- **Why**: Edge computing scenarios
- **Cost Impact**: None

#### 9. `flow_timeout_in_minutes`
- **PoC**: `4` (default)
- **Production**: `4` (default) or adjust based on requirements
- **Why**: Controls flow timeout for network flows
- **Cost Impact**: None

#### 10. `tags`
- **PoC**: 
  ```hcl
  tags = {
    Environment = "PoC"
    Purpose     = "Network Isolation"
  }
  ```
- **Production**: 
  ```hcl
  tags = {
    Environment = "Production"
    Purpose     = "Network Isolation"
    Network     = "Production"
  }
  ```
- **Why**: Resource management
- **Cost Impact**: None

---

## Network Security Group - All Fields

> **📋 Quick Reference**: See [Networking Parameters Guide](NETWORKING_PARAMETERS_GUIDE.md#network-security-group-parameters) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | NSG name |
| `location` | string | Yes | Azure region |
| `resource_group_name` | string | Yes | Resource group name |
| `security_rule` | list(object) | No | Security rules |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: `"nsg-${project}-${env}"`
- **Production**: `"nsg-${project}-${env}"` or descriptive name
- **Why**: Clear identification
- **Cost Impact**: None

#### 2. `location`
- **PoC**: Same as VNet
- **Production**: Same as VNet
- **Why**: Must match VNet region
- **Cost Impact**: None

#### 3. `resource_group_name`
- **PoC**: Reference to resource group
- **Production**: Same
- **Why**: Logical grouping
- **Cost Impact**: None

#### 4. `security_rule` (List of Objects)
Each rule has:
- `name`: Rule name
- `priority`: Priority (100-4096, lower = higher priority)
- `direction`: Inbound/Outbound
- `access`: Allow/Deny
- `protocol`: Tcp/Udp/Icmp/Any
- `source_port_range`: Source port(s)
- `destination_port_range`: Destination port(s)
- `source_address_prefix`: Source IP/CIDR
- `destination_address_prefix`: Destination IP/CIDR

**PoC Configuration:**
```hcl
security_rule {
  name                       = "AllowWeb"
  priority                   = 100
  direction                  = "Inbound"
  access                     = "Allow"
  protocol                   = "Tcp"
  source_port_range          = "*"
  destination_port_ranges    = ["80", "443"]
  source_address_prefix       = "*"
  destination_address_prefix = "*"
}

security_rule {
  name                       = "DenyAllInbound"
  priority                   = 4096
  direction                  = "Inbound"
  access                     = "Deny"
  protocol                   = "*"
  source_port_range          = "*"
  destination_port_range     = "*"
  source_address_prefix       = "*"
  destination_address_prefix = "*"
}
```

**Production Configuration:**
```hcl
security_rule {
  name                       = "AllowHTTPSFromVNet"
  priority                   = 100
  direction                  = "Inbound"
  access                     = "Allow"
  protocol                   = "Tcp"
  source_port_range          = "*"
  destination_port_range     = "443"
  source_address_prefix      = "10.0.0.0/16"
  destination_address_prefix = "*"
}

security_rule {
  name                       = "AllowSSHFromBastion"
  priority                   = 110
  direction                  = "Inbound"
  access                     = "Allow"
  protocol                   = "Tcp"
  source_port_range          = "*"
  destination_port_range     = "22"
  source_address_prefix      = "10.0.2.0/26"  # Bastion subnet
  destination_address_prefix = "*"
}
```

**Why:**
- **PoC**: Minimal rules, allow web traffic
- **Production**: Least privilege, specific IP ranges, deny by default

**Cost Impact:**
- First 25 rules: Free
- Additional rules: $0.01/rule/month

#### 5. `tags`
- **PoC**: 
  ```hcl
  tags = {
    Environment = "PoC"
  }
  ```
- **Production**: 
  ```hcl
  tags = {
    Environment = "Production"
    Security    = "High"
  }
  ```
- **Why**: Resource management
- **Cost Impact**: None

---

## Private Endpoint - All Fields

> **📋 Quick Reference**: See [Networking Parameters Guide](NETWORKING_PARAMETERS_GUIDE.md#private-endpoint-parameters) for consolidated PoC vs Production parameter tables and cost summaries.

### Complete Field List

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Private endpoint name |
| `location` | string | Yes | Azure region |
| `resource_group_name` | string | Yes | Resource group name |
| `subnet_id` | string | Yes | Subnet ID |
| `private_service_connection` | object | Yes | Service connection |
| `private_dns_zone_group` | object | No | Private DNS zone group |
| `tags` | map(string) | No | Resource tags |

### Field-by-Field Configuration

#### 1. `name`
- **PoC**: Not used (private endpoints disabled)
- **Production**: `"pe-${service}-${env}"` (e.g., `"pe-storage-prod"`)
- **Why**: Clear identification
- **Cost Impact**: None

#### 2. `location`
- **PoC**: N/A
- **Production**: Same as resource being connected
- **Why**: Must match resource region
- **Cost Impact**: None

#### 3. `resource_group_name`
- **PoC**: N/A
- **Production**: Reference to resource group
- **Why**: Logical grouping
- **Cost Impact**: None

#### 4. `subnet_id`
- **PoC**: N/A
- **Production**: Reference to private endpoint subnet
- **Why**: Required for network placement
- **Cost Impact**: None

#### 5. `private_service_connection` (Object)
- **PoC**: N/A
- **Production**: 
  ```hcl
  private_service_connection {
    name                           = "pe-connection-storage"
    private_connection_resource_id = azurerm_storage_account.aml_storage.id
    subresource_names              = ["blob"]
    is_manual_connection           = false
  }
  ```
- **Why**: Defines connection to Azure service
- **Cost Impact**: None (but requires private endpoint cost)

#### 6. `private_dns_zone_group` (Object)
- **PoC**: N/A
- **Production**: 
  ```hcl
  private_dns_zone_group {
    name                 = "default"
    private_dns_zone_ids = [azurerm_private_dns_zone.blob.id]
  }
  ```
- **Why**: Automatic DNS resolution for private endpoints
- **Cost Impact**: 
  - DNS queries: $0.175 per million (negligible)

#### 7. `tags`
- **PoC**: N/A
- **Production**: 
  ```hcl
  tags = {
    Environment = "Production"
    Service     = "Storage"
  }
  ```
- **Why**: Resource management
- **Cost Impact**: None

**Private Endpoint Cost (West Europe):**
- **Per Endpoint**: $0.01/hour = $7.30/month
- **Typical Production Setup**: 5-10 endpoints = $36.50-73/month

---

## Summary: Key Cost Drivers

> **📋 Quick Reference**: For detailed cost breakdowns by resource, see the individual parameter guides listed at the top of this document.

### PoC vs Production Cost Comparison (West Europe)

| Resource Category | PoC Monthly (USD) | Production Monthly (USD) | Difference |
|------------------|------------------|-------------------------|------------|
| **Compute** | $67 | $578 | +$511 |
| **Workspace/Platform** | $0 | $207 | +$207 |
| **Data Services** | $30 | $200 | +$170 |
| **Storage** | **$0** ⚠️ | $40 | +$40 |
| **Security/Networking** | $0 | $73 | +$73 |
| **Monitoring** | **$0** ⚠️ | $109 | +$109 |
| **Total** | **$97** | **$1,307** | **+$1,210** |

**⚠️ PoC Cost Notes:**
- **Storage**: $0 - Using existing Storage Account (already in place)
- **Monitoring**: $0 - Using existing Application Insights/Monitoring (already in place)
- If creating new Storage/Monitoring resources, add $14 to PoC total

**Data Services Breakdown (Event Hubs):**

**PoC - $30/month:**
- Event Hubs Namespace (base cost): $0/month
- Throughput Units (1 TU × $30): $30/month
  - 1MB/s ingress, 2MB/s egress capacity
  - 1-day message retention (included)
  - Kafka protocol enabled
  - Auto-inflate disabled (prevents cost spikes)
  - Minimal data ingress/egress (~10GB ingress, ~20GB egress = $0.30)
  - **Total: ~$30/month**

**Production - $200/month:**
- Event Hubs Namespace (base cost): $0/month
- Throughput Units (5 TUs × $30): $150/month
  - 5MB/s ingress, 10MB/s egress capacity
  - 7-day message retention = ~$7.70/month additional (for 100GB retention)
  - Kafka protocol enabled
  - Auto-inflate enabled (up to 10 TUs for scaling)
  - Capture enabled (archive to ADLS) = ~$2-5/month storage
  - Higher data ingress/egress volumes = ~$5-10/month
  - **Total: ~$200/month**

**Key Differences:**
- **Throughput Units**: 1 TU (PoC) vs 5 TUs (Production) = 5x base cost
- **Retention**: 1 day (PoC) vs 7 days (Production) = additional storage costs
- **Capture**: Disabled (PoC) vs Enabled (Production) = additional storage
- **Auto-inflate**: Disabled (PoC) vs Enabled (Production) = automatic scaling capability

**PoC Cost Savings**: By using existing Storage and Monitoring resources, PoC costs are reduced by **$14 per month** (from $111 to $97).

### Top 5 Cost Optimization Strategies

1. **Use Reserved Instances**: 30-72% savings on compute (1-3 year commitments)
2. **Right-size Resources**: Monitor and adjust based on actual usage
3. **Implement Auto-scaling**: Scale to zero when idle
4. **Use Low-priority/Spot VMs**: 60-90% savings for non-critical workloads
5. **Optimize Storage**: Use appropriate access tiers (Hot/Cool/Archive)

### Estimated Optimized Production Cost (West Europe)

With all optimizations: **~$800-900/month** (vs $1,307/month)
**Savings**: **~$400-500/month** (30-40% reduction)

**West Europe Pricing Notes:**
- Prices are typically 5-10% higher than US East region
- Competitive within EU regions (similar to North Europe, France Central)
- VAT may apply (typically 19-21% in EU countries)
- Consider Reserved Instances for 30-72% savings on compute (1-3 year commitments)

---

## Conclusion

This guide covers **every field** available for each Azure resource in the migration setup. Each field choice impacts:
- **Functionality**: What the resource can do
- **Security**: How secure the resource is
- **Cost**: How much it costs to operate
- **Compliance**: Whether it meets regulatory requirements

Choose PoC configurations for **cost minimization** and **simplicity**, and production configurations for **performance**, **security**, **reliability**, and **compliance**.
