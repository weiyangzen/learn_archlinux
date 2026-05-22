# Research: sources/arch-packaging/aurweb/ci/tf/main.tf

## Purpose
Defines Terraform infrastructure for provisioning a Hetzner Cloud VM, creating SSH key material, and publishing matching forward/reverse DNS records.

## Important Symbols / Config
- `terraform { backend "http" {} }`: state stored via HTTP backend (endpoint/config expected externally).
- Provider blocks:
  - `hcloud` uses `var.hcloud_token`.
  - `dns` uses dynamic update (`server`, TSIG key/algorithm/secret) from variables.
- `tls_private_key.this` creates an `ED25519` keypair.
- `hcloud_ssh_key.this` uploads generated public key.
- `data "hcloud_image" "this"` selects most recent available image with selector `custom_image=archlinux`.
- `hcloud_server.this` provisions server with configurable `server_type` and `datacenter`, IPv4+IPv6 enabled.
- `hcloud_rdns.this` sets PTR for both IPv4 and IPv6 to `${var.name}.${var.dns_zone}`.
- `dns_a_record_set.this` and `dns_aaaa_record_set.this` publish A/AAAA records with TTL `300`.

## Dependencies
- Variables defined in [variables.tf](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/aurweb/ci/tf/variables.tf) and optionally defaulted in [terraform.tfvars](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/aurweb/ci/tf/terraform.tfvars).
- Provider sources from [versions.tf](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/aurweb/ci/tf/versions.tf).
- Actual provider versions/checksums from [.terraform.lock.hcl](/Users/wangweiyang/GitHub/learn_archlinux/sources/arch-packaging/aurweb/ci/tf/.terraform.lock.hcl).

## Integration Role
Core orchestration file of this CI Terraform module. It ties cloud compute provisioning to DNS publication so the created host is immediately addressable by name.

## Risks
- Private key generation is local Terraform state data; state protection is critical.
- `most_recent = true` for image can introduce non-deterministic server image changes over time.
- TSIG and cloud token secrets must be provided securely; leakage enables DNS/cloud control.
- HTTP backend misconfiguration can break locking/state consistency.

## Study Notes
- The `for_each` map in `hcloud_rdns.this` is a compact dual-stack rDNS pattern.
- No explicit firewall/network resources are declared; this scope focuses on host + DNS only.
