# Azure ML Workspace Configuration Parameters: PoC vs Production

This document provides a consolidated guide for all Azure ML Workspace parameters for both PoC and Production environments.

## Azure ML Workspace Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | `aml-ws-poc` or `aml-ws-${env}` | `aml-ws-prod` or `aml-ws-${env}` | Clear identification | None |
| **Location** | `West Europe` | `West Europe` | GDPR compliance, EU data residency | None |
| **Resource Group** | Reference to resource group | Same | Logical grouping | None |
| **SKU Name** | `Basic` | `Enterprise` | Basic is free, includes core features<br>Enterprise has SLA, MLOps, support | Basic: $0/month<br>Enterprise: $200/month |
| **Application Insights ID** | Reference to existing or create new | Reference to existing or create new | Required for logging and monitoring | See Application Insights section |
| **Key Vault ID** | Reference to Key Vault | Same | Required for secrets management | See Key Vault section |
| **Storage Account ID** | Reference to existing or create new | Reference to existing or create new | Required for workspace data | See Storage Account section |
| **Identity Type** | `SystemAssigned` | `SystemAssigned` or `UserAssigned` | Automatic identity management | None (free) |
| **Public Network Access** | `Enabled` | `Disabled` (use Private Endpoints) | Simplifies PoC connectivity<br>Network isolation for production | PoC: $0<br>Production: +$7.30/month per endpoint |
| **Image Build Compute** | Not set (use default) | Specify dedicated compute | Default sufficient for PoC<br>Dedicated for faster builds | Additional compute costs if specified |
| **Primary User Assigned Identity** | Not set | Set if using UserAssigned identity | Only needed for UserAssigned type | None |
| **V1 Legacy Mode** | `Disabled` (false) | `Disabled` (false) | Disable v1 API unless needed | None |
| **Encryption** | Not set (default encryption) | Customer-managed keys | Default sufficient for PoC<br>CMK for compliance | Key Vault key costs (~$1/month) |
| **High Business Impact (HBI)** | `Disabled` (false) | `Enabled` (true) if required | Not needed for PoC<br>Required for HIPAA/PCI-DSS | None (feature flag) |
| **Tags** | Environment, Project tags | Environment, Compliance tags | Resource management | None |

### PoC Configuration Summary

```hcl
# Azure ML Workspace - PoC
Name:                    "aml-ws-poc"
Location:                "West Europe"
SKU:                     "Basic"
Application Insights:    Reference to existing or create new
Key Vault:               Reference to Key Vault
Storage Account:         Reference to existing or create new
Identity:                SystemAssigned
Public Network Access:   Enabled
Encryption:              Default (Microsoft-managed)
HBI:                     Disabled

# Monthly Cost: $0 (Basic SKU is free)
```

### Production Configuration Summary

```hcl
# Azure ML Workspace - Production
Name:                    "aml-ws-prod"
Location:                "West Europe"
SKU:                     "Enterprise"
Application Insights:    Reference to existing or create new
Key Vault:               Reference to Key Vault (with enhanced security)
Storage Account:         Reference to existing or create new (GRS/ZRS)
Identity:                SystemAssigned (or UserAssigned)
Public Network Access:   Disabled (use Private Endpoints)
Encryption:              Customer-managed keys (CMK)
HBI:                     Enabled (if handling sensitive data)

# Monthly Cost: $200 (Enterprise SKU) + $7.30/month per private endpoint
```

---

## Cost Breakdown

### PoC Total Cost: $0/month

| Component | Cost |
|-----------|------|
| Workspace (Basic SKU) | $0/month |
| Application Insights | $0 (if using existing) or $12/month (if new) |
| Key Vault | $0.30/month |
| Storage Account | $0 (if using existing) or $2/month (if new) |
| **Total** | **$0-14/month** |

### Production Total Cost: $207-220/month

| Component | Cost |
|-----------|------|
| Workspace (Enterprise SKU) | $200/month |
| Private Endpoints (1-2) | $7.30-14.60/month |
| Application Insights | $0 (if using existing) or $109/month (if new) |
| Key Vault (with private endpoint) | $20/month |
| Storage Account (GRS) | $0 (if using existing) or $40/month (if new) |
| Encryption Keys (CMK) | $1/month |
| **Total** | **$207-220/month** (workspace only)<br>**$336-378/month** (with all new resources) |

---

## Key Differences Summary

| Aspect | PoC | Production | Cost Impact |
|--------|-----|------------|-------------|
| **SKU** | Basic (free) | Enterprise | +$200/month |
| **Public Network** | Enabled | Disabled (Private Endpoints) | +$7.30/month per endpoint |
| **Encryption** | Default | Customer-managed keys | +$1/month |
| **HBI Workspace** | Disabled | Enabled (if required) | None |
| **Identity** | SystemAssigned | SystemAssigned or UserAssigned | None |

---

## Quick Reference: Parameter Values

### PoC - All Parameters at a Glance

- **SKU**: `Basic`
- **Public Network**: `Enabled`
- **Identity**: `SystemAssigned`
- **Encryption**: Default (Microsoft-managed)
- **HBI**: `Disabled`
- **Cost: $0/month** (workspace only)

### Production - All Parameters at a Glance

- **SKU**: `Enterprise`
- **Public Network**: `Disabled` (Private Endpoints)
- **Identity**: `SystemAssigned` (or UserAssigned)
- **Encryption**: Customer-managed keys
- **HBI**: `Enabled` (if required)
- **Cost: $200/month** (workspace) + $7.30/month per private endpoint

---

## Recommendations

### For PoC:
✅ Use Basic SKU (free)  
✅ Enable Public Network Access  
✅ Use SystemAssigned Identity  
✅ Use Default Encryption  
✅ Disable HBI (unless testing compliance features)  

### For Production:
✅ Use Enterprise SKU (SLA, MLOps, support)  
✅ Disable Public Network Access (use Private Endpoints)  
✅ Use SystemAssigned Identity (or UserAssigned for advanced scenarios)  
✅ Enable Customer-managed Keys for encryption  
✅ Enable HBI if handling sensitive data (HIPAA, PCI-DSS)  

---

## Dependencies

The Azure ML Workspace requires:
1. **Application Insights** - For logging and monitoring
2. **Key Vault** - For secrets and credentials
3. **Storage Account** - For workspace data storage

These can be:
- **Existing resources** (cost = $0 additional)
- **New resources** (see respective parameter guides for costs)

---

## Next Steps

1. **For PoC**: Use Basic SKU with public network access
2. **For Production**: Use Enterprise SKU with private endpoints
3. **Plan Dependencies**: Ensure Application Insights, Key Vault, and Storage Account are available
4. **Consider HBI**: Enable if handling sensitive data requiring compliance

