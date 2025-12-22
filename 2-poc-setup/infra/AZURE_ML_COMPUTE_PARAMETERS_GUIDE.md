# Azure ML Compute Configuration Parameters: PoC vs Production

This document provides a consolidated guide for Azure ML Compute Instance and Compute Cluster parameters for both PoC and Production environments.

## Azure ML Compute Instance Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | `dev-compute` or `compute-instance-${env}` | `prod-compute-${team}` or descriptive name | Clear identification | None |
| **Location** | `West Europe` (same as workspace) | `West Europe` (same as workspace) | Must match workspace region | None |
| **Workspace ID** | Reference to ML workspace | Same | Required association | None |
| **VM Size** | `Standard_DS3_v2` | `Standard_DS4_v2` or `Standard_DS5_v2` | 4 vCPU, 14GB RAM sufficient for PoC<br>Better performance for production | DS3_v2: $0.27/hour<br>DS4_v2: $0.54/hour<br>DS5_v2: $1.09/hour |
| **Identity Type** | `SystemAssigned` | `SystemAssigned` | Required for workspace access | None (free) |
| **SSH Public Access** | `Disabled` | `Disabled` | Security best practice | None |
| **Subnet Resource ID** | Not set | Set to private subnet | VNet integration for production | None |
| **Authorization Type** | `personal` (default) | `personal` or `managed` | Personal instance for PoC<br>Managed for shared access | None |
| **Assign to User** | Not set | Set for managed authorization | Required when using managed type | None |
| **Description** | "Development compute for PoC" | "Production compute for {team}" | Documentation | None |
| **Local Auth Enabled** | `true` (default) | `false` (Azure AD only) | Simplifies PoC access<br>Enhanced security for production | None |
| **Tags** | Environment, Purpose tags | Environment, Team, CostCenter tags | Resource management | None |

### PoC Configuration Summary

```hcl
# Compute Instance - PoC
Name:                "dev-compute"
Location:            "West Europe"
Workspace:           Reference to ML workspace
VM Size:             "Standard_DS3_v2"
Identity:            SystemAssigned
SSH Public Access:   Disabled
Subnet:              Not set (public access)
Authorization:       personal
Local Auth:          Enabled

# Monthly Cost: ~$19 (70 hours) or ~$196 (24/7)
```

### Production Configuration Summary

```hcl
# Compute Instance - Production
Name:                "prod-compute-datascience"
Location:            "West Europe"
Workspace:           Reference to ML workspace
VM Size:             "Standard_DS4_v2" or "Standard_DS5_v2"
Identity:            SystemAssigned
SSH Public Access:   Disabled
Subnet:              Reference to private subnet
Authorization:       personal or managed
Local Auth:          Disabled (Azure AD only)
Auto-shutdown:       Configured (e.g., 7 PM - 7 AM)
Idle Timeout:        30 minutes

# Monthly Cost: ~$98 (with auto-shutdown) or ~$392 (24/7, DS4_v2)
```

---

## Azure ML Compute Cluster Parameters

### Complete Parameter List

| Parameter | PoC Value | Production Value | Why | Cost Impact |
|-----------|-----------|------------------|-----|-------------|
| **Name** | `training-cluster` or `cluster-${env}` | `prod-training-cluster` or descriptive name | Clear identification | None |
| **Location** | `West Europe` (same as workspace) | `West Europe` (same as workspace) | Must match workspace region | None |
| **Workspace ID** | Reference to ML workspace | Same | Required association | None |
| **VM Priority** | `LowPriority` | `Dedicated` (or `LowPriority` for non-critical) | 60-80% cheaper for PoC<br>Guaranteed availability for production | LowPriority: 60-80% discount<br>Dedicated: Full price |
| **VM Size** | `Standard_D4_v3` | `Standard_D8_v3` or `Standard_NC6s_v3` (GPU) | 4 vCPU, 16GB RAM for PoC<br>Better performance, GPU for production | D4_v3: $0.22/hour (LowPriority)<br>D8_v3: $0.44/hour (LowPriority)<br>NC6s_v3: $0.83/hour (GPU, LowPriority) |
| **Min Node Count** | `0` | `1` (or `0` for cost optimization) | Scale to zero when idle<br>Faster startup with min=1 | min=0: No idle costs<br>min=1: ~$350/month always running |
| **Max Node Count** | `2` | `10-50` (based on workload) | Limits maximum cost exposure<br>Higher capacity for production | Linear scaling |
| **Scale Down Delay** | `15 minutes` | `10 minutes` | How quickly to scale down | Faster = better cost optimization |
| **Identity Type** | `SystemAssigned` | `SystemAssigned` | Required for workspace access | None (free) |
| **SSH Public Access** | `Disabled` | `Disabled` | Security best practice | None |
| **Node Public IP** | `Disabled` | `Disabled` | Security, network isolation | None |
| **Subnet Resource ID** | Not set | Set to private subnet | VNet integration for production | None |
| **Description** | "Training cluster for PoC" | "Production training cluster" | Documentation | None |
| **Tags** | Environment, Purpose tags | Environment, Team, CostCenter tags | Resource management | None |

### PoC Configuration Summary

```hcl
# Compute Cluster - PoC
Name:                "training-cluster"
Location:            "West Europe"
Workspace:           Reference to ML workspace
VM Priority:         LowPriority
VM Size:             "Standard_D4_v3"
Min Nodes:           0
Max Nodes:           2
Scale Down Delay:    15 minutes
Identity:            SystemAssigned
SSH Public Access:   Disabled
Node Public IP:      Disabled

# Monthly Cost: ~$24-48 (100-200 node-hours) or ~$350 (2 nodes 24/7)
```

### Production Configuration Summary

