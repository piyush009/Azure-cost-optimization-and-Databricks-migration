# Azure Resource Provisioning Guide for PoC

This directory contains Terraform templates and detailed guides for provisioning Azure resources for the Databricks to Azure migration PoC.

## 📖 Comprehensive Resource Configuration Guide

**👉 [RESOURCE_CONFIGURATION_GUIDE.md](RESOURCE_CONFIGURATION_GUIDE.md)** - **START HERE!**

This comprehensive guide explains:
- All resources being created for PoC
- Every field/option chosen and why
- Cost impact of each choice
- Production configuration recommendations
- Cost comparison: PoC vs Production
- Cost optimization strategies

## 📋 Individual Resource Parameter Guides

Quick reference guides for each resource with consolidated PoC vs Production parameters:

1. **[Event Hubs Parameters](EVENT_HUBS_PARAMETERS_GUIDE.md)** - Event Hubs namespace and hub configuration
2. **[Azure ML Workspace Parameters](AZURE_ML_WORKSPACE_PARAMETERS_GUIDE.md)** - ML workspace configuration
3. **[Azure ML Compute Parameters](AZURE_ML_COMPUTE_PARAMETERS_GUIDE.md)** - Compute instance and cluster configuration
4. **[Azure Data Factory Parameters](AZURE_DATA_FACTORY_PARAMETERS_GUIDE.md)** - ADF and Integration Runtime configuration
5. **[Storage Account Parameters](STORAGE_ACCOUNT_PARAMETERS_GUIDE.md)** - Storage account configuration
6. **[Key Vault Parameters](KEY_VAULT_PARAMETERS_GUIDE.md)** - Key Vault configuration
7. **[Application Insights Parameters](APPLICATION_INSIGHTS_PARAMETERS_GUIDE.md)** - Monitoring configuration
8. **[Networking Parameters](NETWORKING_PARAMETERS_GUIDE.md)** - VNet, NSG, Private Endpoints configuration

## Additional Guides

- **[Kafka Streaming with Event Hubs](KAFKA_EVENT_HUBS_GUIDE.md)** - How to stream Kafka data through Event Hubs

## Resource Provisioning Guides

1. [Azure ML Workspace](azure_ml_workspace.md)
2. [Azure Data Factory](data_factory.md)
3. [Azure Synapse Analytics](synapse_analytics.md)
4. [Azure Storage](storage_account.md)
5. [Networking](networking.md)

## Cost Estimation

| Resource | Estimated Monthly Cost (PoC) | Notes |
|----------|----------------------------|-------|
| Azure ML Workspace | $50-100 | Basic tier, minimal compute |
| Azure Data Factory | $20-50 | Pipeline executions only |
| Azure Synapse | $100-200 | Serverless SQL pool |
| Storage Account | $10-20 | Hot tier, minimal data |
| Networking | $20-30 | Basic networking components |
| **Total** | **$200-400** | Monthly estimate for PoC |

## Prerequisites

- Azure Subscription with Owner permissions
- Azure CLI installed and logged in
- Terraform v1.0+ installed

## Usage

1. Copy `terraform.tfvars.example` to `terraform.tfvars`
2. Update the variables in `terraform.tfvars`
3. Run Terraform commands:
   ```bash
   terraform init
   terraform plan
   terraform apply
   ```

## Cleanup

To avoid unnecessary charges, remember to destroy resources after PoC completion:
```bash
terraform destroy
```
