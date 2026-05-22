# Group Research: group-000478-9819a0cee40f

## Scope Summary
This group covers Arch packaging artifacts for `nftables`: build metadata (`PKGBUILD`, `.SRCINFO`), updater/compliance metadata (`.nvchecker.toml`, `REUSE.toml`, `LICENSE`), and runtime assets (`nftables.conf`, `nftables.install`, `nftables.service`), plus repository linkage metadata (`.git`).

## Key Observations
- Packaging pins a signed upstream tag and applies two cherry-picked commits in `prepare()`, introducing patch-maintenance risk.
- Python bindings are built and installed separately as a wheel due to a known directory/import issue workaround.
- Runtime integration is intentionally simple: a oneshot systemd unit loads `/etc/nftables.conf` with conservative default drop policies.
- Upgrade behavior changes are communicated through an install-script post-upgrade notice rather than automatic migration actions.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/nftables/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/nftables/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/nftables/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/nftables/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/nftables/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/nftables/REUSE.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/nftables/nftables.conf_research.md`
- `Docs/researches/sources/arch-packaging/packages/nftables/nftables.install_research.md`
- `Docs/researches/sources/arch-packaging/packages/nftables/nftables.service_research.md`
