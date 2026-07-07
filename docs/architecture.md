# Architecture

```mermaid
flowchart LR
  Dev[Pull Request] --> CI[GitHub Actions]
  CI --> TF[Terraform fmt/validate]
  CI --> Infracost[Infracost JSON]
  CI --> Python[Python cost analysis]
  CI --> Comment[PR cost comment]

  Terraform --> AzureRG[Azure Resource Group]
  Terraform --> SA[Storage Account]
  Terraform --> LAW[Log Analytics]
  Terraform --> OIDC[GitHub OIDC Identity]

  AzureCM[Azure Cost Management API] --> Python
  Util[Azure Monitor / Utilisation Export] --> Python
  Infracost --> Python
  Python --> Report[Markdown report]
```
