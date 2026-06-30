variable "location" {
  type        = string
  description = "Azure region. Example: usgovvirginia or eastus."
  default     = "usgovvirginia"
}

variable "environment" {
  type        = string
  description = "Environment name."
  default     = "dev"
}

variable "name_prefix" {
  type        = string
  description = "Short unique prefix, for example mcpreg-dev."
  default     = "mcpreg-dev"
}

variable "acr_name" {
  type        = string
  description = "Globally unique ACR name. Lowercase alphanumeric only."
}

variable "image_name" {
  type        = string
  description = "Container image repository name in ACR."
  default     = "mcp-registry"
}

variable "image_tag" {
  type        = string
  description = "Container image tag."
  default     = "latest"
}

variable "vnet_address_space" {
  type    = string
  default = "10.50.0.0/16"
}

variable "acr_pe_subnet_prefix" {
  type    = string
  default = "10.50.1.0/24"
}

variable "container_apps_subnet_prefix" {
  type    = string
  default = "10.50.2.0/23"
}

variable "tags" {
  type = map(string)
  default = {
    managed = "terraform"
  }
}
