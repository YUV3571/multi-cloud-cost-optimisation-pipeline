output "resource_group_name" {
  value = azurerm_resource_group.this.name
}

output "storage_account_name" {
  value = azurerm_storage_account.cost_exports.name
}

output "managed_identity_client_id" {
  value = azurerm_user_assigned_identity.github_actions.client_id
}
