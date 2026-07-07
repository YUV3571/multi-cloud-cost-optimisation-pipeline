# Multi-Cloud Cost Optimisation Report

- Analysed monthly spend: 623.34 USD
- Rightsizing findings: 2
- Infracost summary: Top monthly cost increase: azurerm_log_analytics_workspace.this (12.00 USD/month).

## Highest Cost Resources

- `/subscriptions/demo/resourceGroups/rg-finops/providers/Microsoft.Compute/virtualMachines/api-prod-01` (Microsoft.Compute/virtualMachines) in `rg-finops`: 312.44 USD/month
- `/subscriptions/demo/resourceGroups/rg-finops/providers/Microsoft.ContainerService/managedClusters/aks-platform` (Microsoft.ContainerService/managedClusters) in `rg-finops`: 184.10 USD/month
- `/subscriptions/demo/resourceGroups/rg-dev/providers/Microsoft.Compute/virtualMachines/batch-dev-01` (Microsoft.Compute/virtualMachines) in `rg-dev`: 126.80 USD/month

## Recommendations

- `/subscriptions/demo/resourceGroups/rg-finops/providers/Microsoft.Compute/virtualMachines/api-prod-01`: Consider rightsizing or moving to a smaller SKU. Estimated savings 109.35 USD/month.
- `/subscriptions/demo/resourceGroups/rg-dev/providers/Microsoft.Compute/virtualMachines/batch-dev-01`: Consider rightsizing or moving to a smaller SKU. Estimated savings 44.38 USD/month.
