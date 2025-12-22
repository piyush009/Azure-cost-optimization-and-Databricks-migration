# Networking Configuration Parameters: PoC vs Production

This document provides a consolidated guide for all Azure Networking parameters for both PoC and Production environments.

## Virtual Network Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | `vnet-{project}-{env}` | `vnet-{project}-{env}` or descriptive | Clear identification | None |
| **Location** | `West Europe` | `West Europe` | Must be in same region as resources | None |
| **Resource Group** | Reference to resource group | Same | Logical grouping | None |
| **Address Space** | `["10.0.0.0/16"]` | `["10.0.0.0/16"]` or larger | 65,536 IP addresses sufficient | None (VNet is free) |
| **DNS Servers** | Not set (Azure default) | Custom DNS if required | Default sufficient<br>Custom for on-premises integration | None |
| **DDoS Protection** | Not set (or Basic) | Standard (if required) | Basic is free<br>Standard for DDoS protection | Basic: Free<br>Standard: $2,944/month |
| **BGP Community** | Not set | Set if using BGP routing | BGP community tags | None |
| **Edge Zone** | Not set | Set if using edge zones | Edge computing scenarios | None |
| **Flow Timeout** | `4` minutes (default) | `4` minutes (default) | Controls flow timeout | None |
| **Tags** | Environment tags | Environment, Network tags | Resource management | None |

### PoC Configuration Summary

```hcl
# Virtual Network - PoC
Name:            "vnet-{project}-poc"
Location:        "West Europe"
Address Space:   ["10.0.0.0/16"]
DNS Servers:     Azure default
DDoS Protection: Not set (or Basic)
Flow Timeout:    4 minutes

# Monthly Cost: $0 (VNet is free)
```

### Production Configuration Summary

```hcl
# Virtual Network - Production
Name:            "vnet-{project}-prod"
Location:        "West Europe"
Address Space:   ["10.0.0.0/16"] or larger
DNS Servers:     Custom if required
DDoS Protection: Standard (if required)
Flow Timeout:    4 minutes

# Monthly Cost: $0 (VNet is free) or $2,944/month (if DDoS Standard enabled)
```

---

## Subnet Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | `snet-private-endpoints` or descriptive | Descriptive names (web, app, data, private-endpoints) | Clear identification | None |
| **VNet Name** | Reference to VNet | Same | Required association | None |
| **Resource Group** | Reference to resource group | Same | Logical grouping | None |
| **Address Prefixes** | `["10.0.1.0/24"]` | Multiple subnets with proper sizing | Network segmentation | None (subnets are free) |
| **Private Endpoint Policies** | `Enabled` (if using private endpoints) | `Enabled` | Required for private endpoints | None |
| **Service Endpoints** | Not set | Configured for PaaS services | Service endpoint integration | None |
| **Delegation** | Not set | Configured for specific services | Service delegation | None |
| **Tags** | Environment tags | Environment, Purpose tags | Resource management | None |

### PoC Configuration Summary

```hcl
# Subnet - PoC
Name:                        "snet-private-endpoints"
VNet:                        Reference to VNet
Address Prefixes:            ["10.0.1.0/24"]
Private Endpoint Policies:   Enabled (if needed)
Service Endpoints:           Not set

# Monthly Cost: $0 (subnets are free)
```

### Production Configuration Summary

```hcl
# Subnet - Production
Name:                        "snet-web", "snet-app", "snet-data", "snet-private-endpoints"
VNet:                        Reference to VNet
Address Prefixes:            ["10.0.1.0/24"], ["10.0.2.0/24"], etc.
Private Endpoint Policies:   Enabled
Service Endpoints:           Configured for Storage, Key Vault, etc.
Delegation:                  Configured if needed

# Monthly Cost: $0 (subnets are free)
```

---

## Network Security Group Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | `nsg-{project}-{env}` | `nsg-{project}-{env}` or descriptive | Clear identification | None |
| **Location** | `West Europe` (same as VNet) | `West Europe` (same as VNet) | Must match VNet region | None |
| **Resource Group** | Reference to resource group | Same | Logical grouping | None |
| **Security Rules** | Minimal (allow HTTP/HTTPS, deny all else) | Comprehensive (least privilege, specific IPs) | Simplifies PoC<br>Security best practice for production | First 25 rules: Free<br>Additional: $0.01/rule/month |
| **Tags** | Environment tags | Environment, Security tags | Resource management | None |

### PoC Configuration Summary

```hcl
# Network Security Group - PoC
Name:            "nsg-{project}-poc"
Location:        "West Europe"
Security Rules:  Minimal
  - Allow HTTP/HTTPS (ports 80, 443)
  - Deny all other inbound

# Monthly Cost: $0 (first 25 rules are free)
```

### Production Configuration Summary

```hcl
# Network Security Group - Production
Name:            "nsg-{project}-prod"
Location:        "West Europe"
Security Rules:  Comprehensive
  - Allow HTTPS from VNet (port 443)
  - Allow SSH from Bastion subnet (port 22)
  - Allow specific IP ranges
  - Deny all other inbound
  - Flow logs enabled

# Monthly Cost: $0-20/month (depending on number of rules and flow logs)
```

---

