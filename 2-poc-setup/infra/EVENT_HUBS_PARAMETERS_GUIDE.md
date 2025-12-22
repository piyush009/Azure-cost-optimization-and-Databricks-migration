# Event Hubs Configuration Parameters: PoC vs Production

This document provides a consolidated guide for all Event Hubs namespace and Event Hub parameters for both PoC and Production environments.

> **📖 Kafka Streaming Guide**: For detailed instructions on how to stream Kafka data through Event Hubs, see [Kafka Event Hubs Guide](KAFKA_EVENT_HUBS_GUIDE.md).

## Event Hubs Namespace Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Namespace Name** | `evhns-poc` or `{project}-poc` | `evhns-prod` or `{project}-prod` | Clear identification | None |
| **Location/Region** | `West Europe` | `West Europe` | GDPR compliance, EU data residency | None |
| **Resource Group** | Reference to resource group | Same | Logical grouping | None |
| **Pricing Tier (SKU)** | `Standard` | `Standard` or `Premium` | Standard includes Kafka, sufficient for most cases | Standard: $30/TU/month<br>Premium: $146/month base |
| **Throughput Units (Capacity)** | `1` | `2-10` (based on throughput) | 1 TU = 1MB/s ingress, 2MB/s egress | $30/month per TU |
| **Enable Auto-Inflate** | `Disabled` (unchecked) | `Enabled` (checked) | Prevents unexpected costs in PoC<br>Auto-scaling for production | None (but enables cost increases) |
| **Maximum Throughput Units** | `0` (if auto-inflate disabled) or `2` | `10-20` | Limits maximum cost exposure | Caps maximum monthly cost |
| **Enable Kafka** | `Enabled` (checked) | `Enabled` (checked) | Required for Kafka protocol | None |
| **Zone Redundancy** | `Disabled` (default) | `Enabled` (if high availability needed) | Not needed for PoC<br>99.95% SLA for production | None (requires Premium SKU) |
| **Minimum TLS Version** | `1.2` (default) | `1.2` (minimum required) | Security compliance | None |
| **Local Authentication** | `Enabled` (default) | `Disabled` (use Azure AD only) | Simplifies PoC access<br>Enhanced security for production | None |
| **Public Network Access** | `Enabled` (Public access) | `Disabled` (Private access with Private Endpoints) | Simplifies connectivity for PoC<br>Network isolation for production | PoC: $0<br>Production: +$7.30/month per endpoint |
| **Network Rules** | `Allow` (default action) | `Deny` (with VNet rules) | Public access for PoC<br>Network isolation for production | None |

### PoC Configuration Summary

```hcl
# Event Hubs Namespace - PoC
Namespace Name:        "evhns-poc" or "{project}-poc"
Region:               "West Europe"
Pricing Tier:         "Standard"
Throughput Units:     1
Auto-Inflate:         Disabled
Maximum TUs:          0 (or 2 if auto-inflate enabled)
Kafka Enabled:        Enabled
Zone Redundancy:       Disabled
Minimum TLS:          1.2
Local Authentication: Enabled
Public Network:       Enabled (Public access)
Network Rules:        Allow (default)

# Monthly Cost: ~$30
```

### Production Configuration Summary

```hcl
# Event Hubs Namespace - Production
Namespace Name:        "evhns-prod" or "{project}-prod"
Region:               "West Europe"
Pricing Tier:         "Standard" or "Premium"
Throughput Units:     5-10 (based on throughput needs)
Auto-Inflate:         Enabled
Maximum TUs:          10-20 (based on peak load)
Kafka Enabled:        Enabled
Zone Redundancy:      Enabled (if high availability required)
Minimum TLS:          1.2
Local Authentication: Disabled (Azure AD only)
Public Network:       Disabled (Private access with Private Endpoints)
Network Rules:        Deny (with VNet and IP rules)

# Monthly Cost: ~$150-200 (Standard) or $200-400 (Premium)
```

---

## Event Hub (Topic) Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Event Hub Name** | `data-ingestion` or descriptive name | `prod-data-ingestion` or descriptive name | Clear identification | None |
| **Namespace Name** | Reference to namespace | Same | Required association | None |
| **Resource Group** | Reference to resource group | Same | Logical grouping | None |
| **Partition Count** | `2` (minimum) | `8-32` (based on throughput) | Minimum sufficient for PoC<br>More partitions = higher throughput | None |
| **Message Retention** | `1` day (minimum) | `7` days (Standard) or `90` days (Premium) | Minimize storage costs for PoC<br>Longer retention for replay/analytics | 1 day: Included<br>7 days: ~$0.077/GB/month additional |
| **Status** | `Active` | `Active` | Controls if hub is active | None |
| **Capture Enabled** | `Disabled` | `Enabled` | Not needed for PoC<br>Enables archival and analytics | Storage costs: ~$0.018/GB/month |
| **Capture Encoding** | N/A | `Avro` | Required when capture enabled | None |
| **Capture Interval** | N/A | `300` seconds (5 minutes) | Archive frequency | None |
| **Capture Size Limit** | N/A | `314572800` bytes (300MB) | Archive size threshold | None |
| **Capture Destination** | N/A | ADLS Gen2 storage account | Archive storage location | Storage account costs |

### PoC Configuration Summary

```hcl
# Event Hub - PoC
Event Hub Name:       "data-ingestion"
Namespace:           Reference to namespace
Partition Count:     2
Message Retention:   1 day
Status:              Active
Capture:             Disabled

# Additional Cost: $0 (retention included in base price)
```

