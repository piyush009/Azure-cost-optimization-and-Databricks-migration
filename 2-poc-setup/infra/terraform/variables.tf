variable "project_name" {
  description = "Name of the project"
  type        = string
  default     = "databricks-migration"
}

variable "environment" {
  description = "Environment name (dev, poc, prod)"
  type        = string
  default     = "poc"
}

variable "location" {
  description = "Azure region (West Europe recommended for EU/GDPR compliance)"
  type        = string
  default     = "West Europe"  # Netherlands - GDPR compliant, EU data residency
}

variable "common_tags" {
  description = "Common tags for all resources"
  type        = map(string)
  default = {
    ManagedBy   = "Terraform"
    CostCenter  = "R&D"
    Project     = "Databricks-Migration"
  }
}

# Azure ML Variables
variable "ml_workspace_name" {
  description = "Name of the Azure ML workspace"
  type        = string
  default     = "aml-ws"
}

variable "ml_compute_instance_size" {
  description = "Size of the ML compute instance"
  type        = string
  default     = "Standard_DS3_v2"
}

variable "ml_compute_cluster_vm_size" {
  description = "VM size for ML compute cluster"
  type        = string
  default     = "Standard_D4_v3"
}

variable "ml_compute_cluster_min_nodes" {
  description = "Minimum nodes in ML compute cluster"
  type        = number
  default     = 0
}

variable "ml_compute_cluster_max_nodes" {
  description = "Maximum nodes in ML compute cluster"
  type        = number
  default     = 2
}

# ADF Variables
variable "adf_name" {
  description = "Name of the Azure Data Factory"
  type        = string
  default     = "adf"
}

variable "adf_ir_node_size" {
  description = "Node size for ADF Integration Runtime"
  type        = string
  default     = "Standard_D2_v3"
}

variable "adf_ir_node_count" {
  description = "Number of nodes for ADF Integration Runtime"
  type        = number
  default     = 1
}

# Event Hubs Variables
variable "event_hubs_namespace_name" {
  description = "Name of the Event Hubs namespace"
  type        = string
  default     = "evhns"
}

variable "event_hubs_sku" {
  description = "SKU for Event Hubs namespace"
  type        = string
  default     = "Standard"
}

variable "event_hubs_capacity" {
  description = "Throughput units for Event Hubs"
  type        = number
  default     = 1
}

# Networking Variables
variable "vnet_address_space" {
  description = "Address space for VNet"
  type        = list(string)
  default     = ["10.0.0.0/16"]
}

variable "enable_private_endpoints" {
  description = "Enable private endpoints for PaaS services"
  type        = bool
  default     = false
}

