# Azure Networking Provisioning Guide

## Resource Configuration for PoC

### 1. Virtual Network
```hcl
resource "azurerm_virtual_network" "vnet" {
  name                = "vnet-poc-${var.environment}"
  address_space       = ["10.0.0.0/16"]
  location            = var.location
  resource_group_name = azurerm_resource_group.rg.name
  
  # Basic DDoS protection (Free tier)
  ddos_protection_plan {
    id     = azurerm_network_ddos_protection_plan.ddos.id
    enable = true
  }
  
  tags = {
    Environment = "PoC"
    CostCenter  = "R&D"
  }
}

# Free DDoS protection plan
resource "azurerm_network_ddos_protection_plan" "ddos" {
  name                = "ddos-protection"
  location            = var.location
  resource_group_name = azurerm_resource_group.rg.name
}
```

### 2. Subnets
```hcl
# Subnet for private endpoints
resource "azurerm_subnet" "private_endpoints" {
  name                 = "snet-private-endpoints"
  resource_group_name  = azurerm_resource_group.rg.name
  virtual_network_name = azurerm_virtual_network.vnet.name
  address_prefixes     = ["10.0.1.0/24"]
  
  # Required for private endpoints
  private_endpoint_network_policies_enabled = true
}

# Subnet for Azure Bastion (if needed)
resource "azurerm_subnet" "bastion" {
  name                 = "AzureBastionSubnet"
  resource_group_name  = azurerm_resource_group.rg.name
  virtual_network_name = azurerm_virtual_network.vnet.name
  address_prefixes     = ["10.0.2.0/26"]
}
```

### 3. Network Security Groups (NSG)
```hcl
resource "azurerm_network_security_group" "default" {
  name                = "nsg-default"
  location            = var.location
  resource_group_name = azurerm_resource_group.rg.name
  
  # Allow RDP from specific IP (temporary for PoC)
  security_rule {
    name                       = "AllowRDP"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "3389"
    source_address_prefix      = "<YOUR_IP>"  # Replace with your IP
    destination_address_prefix = "*"
  }
  
  # Allow HTTP/HTTPS (for web apps)
  security_rule {
    name                       = "AllowWeb"
    priority                   = 110
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_ranges    = ["80", "443"]
    source_address_prefix      = "*"
    destination_address_prefix = "*"
  }
  
  # Deny all other inbound traffic
  security_rule {
    name                       = "DenyAllInbound"
    priority                   = 4096
    direction                  = "Inbound"
    access                     = "Deny"
    protocol                   = "*"
    source_port_range          = "*"
    destination_port_range     = "*"
    source_address_prefix      = "*"
    destination_address_prefix = "*"
  }
}
```

### 4. Private DNS Zones (for Private Endpoints)
```hcl
# Azure Storage Private DNS Zone
resource "azurerm_private_dns_zone" "blob" {
  name                = "privatelink.blob.core.windows.net"
  resource_group_name = azurerm_resource_group.rg.name
}

# Link DNS Zone to VNet
resource "azurerm_private_dns_zone_virtual_network_link" "blob" {
  name                  = "blob-dns-link"
  resource_group_name   = azurerm_resource_group.rg.name
  private_dns_zone_name = azurerm_private_dns_zone.blob.name
  virtual_network_id    = azurerm_virtual_network.vnet.id
}
```

## Cost Optimization Details

### 1. Networking Components
- **Virtual Network**: Free
- **Subnets**: Free
- **NSGs**: Free
- **Private Endpoints**: $0.01/hour per endpoint (~$7.30/month)
- **Private DNS Zones**: $0.175/million queries (negligible for PoC)

### 2. Data Transfer Costs
- **Inbound Data**: Free
- **Outbound Data**: $0.087/GB (first 5GB free)
- **Cross-region**: $0.087-$0.19/GB

### 3. VPN Gateway (if needed)
- **Basic**: $27.50/month
- **VpnGw1**: $157.50/month
- **VpnGw2**: $315/month (not needed for PoC)

## Estimated Monthly Cost (PoC)

| Component | Configuration | Estimated Cost |
|-----------|---------------|----------------|
| Virtual Network | Basic | $0 |
| NSG | Default rules | $0 |
| Private Endpoints | 5 endpoints | $36.50 |
| Private DNS Zones | 5 zones | $0.50 |
| **Total** | | **~$37** |

## Security Considerations

1. **For Production**:
   - Use Network Security Groups (NSGs)
   - Implement Azure Firewall or Network Virtual Appliance (NVA)
   - Enable DDoS Protection Standard if needed
   - Use private endpoints for all PaaS services

2. **For PoC**:
   - Use NSGs with minimal rules
   - Consider using Service Endpoints instead of Private Endpoints
   - Disable public access where possible

## Cleanup

1. Delete unused private endpoints
2. Remove unnecessary NSG rules
3. Clean up unused subnets and VNets

## Next Steps
1. Set up monitoring and logging
2. Implement Azure Firewall if needed
3. Configure ExpressRoute or VPN for hybrid connectivity
