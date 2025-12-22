# Storage Account Configuration Parameters: PoC vs Production

This document provides a consolidated guide for all Azure Storage Account parameters for both PoC and Production environments.

## Storage Account Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | `st{project}{env}001` (globally unique) | `st{project}{env}001` or descriptive | Globally unique identifier | None |
| **Location** | `West Europe` | `West Europe` or multi-region for DR | GDPR compliance, data residency | None |
| **Resource Group** | Reference to resource group | Same | Logical grouping | None |
| **Account Tier** | `Standard` | `Standard` or `Premium` | Lower cost for PoC<br>Higher IOPS for production | Standard: $0.018/GB/month<br>Premium: $0.054/GB/month (3x) |
| **Account Replication** | `LRS` | `GRS` or `ZRS` | Cheapest for PoC<br>Disaster recovery for production | LRS: $0.018/GB/month<br>GRS: $0.036/GB/month (2x)<br>ZRS: $0.024/GB/month (1.33x) |
| **Account Kind** | `StorageV2` | `StorageV2` | Includes all features | None |
| **Access Tier** | `Hot` | `Hot` or `Cool` | Immediate access for PoC<br>Cool for archival data | Hot: $0.018/GB/month<br>Cool: $0.009/GB/month (50% cheaper) |
| **HTTPS Only** | `Enabled` (true) | `Enabled` (true) | Security best practice | None |
| **Minimum TLS** | `1.2` | `1.2` | Security compliance | None |
| **Allow Public Access** | `Disabled` (false) | `Disabled` (false) | Security best practice | None |
| **Shared Access Keys** | `Enabled` (true) | `Disabled` (false) | Simplifies PoC<br>Use Managed Identity for production | None |
| **Network Rules** | Not set (allow all) | Deny with VNet/IP rules | Simplifies PoC<br>Network isolation for production | None |
| **Blob Properties** | Not set | Versioning, Change Feed, Soft Delete | Not needed for PoC<br>Required for production | Versioning: +$0.018/GB/month<br>Soft Delete: +$0.018/GB/month |
| **Identity** | `SystemAssigned` | `SystemAssigned` | Required for secure access | None (free) |
| **Tags** | Environment, Purpose tags | Environment, Backup, Compliance tags | Resource management | None |

### PoC Configuration Summary

```hcl
# Storage Account - PoC
Name:                    "st{project}poc001"
Location:                "West Europe"
Account Tier:            Standard
Replication:             LRS
Access Tier:             Hot
HTTPS Only:              Enabled
TLS:                     1.2
Public Access:           Disabled
Shared Keys:             Enabled
Network Rules:           Allow all
Blob Properties:         Not configured

# Monthly Cost: $0 (if using existing) or ~$2/month (100GB, LRS, Hot)
```

### Production Configuration Summary

```hcl
# Storage Account - Production
Name:                    "st{project}prod001"
Location:                "West Europe"
Account Tier:            Standard (or Premium)
Replication:             GRS or ZRS
Access Tier:             Hot (or Cool for archival)
HTTPS Only:              Enabled
TLS:                     1.2
Public Access:           Disabled
Shared Keys:             Disabled (Managed Identity only)
Network Rules:           Deny (with VNet/IP rules)
Blob Properties:         Versioning, Change Feed, Soft Delete enabled
Identity:                SystemAssigned

# Monthly Cost: $0 (if using existing) or ~$40/month (1TB, GRS, Hot)
```

---

## Cost Breakdown

### PoC Total Cost: $0-2/month

| Component | Cost |
|-----------|------|
| Storage Account (if using existing) | $0/month |
| Storage (100GB, LRS, Hot) | $1.80/month |
| Transactions (minimal) | $0.20/month |
| **Total** | **$0-2/month** |

### Production Total Cost: $40-80/month

| Component | Cost |
|-----------|------|
| Storage Account (if using existing) | $0/month |
| Storage (1TB, GRS, Hot) | $36/month |
| Storage (1TB, Cool, GRS) | $18/month |
| Versioning (1TB) | $18/month |
| Soft Delete (1TB) | $18/month |
| Transactions (higher volume) | $2-5/month |
| **Total** | **$40-80/month** (depending on features) |

