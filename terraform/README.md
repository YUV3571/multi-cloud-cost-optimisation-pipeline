# Terraform

This layer provisions the Azure primitives needed by the cost optimisation pipeline:

- Resource group
- Storage account for generated reports and exports
- Log Analytics workspace
- User-assigned managed identity for GitHub Actions OIDC federation

Use `terraform init`, `terraform fmt -check`, and `terraform validate` locally before planning against a real subscription.
