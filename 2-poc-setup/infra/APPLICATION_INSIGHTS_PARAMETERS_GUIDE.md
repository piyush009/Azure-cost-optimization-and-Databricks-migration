# Application Insights Configuration Parameters: PoC vs Production

This document provides a consolidated guide for all Application Insights parameters for both PoC and Production environments.

## Application Insights Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | `appi-{project}-{env}` | `appi-{project}-{env}` or descriptive | Clear identification | None |
| **Location** | `West Europe` | `West Europe` | Latency optimization | None |
| **Resource Group** | Reference to resource group | Same | Logical grouping | None |
| **Application Type** | `web` (default) | `web` or `other` | Determines default configuration | None |
| **Workspace ID** | Not set (classic mode) | Reference to Log Analytics workspace | Simpler for PoC<br>Better integration, cost optimization | Classic: Standard pricing<br>Workspace: 30-50% savings |
| **Retention** | `90` days (default) | `90` or `730` days | Sufficient for PoC analysis<br>Compliance, long-term analysis | 90 days: Included<br>730 days: +$0.10/GB/month |
| **Daily Data Cap** | `100` GB (default) | Set based on expected volume | Prevents unexpected cost spikes | Caps daily ingestion costs |
| **Daily Cap Notifications** | `Enabled` (false) | `Enabled` (false) | Alerts when approaching daily cap | None |
| **Sampling Percentage** | `100` (no sampling) | `50` or `25` (adaptive) | Complete data for PoC<br>Reduces costs while maintaining quality | 100%: Full cost<br>50%: 50% reduction<br>25%: 75% reduction |
| **Disable IP Masking** | `false` (mask IPs) | `false` (mask IPs) | Privacy compliance | None |
| **Local Authentication** | `Enabled` (false) | `Disabled` (true) | Simplifies PoC access<br>Azure AD only for production | None |
| **Internet Ingestion** | `Enabled` (true) | `Disabled` (false, use Private Endpoints) | Simplifies connectivity<br>Network isolation for production | PoC: $0<br>Production: +$7.30/month per endpoint |
| **Internet Query** | `Enabled` (true) | `Disabled` (false, use Private Endpoints) | Simplifies connectivity<br>Network isolation for production | PoC: $0<br>Production: +$7.30/month per endpoint |
| **Force Customer Storage** | `false` | `false` (unless required) | Use customer storage for profiler | Additional storage costs if enabled |
| **Tags** | Environment, Purpose tags | Environment, Compliance tags | Resource management | None |

### PoC Configuration Summary

```hcl
# Application Insights - PoC
Name:                    "appi-{project}-poc"
Location:                "West Europe"
Application Type:        web
Workspace Mode:          Not set (classic)
Retention:              90 days
Daily Data Cap:          100 GB
Sampling:                100% (no sampling)
IP Masking:              Enabled
Local Auth:              Enabled
Internet Ingestion:      Enabled
Internet Query:          Enabled

# Monthly Cost: $0 (if using existing) or ~$12/month (10GB)
```

### Production Configuration Summary

```hcl
# Application Insights - Production
Name:                    "appi-{project}-prod"
Location:                "West Europe"
Application Type:        web or other
Workspace Mode:          Enabled (Log Analytics workspace)
Retention:               90 or 730 days
Daily Data Cap:          Set based on volume
Sampling:                50% or 25% (adaptive)
IP Masking:              Enabled
Local Auth:              Disabled (Azure AD only)
Internet Ingestion:      Disabled (Private Endpoints)
Internet Query:          Disabled (Private Endpoints)

# Monthly Cost: $0 (if using existing) or ~$50-250/month (depending on volume and sampling)
```

---

## Cost Breakdown

### PoC Total Cost: $0-12/month

| Component | Cost |
|-----------|------|
| Application Insights (if using existing) | $0/month |
| Data Ingestion (10GB/month, no sampling) | $11.50/month |
| **Total** | **$0-12/month** |

### Production Total Cost: $50-250/month