---

## Key Differences Summary

| Aspect | PoC | Production | Cost Impact |
|--------|-----|------------|-------------|
| **Replication** | LRS | GRS or ZRS | 2x cost for GRS |
| **Access Tier** | Hot | Hot or Cool | Cool is 50% cheaper storage |
| **Shared Keys** | Enabled | Disabled | None |
| **Network Rules** | Allow all | Deny with rules | None |
| **Versioning** | Disabled | Enabled | +$0.018/GB/month |
| **Soft Delete** | Disabled | Enabled | +$0.018/GB/month |
| **Change Feed** | Disabled | Enabled | Minimal cost |

---

## Quick Reference: Parameter Values

### PoC - All Parameters at a Glance

- **Tier**: `Standard`
- **Replication**: `LRS`
- **Access Tier**: `Hot`
- **HTTPS Only**: `Enabled`
- **TLS**: `1.2`
- **Public Access**: `Disabled`
- **Shared Keys**: `Enabled`
- **Network**: Allow all
- **Cost: $0** (if existing) or **$2/month** (100GB)

### Production - All Parameters at a Glance

- **Tier**: `Standard` or `Premium`
- **Replication**: `GRS` or `ZRS`
- **Access Tier**: `Hot` or `Cool`
- **HTTPS Only**: `Enabled`
- **TLS**: `1.2`
- **Public Access**: `Disabled`
- **Shared Keys**: `Disabled` (Managed Identity)
- **Network**: Deny with VNet/IP rules
- **Versioning**: `Enabled`
- **Soft Delete**: `Enabled`
- **Change Feed**: `Enabled`
- **Cost: $0** (if existing) or **$40-80/month** (1TB with features)

---

## Recommendations

### For PoC:
✅ Use existing Storage Account if available ($0 cost)  
✅ Use Standard tier with LRS  
✅ Use Hot access tier  
✅ Enable HTTPS and TLS 1.2  
✅ Disable public access  
✅ Allow all networks (simplifies connectivity)  

### For Production:
✅ Use existing Storage Account if available ($0 cost)  
✅ Use GRS or ZRS for redundancy  
✅ Use Cool tier for archival data (50% savings)  
✅ Disable shared access keys (use Managed Identity)  
✅ Configure network rules (VNet/IP restrictions)  
✅ Enable versioning and soft delete  
✅ Enable change feed for audit/compliance  

---

## Cost Optimization Tips

1. **Use Existing Storage**: Reference existing storage accounts ($0 additional cost)
2. **Right-size Replication**: Use LRS for non-critical data, GRS for critical
3. **Access Tier Optimization**: Use Cool tier for infrequently accessed data (50% savings)
4. **Lifecycle Management**: Automatically move old data to Cool/Archive tiers
5. **Monitor Usage**: Track storage growth and optimize
6. **Delete Unused Data**: Clean up old blobs and containers
7. **Use Archive Tier**: For long-term archival (cheapest option)

---

## Storage Tiers Comparison

| Tier | Storage Cost | Access Cost | Use Case |
|------|-------------|-------------|----------|
| **Hot** | $0.018/GB/month | $0.0004/10K reads | Frequently accessed data |
| **Cool** | $0.009/GB/month | $0.01/GB reads | Infrequently accessed data (50% storage savings) |
| **Archive** | $0.0018/GB/month | $0.02/GB reads | Long-term archival (90% storage savings) |

---

## Replication Types Comparison

| Type | Copies | Regions | Cost | Use Case |
|------|--------|---------|------|----------|
| **LRS** | 3 | 1 | $0.018/GB/month | PoC, non-critical data |
| **GRS** | 6 | 2 | $0.036/GB/month | Production, disaster recovery |
| **ZRS** | 3 | 3 zones | $0.024/GB/month | High availability, single region |

---

## Next Steps

1. **For PoC**: Use existing storage or create Standard LRS Hot tier
2. **For Production**: Use GRS/ZRS with appropriate access tiers
3. **Enable Features**: Versioning, soft delete, change feed for production
4. **Configure Lifecycle**: Automate tier transitions
5. **Monitor Costs**: Track storage growth and optimize

