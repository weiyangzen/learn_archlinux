# Group Research: group-000151-be3bcd124ef8

## Group Scope
This group covers Terraform infrastructure definitions for `aurweb` CI under `sources/arch-packaging/aurweb/ci/tf`, including provider locking, provider declarations, variable contracts, local deployment values, and the main provisioning graph.

## Cross-File Summary
- The stack provisions a Hetzner Cloud server using the latest available Arch Linux custom image and enables dual-stack networking.
- DNS integration is end-to-end: dynamic DNS updates (A/AAAA) plus rDNS PTR records for IPv4/IPv6.
- Reproducibility is enforced primarily by `.terraform.lock.hcl`; `versions.tf` declares provider sources but not version constraints.
- Secrets and instance identity are expected from external variable injection (`hcloud_token`, TSIG fields, `name`), while `terraform.tfvars` supplies non-secret deployment defaults.
- Operational sensitivity centers on state backend security, secret handling, and image-selection determinism.

## Per-File Research Docs
- [sources/arch-packaging/aurweb/ci/tf/.terraform.lock.hcl_research.md](/Users/wangweiyang/GitHub/learn_archlinux/Docs/researches/sources/arch-packaging/aurweb/ci/tf/.terraform.lock.hcl_research.md)
- [sources/arch-packaging/aurweb/ci/tf/main.tf_research.md](/Users/wangweiyang/GitHub/learn_archlinux/Docs/researches/sources/arch-packaging/aurweb/ci/tf/main.tf_research.md)
- [sources/arch-packaging/aurweb/ci/tf/terraform.tfvars_research.md](/Users/wangweiyang/GitHub/learn_archlinux/Docs/researches/sources/arch-packaging/aurweb/ci/tf/terraform.tfvars_research.md)
- [sources/arch-packaging/aurweb/ci/tf/variables.tf_research.md](/Users/wangweiyang/GitHub/learn_archlinux/Docs/researches/sources/arch-packaging/aurweb/ci/tf/variables.tf_research.md)
- [sources/arch-packaging/aurweb/ci/tf/versions.tf_research.md](/Users/wangweiyang/GitHub/learn_archlinux/Docs/researches/sources/arch-packaging/aurweb/ci/tf/versions.tf_research.md)
