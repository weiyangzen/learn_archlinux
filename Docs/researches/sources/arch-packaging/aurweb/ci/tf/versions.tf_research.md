# Research: sources/arch-packaging/aurweb/ci/tf/versions.tf

## Purpose
Declares required Terraform providers and their registry source addresses for this stack.

## Important Symbols / Config
- `terraform { required_providers { ... } }` block includes:
  - `tls` from `hashicorp/tls`
  - `hcloud` from `hetznercloud/hcloud`
  - `dns` from `hashicorp/dns`
- No explicit provider version constraints are set here.

## Dependencies
- Provider source names align with usage in [main.tf](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/aurweb/ci/tf/main.tf).
- Effective versions/checksums are pinned in [.terraform.lock.hcl](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/aurweb/ci/tf/.terraform.lock.hcl).

## Integration Role
Functions as provider identity metadata so Terraform can resolve plugins consistently across init/apply workflows.

## Risks
- Absence of explicit version constraints shifts control entirely to lockfile state and upgrade workflows.
- Provider source namespace changes would require synchronized updates with lockfile and CI initialization.

## Study Notes
- Minimal, conventional provider declaration file; separation from `main.tf` improves maintainability.
