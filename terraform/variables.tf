variable "subscription_id" {
  description = "Azure subscription used for cost exports and pipeline resources."
  type        = string
}

variable "location" {
  description = "Primary Azure region."
  type        = string
  default     = "australiaeast"
}

variable "name_prefix" {
  description = "Resource name prefix."
  type        = string
  default     = "finops-platform"
}

variable "github_repository" {
  description = "Repository slug in owner/name form for OIDC federation."
  type        = string
  default     = "YUV3571/multi-cloud-cost-optimisation-pipeline"
}
