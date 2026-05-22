# Group Research Trace: group-000449-c8ac7f672036

## Scope summary
This group covers Arch Linux packaging assets for `iptables`, including package metadata (`PKGBUILD`, `.SRCINFO`), version/license governance (`.nvchecker.toml`, `REUSE.toml`, `LICENSE`), downstream patching, systemd integration units, flush helpers, and default/example rules templates.

## Cross-file integration highlights
- `PKGBUILD` is the execution center: applies local patch, builds from signed upstream git tag, and installs services/scripts/rules.
- `.SRCINFO` mirrors split-package metadata for tooling consumption; drift against `PKGBUILD` is a key maintenance risk.
- `iptables.service` + `ip6tables.service` consume `/etc/iptables/*rules`; stop paths delegate to `iptables-flush` script installed from nft/legacy variant script.
- Flush scripts dynamically detect active tables and restore per-table `empty-*.rules` templates from `/usr/share/iptables`.
- `REUSE.toml` separates 0BSD Arch packaging artifacts from GPL-2.0-only patch provenance.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/packages/iptables/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/0001-fix-iptables-apply-FS-75401.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/REUSE.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/arptables.service_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/ebtables.service_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/empty-filter.rules_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/empty-mangle.rules_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/empty-nat.rules_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/empty-raw.rules_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/empty-security.rules_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/empty.rules_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/ip6tables.service_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/iptables-legacy-flush_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/iptables-nft-flush_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/iptables.service_research.md`
- `Docs/researches/sources/arch-packaging/packages/iptables/simple_firewall.rules_research.md`
