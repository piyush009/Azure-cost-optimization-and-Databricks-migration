# Azure Data Factory Configuration Parameters: PoC vs Production

This document provides a consolidated guide for all Azure Data Factory parameters for both PoC and Production environments.

## Azure Data Factory Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | `adf-poc` or `adf-${env}` | `adf-prod` or `adf-${env}` | Clear identification | None |
| **Location** | `West Europe` | `West Europe` | Latency optimization, data residency | None |
| **Resource Group** | Reference to resource group | Same | Logical grouping | None |
| **Public Network Enabled** | `true` | `false` (use Private Endpoints) | Simplifies connectivity<br>Network isolation for production | PoC: $0<br>Production: +$7.30/month per endpoint |
| **Managed Virtual Network** | `Enabled` (required) | `Enabled` (required) | Required for Integration Runtime | None |
| **Identity Type** | `SystemAssigned` | `SystemAssigned` | Required for secure authentication | None (free) |
| **GitHub Configuration** | Not set | Configured (account, branch, repo) | Manual development for PoC<br>Version control for production | None |
| **Azure DevOps Configuration** | Not set | Configured (if using Azure DevOps) | Alternative to GitHub | None |
| **Global Parameters** | Not set | Configured (environment-specific) | Environment configuration | None |
| **Tags** | Environment, Project tags | Environment, Compliance tags | Resource management | None |

### PoC Configuration Summary

```hcl
# Azure Data Factory - PoC
Name:                    "adf-poc"
Location:                "West Europe"
Public Network:          Enabled
Managed VNet:            Enabled
Identity:                SystemAssigned
GitHub Integration:      Not configured
Global Parameters:       Not set

# Monthly Cost: ~$25 (50 IR hours, 10,000 runs)
```

### Production Configuration Summary

```hcl
# Azure Data Factory - Production
Name:                    "adf-prod"
Location:                "West Europe"
Public Network:          Disabled (Private Endpoints)
Managed VNet:            Enabled
Identity:                SystemAssigned
GitHub Integration:      Configured
Global Parameters:       Configured
Private Endpoints:       1-2 endpoints

# Monthly Cost: ~$100 (200 IR hours, 100,000 runs) + $7.30-14.60/month (endpoints)
```

---

## Azure Integration Runtime Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | `adf-ir-poc` | `adf-ir-prod` | Clear identification | None |
| **Data Factory ID** | Reference to ADF | Same | Required association | None |
| **Location** | `West Europe` | `West Europe` | Must match ADF region | None |
| **Time to Live (TTL)** | `30 minutes` | `15 minutes` | Auto-shutdown after inactivity | Faster = better cost optimization |
| **Tags** | Environment tags | Environment, Team tags | Resource management | None |

**Note**: Azure Integration Runtime is serverless and auto-pauses when idle. You only pay for active runtime hours.

### PoC Configuration Summary

```hcl
# Integration Runtime - PoC
Name:            "adf-ir-poc"
Data Factory:    Reference to ADF
Location:        "West Europe"
Time to Live:    30 minutes

# Cost: $0.25/hour when running
# Estimated: ~$12.50/month (50 hours)
```

### Production Configuration Summary

```hcl
# Integration Runtime - Production
Name:            "adf-ir-prod"
Data Factory:    Reference to ADF
Location:        "West Europe"
Time to Live:    15 minutes

# Cost: $0.25/hour when running
# Estimated: ~$50/month (200 hours)
```

---

## Cost Breakdown

### PoC Total Cost: ~$25/month

| Component | Cost |
|-----------|------|
| ADF Runtime (50 hours) | $12.50/month |
| Activity Runs (10,000 runs) | $10.00/month |
| DIU Hours (10 hours) | $2.50/month |
| Pipeline Hours | $0.05/month |
| External Pipeline Hours | $0.01/month |
| **Total** | **~$25/month** |

### Production Total Cost: ~$100-115/month

| Component | Cost |
|-----------|------|
| ADF Runtime (200 hours) | $50.00/month |
| Activity Runs (100,000 runs) | $100.00/month |
| DIU Hours (50 hours) | $12.50/month |
| Private Endpoints (1-2) | $7.30-14.60/month |
| **Total** | **~$100-115/month** (without endpoints)<br>**~$107-130/month** (with endpoints) |

---

## Key Differences Summary

| Aspect | PoC | Production | Cost Impact |
|--------|-----|------------|-------------|
| **Public Network** | Enabled | Disabled (Private Endpoints) | +$7.30/month per endpoint |
| **GitHub Integration** | Not configured | Configured | None |
| **Global Parameters** | Not set | Configured | None |
| **IR Time to Live** | 30 minutes | 15 minutes | Faster scale-down = better optimization |
| **Activity Runs** | 10,000/month | 100,000/month | 10x cost |
| **IR Runtime Hours** | 50 hours/month | 200 hours/month | 4x cost |

---

## Quick Reference: Parameter Values

### PoC - All Parameters at a Glance

**Data Factory:**
- **Public Network**: `Enabled`
- **Managed VNet**: `Enabled`
- **Identity**: `SystemAssigned`
- **GitHub**: Not configured
- **Cost: ~$25/month**

**Integration Runtime:**
- **Time to Live**: `30 minutes`
- **Cost: $0.25/hour** when running

### Production - All Parameters at a Glance

**Data Factory:**
- **Public Network**: `Disabled` (Private Endpoints)
- **Managed VNet**: `Enabled`
- **Identity**: `SystemAssigned`
- **GitHub**: Configured
- **Global Parameters**: Configured
- **Cost: ~$100-115/month** + $7.30-14.60/month (endpoints)

**Integration Runtime:**
- **Time to Live**: `15 minutes`
- **Cost: $0.25/hour** when running

---

## Recommendations

### For PoC:
✅ Enable Public Network Access  
✅ Use default IR settings (30 min TTL)  
✅ Manual pipeline development  
✅ Monitor activity runs to optimize  

### For Production:
✅ Disable Public Network Access (use Private Endpoints)  
✅ Configure GitHub/Azure DevOps integration  
✅ Set up Global Parameters  
✅ Reduce IR TTL to 15 minutes  
✅ Monitor and optimize pipeline execution  
✅ Use managed identity for secure authentication  

---

## Cost Optimization Tips

1. **Minimize IR Runtime**: IR auto-pauses when idle, but monitor actual usage
2. **Optimize Activity Runs**: Reduce unnecessary pipeline executions
3. **Use DIU Efficiently**: Right-size DIU for data movement operations
4. **Pipeline Design**: Minimize activities, use lookups and conditionals
5. **Error Handling**: Implement proper error handling to avoid retry costs
6. **Monitor Costs**: Use Azure Cost Management to track ADF spending

---

## ADF Cost Components Explained

1. **IR Runtime**: $0.25/hour (only when running, auto-pauses when idle)
2. **Activity Runs**: $0.001 per 1,000 runs
3. **DIU Hours**: $0.25 per DIU-hour (Data Integration Units for data movement)
4. **Pipeline Hours**: Minimal cost
5. **Private Endpoints**: $7.30/month per endpoint

---

## Next Steps

1. **For PoC**: Use public network access with default IR settings
2. **For Production**: Configure private endpoints and GitHub integration
3. **Monitor Usage**: Track IR runtime hours and activity runs
4. **Optimize Pipelines**: Reduce unnecessary executions and activities
5. **Set Up Alerts**: Configure cost alerts for ADF spending

