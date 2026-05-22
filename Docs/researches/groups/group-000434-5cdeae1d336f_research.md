# Group Research: group-000434-5cdeae1d336f

## Scope Summary
This group covers six Arch packaging metadata/build/compliance files for `sources/arch-packaging/packages/exfatprogs`. Together they describe package build logic (`PKGBUILD`), exported metadata (`.SRCINFO`), update tracking (`.nvchecker.toml`), submodule git linkage (`.git`), and licensing/compliance policy (`LICENSE`, `REUSE.toml`).

## Integration Highlights
- Package release is pinned to upstream `exfatprogs` `1.3.2` tarball with BLAKE2 checksum.
- Compatibility transition from `exfat-utils` is encoded in both PKGBUILD and SRCINFO (`provides/conflicts`).
- Packaging files are licensed as `0BSD` under REUSE annotations, while packaged upstream software metadata reports `GPL-2.0-or-later`.
- Directory is managed as a git submodule via `.git` pointer file.

## Per-file Research Docs
- `Docs/researches/sources/arch-packaging/packages/exfatprogs/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/exfatprogs/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/exfatprogs/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/exfatprogs/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/exfatprogs/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/exfatprogs/REUSE.toml_research.md`
