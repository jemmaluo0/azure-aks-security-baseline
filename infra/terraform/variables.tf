variable "location" {
  description = "Azure region"
  type        = string
  default     = "eastus"
}

variable "environment" {
  description = "Environment name"
  type        = string
  default     = "dev"
}

variable "prefix" {
  description = "Prefix for resource names"
  type        = string
  default     = "akssec"
}

variable "node_count" {
  description = "Initial AKS node count"
  type        = number
  default     = 1
}

variable "vm_size" {
  description = "Node VM size"
  type        = string
  default     = "Standard_B2s"
}
