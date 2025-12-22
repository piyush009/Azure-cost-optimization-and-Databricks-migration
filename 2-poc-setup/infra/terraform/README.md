# Terraform Infrastructure Code

This directory contains Terraform code to provision Azure resources for the Databricks migration PoC.

## Files

- `main.tf` - Main Terraform configuration and provider setup
- `variables.tf` - Variable definitions
- `azure_ml.tf` - Azure ML workspace and compute resources
- `azure_data_factory.tf` - Azure Data Factory resources
- `event_hubs.tf` - Event Hubs namespace and hubs
- `networking.tf` - Virtual network and networking components
- `outputs.tf` - Output values
- `terraform.tfvars.example` - Example variables file

## Quick Start

1. **Copy the example variables file**:
   ```bash
   cp terraform.tfvars.example terraform.tfvars
   ```

2. **Edit `terraform.tfvars`** with your values:
   - Update `project_name`
   - Set `location` to your preferred Azure region
   - Adjust resource sizes as needed

3. **Initialize Terraform**:
   ```bash
   terraform init
   ```

4. **Review the plan**:
   ```bash
   terraform plan
   ```

5. **Apply the configuration**:
   ```bash
   terraform apply
   ```

6. **Destroy resources when done** (to avoid costs):
   ```bash
   terraform destroy
   ```

## Variables

Key variables you may want to customize:

- `project_name` - Project identifier
- `environment` - Environment name (dev, poc, prod)
- `location` - Azure region
- `ml_compute_instance_size` - Size of ML compute instance
- `ml_compute_cluster_vm_size` - VM size for ML compute cluster
- `enable_private_endpoints` - Enable private endpoints (default: false for PoC)

## Cost Optimization

The Terraform configuration includes several cost optimizations:

- **Basic SKU** for Azure ML workspace (free)
- **Low-priority VMs** for compute clusters (60-80% cheaper)
- **Auto-scaling** to 0 nodes when not in use
- **Auto-shutdown** for compute instances
- **Standard LRS** storage (cheapest option)

## Remote State (Optional)

To use remote state storage, uncomment and configure the backend in `main.tf`:

```hcl
backend "azurerm" {
  resource_group_name  = "terraform-state-rg"
  storage_account_name = "terraformstate"
  container_name       = "tfstate"
  key                  = "databricks-migration.terraform.tfstate"
}
```

## Outputs

After applying, Terraform will output:
- Resource group name
- Azure ML workspace name and ID
- Data Factory name and ID
- Event Hubs namespace name
- Storage account name
- Key Vault name
- Virtual network name

Use these outputs to configure your applications and scripts.

