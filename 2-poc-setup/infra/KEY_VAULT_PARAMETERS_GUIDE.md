# Key Vault Configuration Parameters: PoC vs Production

This document provides a consolidated guide for all Azure Key Vault parameters for both PoC and Production environments.

## Key Vault Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | `kv-{project}-{env}` (globally unique) | `kv-{project}-{env}` or descriptive | Globally unique identifier | None |
| **Location** | `West Europe` | `West Europe` | Latency optimization | None |
| **Resource Group** | Reference to resource group | Same | Logical grouping | None |
| **SKU** | `standard` | `standard` or `premium` | Software-protected keys for PoC<br>HSM-protected keys for compliance | Standard: $0.03/10K operations<br>Premium: $0.15/10K HSM operations |
| **Tenant ID** | Reference to Azure AD tenant | Same | Required for Azure AD integration | None |
| **Enabled for Deployment** | `false` | `true` (if VMs need access) | Allows VMs to retrieve secrets | None |
| **Enabled for Template Deployment** | `false` | `true` (if using ARM templates) | Allows ARM templates to access secrets | None |
| **Enabled for Disk Encryption** | `false` | `true` (if using Azure Disk Encryption) | Required for VM disk encryption | None |
| **RBAC Authorization** | `false` (use access policies) | `true` (recommended) | Legacy method for PoC<br>Modern RBAC for production | None |
| **Soft Delete Retention** | `7` days (minimum) | `90` days (maximum) | Minimize storage costs<br>Maximum protection period | Minimal storage cost |
| **Purge Protection** | `false` | `true` (recommended) | Can be recreated if deleted<br>Prevents permanent deletion | None (feature flag) |
| **Network ACLs** | Not set (allow all) | Deny with VNet/IP rules | Simplifies PoC<br>Network isolation for production | None |
| **Public Network Access** | `Enabled` (true) | `Disabled` (false, use Private Endpoints) | Simplifies connectivity<br>Security, network isolation | PoC: $0<br>Production: +$7.30/month per endpoint |
| **Tags** | Environment, Purpose tags | Environment, Compliance tags | Resource management | None |

### PoC Configuration Summary

```hcl
# Key Vault - PoC
Name:                    "kv-{project}-poc"
Location:                "West Europe"
SKU:                     standard
Tenant ID:               Reference to Azure AD tenant
Deployment:              Disabled
Template Deployment:     Disabled
Disk Encryption:         Disabled
RBAC:                    false (Access Policies)
Soft Delete:             7 days
Purge Protection:        false
Network ACLs:            Allow all
Public Network:          Enabled

# Monthly Cost: ~$0.30/month (100 operations, 10 secrets)
```

### Production Configuration Summary

```hcl
# Key Vault - Production
Name:                    "kv-{project}-prod"
Location:                "West Europe"
SKU:                     standard or premium
Tenant ID:               Reference to Azure AD tenant
Deployment:              true (if needed)
Template Deployment:     true (if needed)
Disk Encryption:         true (if needed)
RBAC:                    true (recommended)
Soft Delete:             90 days
Purge Protection:        true
Network ACLs:            Deny with VNet/IP rules
Public Network:          Disabled (Private Endpoints)

# Monthly Cost: ~$10-20/month (with private endpoint)
```

---

## Cost Breakdown

### PoC Total Cost: ~$0.30/month

| Component | Cost |
|-----------|------|
| Standard SKU Operations (100 operations) | $0.003/month |
| Storage (10 secrets/keys) | $0.30/month |
| **Total** | **~$0.30/month** |

### Production Total Cost: ~$10-20/month

| Component | Cost |
|-----------|------|
| Standard SKU Operations (1,000 operations) | $0.03/month |
| Premium SKU HSM Operations (1,000 operations) | $0.15/month |
| Storage (50 secrets/keys) | $1.50/month |
| Private Endpoints (1-2) | $7.30-14.60/month |
| Log Analytics (logging) | $2-5/month |
| **Total** | **~$10-20/month** |

---

## Key Differences Summary

| Aspect | PoC | Production | Cost Impact |
|--------|-----|------------|-------------|
| **SKU** | Standard | Standard or Premium | Premium is 5x more expensive |
| **RBAC** | Access Policies | RBAC (recommended) | None |
| **Soft Delete** | 7 days | 90 days | Minimal storage difference |
| **Purge Protection** | Disabled | Enabled | None (feature flag) |
| **Network Access** | Public | Private Endpoints | +$7.30/month per endpoint |
| **Logging** | Not configured | Diagnostic Settings enabled | +$2-5/month |

---

## Quick Reference: Parameter Values

### PoC - All Parameters at a Glance

- **SKU**: `standard`
- **RBAC**: `false` (Access Policies)
- **Soft Delete**: `7 days`
- **Purge Protection**: `false`
- **Network**: Allow all (Public)
- **Cost: ~$0.30/month**

### Production - All Parameters at a Glance

- **SKU**: `standard` or `premium`
- **RBAC**: `true` (recommended)
- **Soft Delete**: `90 days`
- **Purge Protection**: `true`
- **Network**: Private Endpoints
- **Cost: ~$10-20/month**

---

## Recommendations

### For PoC:
✅ Use Standard SKU  
✅ Use Access Policies (simpler)  
✅ 7-day soft delete retention  
✅ Disable purge protection  
✅ Allow public network access  
✅ Minimal logging  

### For Production:
✅ Use Standard SKU (or Premium for HSM keys)  
✅ Enable RBAC authorization  
✅ 90-day soft delete retention  
✅ Enable purge protection  
✅ Use Private Endpoints  
✅ Enable diagnostic logging  
✅ Configure access policies/RBAC with least privilege  

---

## Cost Optimization Tips

1. **Minimize Operations**: Reduce unnecessary key/secret operations
2. **Use Standard SKU**: Unless HSM keys are required (Premium is 5x more expensive)
3. **Right-size Retention**: Use minimum soft delete retention needed
4. **Monitor Usage**: Track operations and storage to optimize
5. **Use Managed Identity**: Eliminates need for shared access keys

---

## SKU Comparison

| SKU | Key Type | Cost per 10K Operations | Use Case |
|-----|----------|-------------------------|----------|
| **Standard** | Software-protected | $0.03 | Most use cases, sufficient for PoC |
| **Premium** | HSM-protected | $0.15 | FIPS 140-2 Level 3, compliance requirements |

---

## Next Steps

1. **For PoC**: Use Standard SKU with public access
2. **For Production**: Use Standard or Premium with private endpoints
3. **Enable RBAC**: Migrate from Access Policies to RBAC
4. **Configure Logging**: Enable diagnostic settings for audit
5. **Set Up Alerts**: Monitor key vault access and operations