### Production Configuration Summary

```hcl
# Event Hub - Production
Event Hub Name:       "prod-data-ingestion"
Namespace:           Reference to namespace
Partition Count:     8-32 (based on throughput)
Message Retention:   7 days (Standard) or 90 days (Premium)
Status:              Active
Capture:             Enabled
Capture Encoding:    Avro
Capture Interval:    300 seconds (5 minutes)
Capture Size Limit:  314572800 bytes (300MB)
Capture Destination: ADLS Gen2 storage account

# Additional Cost: 
# - Retention (7 days, 100GB): ~$7.70/month
# - Capture Storage: ~$2-5/month
```

---

## Cost Breakdown

### PoC Total Cost: ~$30/month

| Component | Cost |
|-----------|------|
| Namespace (base cost) | $0/month |
| Throughput Units (1 TU × $30) | $30/month |
| Ingress (10GB/month) | $0.10 |
| Egress (20GB/month) | $0.20 |
| Retention (1 day, included) | $0 |
| **Total** | **~$30/month** |

### Production Total Cost: ~$150-200/month (Standard) or $200-400/month (Premium)

#### Standard Tier Production:
| Component | Cost |
|-----------|------|
| Namespace (base cost) | $0/month |
| Throughput Units (5 TUs × $30) | $150/month |
| Retention (7 days, 100GB) | $7.70/month |
| Capture Storage | $2-5/month |
| Data Transfer | $5-10/month |
| Private Endpoints (1-2) | $7.30-14.60/month |
| **Total** | **~$172-188/month** |

#### Premium Tier Production:
| Component | Cost |
|-----------|------|
| Premium Namespace (base cost) | $0/month |
| Capacity Units (2-4) | $0.20/hour × 730 hours = $146-292/month |
| Retention (90 days, 500GB) | $38.50/month |
| Capture Storage | $5-10/month |
| Private Endpoints (1-2) | $7.30-14.60/month |
| **Total** | **~$192-348/month** |

**Note**: Premium tier pricing structure is different - you pay per capacity unit per hour, not a fixed monthly base fee.

---

## Quick Reference: Parameter Values

### PoC - All Parameters at a Glance

**Namespace:**
- SKU: `Standard`
- Throughput Units: `1`
- Auto-Inflate: `Disabled`
- Kafka: `Enabled`
- TLS: `1.2`
- Local Auth: `Enabled`
- Network: `Public access`
- **Cost: $0 (namespace) + $30 (1 TU) = $30/month**

**Event Hub:**
- Partitions: `2`
- Retention: `1 day`
- Capture: `Disabled`
- **Cost: $0 additional**

### Production - All Parameters at a Glance

**Namespace:**
- SKU: `Standard` or `Premium`
- Throughput Units: `5-10`
- Auto-Inflate: `Enabled` (max 10-20 TUs)
- Kafka: `Enabled`
- TLS: `1.2`
- Local Auth: `Disabled` (Azure AD only)
- Network: `Private access` (with Private Endpoints)
- **Cost: $0 (namespace) + $150-300 (5-10 TUs) = $150-300/month (Standard)**
- **Cost: $0 (namespace) + $146-292 (capacity units) = $146-292/month (Premium)**

**Event Hub:**
- Partitions: `8-32`
- Retention: `7 days` (Standard) or `90 days` (Premium)
- Capture: `Enabled` (to ADLS)
- **Cost: $10-50/month additional**

---

## Key Differences Summary

| Aspect | PoC | Production | Cost Impact |
|--------|-----|------------|-------------|
| **Throughput Units** | 1 | 5-10 | 5-10x base cost |
| **Auto-Inflate** | Disabled | Enabled | Enables cost increases |
| **Retention** | 1 day | 7-90 days | +$7.70-38.50/month |
| **Capture** | Disabled | Enabled | +$2-10/month |
| **Network Access** | Public | Private | +$7.30/month per endpoint |
| **Local Auth** | Enabled | Disabled | None |
| **Zone Redundancy** | Disabled | Enabled (optional) | None (requires Premium) |

---

## Recommendations

### For PoC:
✅ Use Standard tier with 1 TU  
✅ Disable Auto-Inflate to prevent cost spikes  
✅ Use 1-day retention (included)  
✅ Disable Capture  
✅ Use Public network access  
✅ Enable Local Authentication for simplicity  

### For Production:
✅ Use Standard tier (or Premium for high throughput)  
✅ Enable Auto-Inflate with appropriate max TUs  
✅ Use 7-day retention (or 90-day for Premium)  
✅ Enable Capture for archival and analytics  
✅ Use Private network access with Private Endpoints  
✅ Disable Local Authentication (use Azure AD only)  
✅ Consider Zone Redundancy for high availability  

---

## Cost Optimization Tips

1. **Start Small**: Begin with 1 TU for PoC, scale up based on actual usage
2. **Monitor Usage**: Track message volume to right-size throughput units
3. **Use Auto-Inflate**: Enable in production to scale automatically
4. **Optimize Retention**: Use minimum retention needed (1 day for PoC, 7 days for production)
5. **Capture Strategically**: Only enable capture for critical data streams
6. **Reserved Capacity**: Consider reserved capacity for predictable workloads (savings available)

---

## Next Steps

1. **For PoC**: Use the PoC configuration values above
2. **For Production**: Use the Production configuration values above
3. **Monitor Costs**: Track actual usage and adjust parameters as needed
4. **Scale Gradually**: Start with lower values and scale up based on metrics

