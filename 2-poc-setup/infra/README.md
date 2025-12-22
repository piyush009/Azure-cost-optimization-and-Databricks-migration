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
