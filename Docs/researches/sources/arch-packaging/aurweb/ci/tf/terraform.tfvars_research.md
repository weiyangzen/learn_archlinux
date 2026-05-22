# Research: sources/arch-packaging/aurweb/ci/tf/terraform.tfvars

## Purpose
Provides environment-specific variable values for server sizing/location and DNS target context.

## Important Symbols / Config
- `server_type = "cpx22"`
- `datacenter  = "fsn1-dc14"`
- `dns_server  = "redirect.archlinux.org"`
- `dns_zone    = "sandbox.archlinux.page"`

## Dependencies
- Feeds variable declarations in [variables.tf](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/aurweb/ci/tf/variables.tf).
- Values consumed by resources/provider setup in [main.tf](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/aurweb/ci/tf/main.tf).

## Integration Role
Acts as the concrete deployment profile for this Terraform directory, reducing required CLI `-var` flags for common settings.

## Risks
- Committed tfvars may accidentally encode environment assumptions unsuitable for other contexts.
- DNS endpoint/zone mismatch can cause update failures or wrong-record writes.

## Study Notes
- Sensitive values (`hcloud_token`, TSIG credentials, `name`) are intentionally absent and likely injected via CI secrets or external var files.
