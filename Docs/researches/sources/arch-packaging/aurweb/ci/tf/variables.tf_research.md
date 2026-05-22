# Research: sources/arch-packaging/aurweb/ci/tf/variables.tf

## Purpose
Defines the module input contract for credentials, DNS settings, and machine identity/placement.

## Important Symbols / Config
- Sensitive credential variable:
  - `hcloud_token` (`string`, `sensitive = true`)
- DNS config variables:
  - `dns_server`, `dns_tsig_key`, `dns_tsig_algorithm`, `dns_tsig_secret`, `dns_zone`
- Host config variables:
  - `name`, `server_type`, `datacenter`

## Dependencies
- Inputs are consumed by provider/resource blocks in [main.tf](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/aurweb/ci/tf/main.tf).
- Some non-secret defaults are supplied via [terraform.tfvars](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/aurweb/ci/tf/terraform.tfvars).

## Integration Role
Serves as the parameter boundary for this Terraform stack, enabling CI or operators to inject environment credentials and per-instance naming.

## Risks
- Type-only declarations (no validation blocks) allow malformed but type-correct values through until provider/runtime errors.
- `sensitive = true` reduces output exposure but does not eliminate secret presence in state/backend.

## Study Notes
- No default values are set, encouraging explicit configuration at runtime.
- Variable set cleanly maps to cloud provider auth, DNS auth, and resource identity dimensions.