## Private Endpoint Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | Not used (private endpoints disabled) | `pe-{service}-{env}` | Clear identification | None |
| **Location** | N/A | `West Europe` (same as resource) | Must match resource region | None |
| **Resource Group** | N/A | Reference to resource group | Logical grouping | None |
| **Subnet ID** | N/A | Reference to private endpoint subnet | Required for network placement | None |
| **Private Service Connection** | N/A | Configured (resource ID, subresource) | Defines connection to Azure service | None |
| **Private DNS Zone Group** | N/A | Configured (DNS zone IDs) | Automatic DNS resolution | DNS queries: $0.175/million (negligible) |
| **Tags** | N/A | Environment, Service tags | Resource management | None |

### PoC Configuration Summary

```hcl
# Private Endpoint - PoC
Status:          Not configured (public access used)

# Monthly Cost: $0
```

### Production Configuration Summary

```hcl
# Private Endpoint - Production
Name:                    "pe-storage-prod", "pe-keyvault-prod", etc.
Location:                "West Europe"
Subnet:                  Reference to private endpoint subnet
Service Connection:      Configured for each PaaS service
DNS Zone Group:          Configured for automatic DNS resolution

# Monthly Cost: $7.30/month per endpoint
# Typical Setup: 5-10 endpoints = $36.50-73/month
```

---

## Cost Breakdown

### PoC Total Cost: $0/month

| Component | Cost |
|-----------|------|
| Virtual Network | $0 (free) |
| Subnets | $0 (free) |
| Network Security Group | $0 (first 25 rules free) |
| Private Endpoints | $0 (not used) |
| **Total** | **$0/month** |

### Production Total Cost: $36.50-73/month (or $2,980/month with DDoS Standard)

| Component | Cost |
|-----------|------|
| Virtual Network | $0 (free) |
| Subnets | $0 (free) |
| Network Security Group | $0-20/month (rules and flow logs) |
| Private Endpoints (5-10) | $36.50-73/month |
| DDoS Protection Standard | $2,944/month (if enabled) |
| **Total** | **$36.50-73/month** (without DDoS)<br>**$2,980-3,017/month** (with DDoS Standard) |

---

## Key Differences Summary

| Aspect | PoC | Production | Cost Impact |
|--------|-----|------------|-------------|
| **DDoS Protection** | Not set (or Basic) | Standard (if required) | +$2,944/month |
| **Subnets** | 1-2 subnets | Multiple subnets (segmentation) | None (subnets are free) |
| **NSG Rules** | Minimal (2-3 rules) | Comprehensive (10-25+ rules) | First 25 free, then $0.01/rule/month |
| **Private Endpoints** | Not used | 5-10 endpoints | +$7.30/month per endpoint |
| **Flow Logs** | Not configured | Enabled | +$0.018/GB/month storage |
| **Service Endpoints** | Not set | Configured | None |

---

## Quick Reference: Parameter Values

### PoC - All Parameters at a Glance

**Virtual Network:**
- **Address Space**: `10.0.0.0/16`
- **DDoS Protection**: Not set (or Basic)
- **Cost: $0**

**Subnets:**
- **Count**: 1-2 subnets
- **Cost: $0**

**Network Security Group:**
- **Rules**: Minimal (2-3 rules)
- **Cost: $0**

**Private Endpoints:**
- **Status**: Not used
- **Cost: $0**

### Production - All Parameters at a Glance

**Virtual Network:**
- **Address Space**: `10.0.0.0/16` or larger
- **DDoS Protection**: Standard (if required)
- **Cost: $0** (or $2,944/month with DDoS Standard)

**Subnets:**
- **Count**: Multiple (web, app, data, private-endpoints)
- **Cost: $0**

**Network Security Group:**
- **Rules**: Comprehensive (10-25+ rules)
- **Flow Logs**: Enabled
- **Cost: $0-20/month**

**Private Endpoints:**
- **Count**: 5-10 endpoints
- **Cost: $36.50-73/month**

---

## Recommendations

### For PoC:
✅ Use basic VNet with minimal subnets  
✅ Use minimal NSG rules (allow HTTP/HTTPS)  
✅ Do not use private endpoints (use public access)  
✅ Do not enable DDoS Protection Standard  
✅ Do not configure flow logs  

### For Production:
✅ Use multiple subnets for network segmentation  
✅ Use comprehensive NSG rules (least privilege)  
✅ Use private endpoints for all PaaS services  
✅ Consider DDoS Protection Standard if required  
✅ Enable flow logs for network monitoring  
✅ Configure service endpoints for PaaS integration  

---

## Cost Optimization Tips

1. **Avoid DDoS Standard**: Only enable if required ($2,944/month)
2. **Minimize NSG Rules**: First 25 rules are free
3. **Optimize Private Endpoints**: Only create for required services
4. **Use Service Endpoints**: Free alternative to private endpoints for some scenarios
5. **Monitor Flow Logs**: Control storage costs for flow logs

---

## Private Endpoint vs Service Endpoint

| Feature | Service Endpoint | Private Endpoint |
|---------|-----------------|------------------|
| **Cost** | Free | $7.30/month per endpoint |
| **Network Isolation** | Partial | Complete |
| **DNS Integration** | Not automatic | Automatic |
| **Use Case** | Cost optimization | Security and compliance |

---

## Next Steps

1. **For PoC**: Use basic VNet with public access
2. **For Production**: Configure private endpoints and comprehensive NSG rules
3. **Plan Subnets**: Design subnet structure for network segmentation
4. **Configure NSG Rules**: Implement least privilege access
5. **Monitor Costs**: Track private endpoint and flow log costs