```hcl
# Compute Cluster - Production
Name:                "prod-training-cluster"
Location:            "West Europe"
Workspace:           Reference to ML workspace
VM Priority:         Dedicated (or LowPriority for non-critical)
VM Size:             "Standard_D8_v3" or "Standard_NC6s_v3" (GPU)
Min Nodes:           1 (or 0 for cost optimization)
Max Nodes:           10-50 (based on workload)
Scale Down Delay:    10 minutes
Identity:            SystemAssigned
SSH Public Access:   Disabled
Node Public IP:      Disabled
Subnet:              Reference to private subnet

# Monthly Cost: ~$480 (5 nodes avg, 200 hours) or ~$3,520 (10 nodes 24/7, D8_v3)
```

---

## Cost Breakdown

### PoC Total Cost

#### Compute Instance:
| Component | Cost |
|-----------|------|
| Standard_DS3_v2 (70 hours/month) | $19/month |
| Standard_DS3_v2 (24/7) | $196/month |
| **Total** | **$19-196/month** |

#### Compute Cluster:
| Component | Cost |
|-----------|------|
| LowPriority D4_v3 (100-200 node-hours) | $24-48/month |
| LowPriority D4_v3 (2 nodes 24/7) | $350/month |
| **Total** | **$24-350/month** |

**Combined PoC Cost: $43-546/month** (depending on usage)

### Production Total Cost

#### Compute Instance:
| Component | Cost |
|-----------|------|
| Standard_DS4_v2 (with auto-shutdown, 12 hrs/day) | $98/month |
| Standard_DS4_v2 (24/7) | $392/month |
| Standard_DS5_v2 (24/7) | $784/month |
| **Total** | **$98-784/month** |

#### Compute Cluster:
| Component | Cost |
|-----------|------|
| Dedicated D8_v3 (5 nodes avg, 200 hours) | $480/month |
| Dedicated D8_v3 (10 nodes 24/7) | $3,520/month |
| GPU NC6s_v3 (5 nodes avg, 200 hours) | $900/month |
| **Total** | **$480-3,520/month** |

**Combined Production Cost: $578-4,304/month** (depending on usage and VM sizes)

---

## Key Differences Summary

| Aspect | PoC | Production | Cost Impact |
|--------|-----|------------|-------------|
| **VM Priority** | LowPriority | Dedicated | 60-80% cost difference |
| **VM Size** | DS3_v2 / D4_v3 | DS4_v2+ / D8_v3+ | 2x-4x cost for larger VMs |
| **Min Nodes** | 0 | 1 (or 0) | min=1 adds ~$350/month always-on cost |
| **Max Nodes** | 2 | 10-50 | Higher capacity = higher potential costs |
| **Scale Down** | 15 minutes | 10 minutes | Faster scale-down = better optimization |
| **Auto-shutdown** | Not configured | Configured | Saves 50%+ on compute instance |
| **Subnet/VNet** | Not set | Set to private subnet | Network isolation for production |

---

## Quick Reference: Parameter Values

### PoC - Compute Instance
- **VM Size**: `Standard_DS3_v2`
- **SSH**: `Disabled`
- **Local Auth**: `Enabled`
- **Cost: $19/month** (70 hours) or **$196/month** (24/7)

### PoC - Compute Cluster
- **VM Priority**: `LowPriority`
- **VM Size**: `Standard_D4_v3`
- **Min Nodes**: `0`
- **Max Nodes**: `2`
- **Cost: $24-48/month** (100-200 node-hours)

### Production - Compute Instance
- **VM Size**: `Standard_DS4_v2` or `Standard_DS5_v2`
- **SSH**: `Disabled`
- **Local Auth**: `Disabled` (Azure AD only)
- **Auto-shutdown**: Configured
- **Cost: $98/month** (with auto-shutdown)

### Production - Compute Cluster
- **VM Priority**: `Dedicated`
- **VM Size**: `Standard_D8_v3` or `Standard_NC6s_v3` (GPU)
- **Min Nodes**: `1` (or `0`)
- **Max Nodes**: `10-50`
- **Cost: $480-3,520/month** (depending on usage)

---

## Recommendations

### For PoC:
✅ Use LowPriority VMs for clusters (60-80% savings)  
✅ Use smaller VM sizes (DS3_v2, D4_v3)  
✅ Set min nodes = 0 (scale to zero)  
✅ Limit max nodes to 2  
✅ Manual shutdown for compute instances  
✅ Use public access (no VNet)  

### For Production:
✅ Use Dedicated VMs for critical workloads  
✅ Use larger VM sizes for better performance  
✅ Set min nodes = 1 for faster startup (or 0 for cost optimization)  
✅ Configure appropriate max nodes based on workload  
✅ Enable auto-shutdown for compute instances  
✅ Use private subnet/VNet integration  
✅ Consider Reserved Instances for 30-72% savings  

---

## Cost Optimization Tips

1. **Use LowPriority VMs**: 60-80% savings for non-critical workloads
2. **Scale to Zero**: Set min nodes = 0 to eliminate idle costs
3. **Auto-shutdown**: Configure for compute instances (saves 50%+)
4. **Right-size VMs**: Monitor usage and adjust sizes
5. **Reserved Instances**: 30-72% savings with 1-3 year commitments
6. **Spot Instances**: Up to 90% discount (for non-critical workloads)
7. **Faster Scale-down**: Reduce scale-down delay for better optimization

---

## Next Steps

1. **For PoC**: Use LowPriority VMs with min=0, max=2
2. **For Production**: Use Dedicated VMs with appropriate sizing
3. **Monitor Usage**: Track actual usage to right-size resources
4. **Implement Auto-scaling**: Configure appropriate min/max nodes
5. **Consider Reserved Instances**: For predictable workloads