| Component | Cost |
|-----------|------|
| Application Insights (if using existing) | $0/month |
| Data Ingestion (100GB/month, no sampling) | $218.50/month |
| Data Ingestion (100GB/month, 50% sampling) | $109/month |
| Workspace Mode (30-50% savings) | $65-109/month |
| Private Endpoints (1-2) | $7.30-14.60/month |
| Extended Retention (730 days) | +$0.10/GB/month |
| **Total** | **$50-250/month** (depending on volume and sampling) |

---

## Key Differences Summary

| Aspect | PoC | Production | Cost Impact |
|--------|-----|------------|-------------|
| **Workspace Mode** | Disabled (classic) | Enabled | 30-50% cost reduction |
| **Sampling** | 100% (no sampling) | 50% or 25% | 50-75% cost reduction |
| **Retention** | 90 days | 90 or 730 days | Extended retention adds storage costs |
| **Local Auth** | Enabled | Disabled | None |
| **Network Access** | Public | Private Endpoints | +$7.30/month per endpoint |
| **Data Volume** | 10GB/month | 100GB+/month | Linear cost scaling |

---

## Quick Reference: Parameter Values

### PoC - All Parameters at a Glance

- **Application Type**: `web`
- **Workspace Mode**: `Disabled` (classic)
- **Retention**: `90 days`
- **Sampling**: `100%` (no sampling)
- **Local Auth**: `Enabled`
- **Network**: Public access
- **Cost: $0** (if existing) or **$12/month** (10GB)

### Production - All Parameters at a Glance

- **Application Type**: `web` or `other`
- **Workspace Mode**: `Enabled` (Log Analytics)
- **Retention**: `90` or `730 days`
- **Sampling**: `50%` or `25%` (adaptive)
- **Local Auth**: `Disabled` (Azure AD only)
- **Network**: Private Endpoints
- **Cost: $0** (if existing) or **$50-250/month** (depending on volume)

---

## Recommendations

### For PoC:
✅ Use existing Application Insights if available ($0 cost)  
✅ Use classic mode (simpler)  
✅ 100% sampling (complete data)  
✅ 90-day retention (sufficient)  
✅ Enable local authentication  
✅ Use public network access  

### For Production:
✅ Use existing Application Insights if available ($0 cost)  
✅ Enable workspace mode (30-50% savings)  
✅ Use 50% or 25% sampling (cost optimization)  
✅ Use 730-day retention if compliance required  
✅ Disable local authentication (Azure AD only)  
✅ Use private endpoints  
✅ Configure daily data caps  
✅ Enable diagnostic logging  

---

## Cost Optimization Tips

1. **Use Workspace Mode**: 30-50% cost reduction vs classic mode
2. **Enable Sampling**: 50% sampling = 50% cost reduction
3. **Set Daily Caps**: Prevent unexpected cost spikes
4. **Monitor Data Volume**: Track ingestion to optimize
5. **Use Appropriate Retention**: 90 days sufficient for most cases
6. **Filter Unnecessary Data**: Reduce telemetry volume
7. **Use Custom Metrics Sparingly**: Custom metrics cost more

---

## Sampling Strategies

| Sampling % | Cost Reduction | Data Quality | Use Case |
|------------|----------------|--------------|----------|
| **100%** | 0% | Complete | PoC, debugging |
| **50%** | 50% | High | Production (recommended) |
| **25%** | 75% | Good | High-volume production |
| **Adaptive** | Variable | Maintains quality | Automatic optimization |

---

## Workspace Mode Benefits

- **Cost Savings**: 30-50% reduction vs classic mode
- **Better Integration**: Unified logging with Log Analytics
- **Advanced Queries**: KQL queries across all data
- **Better Retention**: More flexible retention options
- **Cost Allocation**: Better cost tracking and allocation

---

## Next Steps

1. **For PoC**: Use classic mode with 100% sampling
2. **For Production**: Enable workspace mode with 50% sampling
3. **Monitor Costs**: Track data ingestion volume
4. **Set Daily Caps**: Prevent unexpected costs
5. **Optimize Sampling**: Adjust based on actual needs

