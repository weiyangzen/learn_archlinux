# Group Research Trace: group-000466-e9ef4b6f2b7a

## Scope Summary
Reviewed Arch packaging metadata for `sources/arch-packaging/packages/lvm2`, including package manifest serialization, version-check automation, git submodule linkage, downstream patching, licensing text, and REUSE compliance mapping.

## Group-Level Findings
- Packaging is split cleanly between `lvm2` utilities and `device-mapper` library/tool components.
- Build/install flow depends on a local patch adding `install_lvm2` target in upstream makefiles.
- Systemd integration is intentionally curated by removing default `[Install]` sections and creating explicit wanted symlinks in package functions.
- Supply-chain controls include signed upstream tag sourcing, fixed checksums, and explicit maintainer PGP keys.
- License provenance is separated between Arch packaging artifacts (`0BSD`) and upstream-derived patch (`LGPL-2.1-only`).

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/packages/lvm2/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/lvm2/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/lvm2/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/lvm2/0001-libdm-Makefile-add-an-empty-target-install_lvm2.patch_research.md`
- `Docs/researches/sources/arch-packaging/packages/lvm2/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/lvm2/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/lvm2/REUSE.toml_research.md`
