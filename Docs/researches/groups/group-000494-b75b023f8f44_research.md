# Group Research Trace: group-000494-b75b023f8f44

## Scope Summary
Reviewed 6 manifest-listed files under `sources/arch-packaging/packages/procps-ng`.
The set describes Arch package maintenance for `procps-ng`: build recipe (`PKGBUILD`), generated metadata (`.SRCINFO`), update watcher config (`.nvchecker.toml`), licensing/compliance controls (`LICENSE`, `REUSE.toml`), and git module pointer metadata (`.git`).

## Cross-File Observations
- `PKGBUILD` is the source of truth for package semantics; `.SRCINFO` is consistent with it.
- Provenance chain is explicit: upstream git tag, PGP key fingerprint, and dual checksums.
- Compliance chain is explicit: `LICENSE` text aligns with `REUSE.toml` SPDX annotations for packaging files.
- Repository topology includes submodule/worktree-style gitdir indirection in `.git`.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/packages/procps-ng/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/procps-ng/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/procps-ng/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/procps-ng/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/procps-ng/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/procps-ng/REUSE.toml_research.md`
