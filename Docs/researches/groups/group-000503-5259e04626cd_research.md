# Group Research: `group-000503-5259e04626cd`

## Scope Summary
This group covers the Arch `tzdata` packaging metadata and build recipe surface: package manifest (`.SRCINFO`), Git linkage (`.git`), update tracking (`.nvchecker.toml`), legal/compliance artifacts (`LICENSE`, `REUSE.toml`), and the executable build logic (`PKGBUILD`).

## Cross-File Integration Notes
- `PKGBUILD` is the source of truth for build/install behavior and package metadata.
- `.SRCINFO` mirrors resolved metadata from `PKGBUILD` for external package tooling.
- `.nvchecker.toml` drives version discovery from upstream `eggert/tz`, feeding future `PKGBUILD` bumps.
- `LICENSE` plus `REUSE.toml` define licensing posture for Arch packaging files.
- `.git` indicates submodule/worktree binding and repository provenance context.

## Primary Risks Across Group
- Version/update drift between upstream detection (`.nvchecker.toml`), build recipe (`PKGBUILD`), and generated metadata (`.SRCINFO`).
- Compliance drift if `REUSE.toml` glob coverage diverges from real file inventory.
- Build fragility from upstream changes (Makefile path assumptions, deprecated timezone tables).

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/tzdata/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/tzdata/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/tzdata/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/tzdata/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/tzdata/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/tzdata/REUSE.toml_research.md`
