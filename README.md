# Lightweight MCP Registry for GitHub Copilot

This starter deploys a small read-only MCP registry API for GitHub Copilot organization policy enforcement. It is intended for a controlled allowlist of 2-5 MCP servers.

Included allowlist:

- GitHub MCP Server
- Azure MCP Server
- Microsoft Learn MCP Server

## Important validation note

The `servers.json` file uses the current public server names and package/remote information where available. Before production enforcement, validate the exact metadata shape and identifiers against the GitHub MCP Registry/API your tenant expects.

## Local run

```bash
docker build -t mcp-registry .
docker run -p 8000:8000 mcp-registry
curl http://localhost:8000/healthz
curl http://localhost:8000/v0.1/servers
```

Version endpoint examples:

```bash
curl "http://localhost:8000/v0.1/servers/io.github.github%2Fgithub-mcp-server/versions/latest"
curl "http://localhost:8000/v0.1/servers/com.microsoft%2Fazure/versions/latest"
curl "http://localhost:8000/v0.1/servers/microsoftdocs%2Fmcp/versions/latest"
```

## Configure allowed servers

Edit `app/servers.json`. To disable a server without deleting its audit trail, set:

```json
"enabled": false
```

## Terraform deployment

```bash
cd infra
cp terraform.tfvars.example terraform.tfvars
# edit terraform.tfvars
terraform init
terraform plan -out tfplan
terraform apply tfplan
```

The Terraform output `github_copilot_registry_url` is the value to configure in GitHub Copilot policy. Do not append `/v0.1/servers`.

## GitHub Actions variables/secrets

Repository variables:

- `ACR_NAME`
- `CONTAINER_APP_NAME`
- `RESOURCE_GROUP_NAME`

Repository secrets for OIDC login:

- `AZURE_CLIENT_ID`
- `AZURE_TENANT_ID`
- `AZURE_SUBSCRIPTION_ID`

For commercial Azure, change the `azure/login` environment from `AzureUSGovernment` to `AzureCloud`.

## GitHub Copilot org policy

Configure:

```text
MCP servers in Copilot: Enabled
MCP Registry URL: https://<container-app-fqdn>
Restrict MCP access to registry servers: Registry only
```

## Security posture

- The registry API is read-only.
- ACR is private through Private Link.
- Container App uses a managed identity with `AcrPull`.
- Registry API is public because GitHub Copilot must be able to fetch it.
- Administrative changes are made through pull requests to `servers.json`.

- 
