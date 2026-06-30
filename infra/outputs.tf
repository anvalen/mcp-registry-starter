output "acr_login_server" {
  value = azurerm_container_registry.main.login_server
}

output "container_app_url" {
  value = "https://${azurerm_container_app.registry.latest_revision_fqdn}"
}

output "github_copilot_registry_url" {
  value       = "https://${azurerm_container_app.registry.latest_revision_fqdn}"
  description = "Use this base URL in GitHub Copilot MCP Registry URL. Do not append /v0.1/servers."
}
