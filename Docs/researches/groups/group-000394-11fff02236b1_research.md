# Group Research: group-000394-11fff02236b1

## Scope Summary
This group covers Arch package-maintenance metadata for `archiso`: build recipe (`PKGBUILD`), exported package metadata (`.SRCINFO`), upstream version tracking (`.nvchecker.toml`), repository/license compliance controls (`LICENSE`, `REUSE.toml`), and git submodule plumbing (`.git`).

## Integration Highlights
- `PKGBUILD` is the authoritative packaging logic and dependency graph.
- `.SRCINFO` mirrors package metadata for external parsers and must stay in sync with `PKGBUILD`.
- `.nvchecker.toml` links release discovery to upstream git tags (`v*`).
- `LICENSE` + `REUSE.toml` define packaging-file legal metadata (0BSD scope), distinct from upstream software license declared in `PKGBUILD`.
- `.git` confirms this package directory is managed as a submodule-style nested repository.

## Per-file Research Docs
- `Docs/researches/sources/arch-packaging/packages/archiso/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/archiso/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/archiso/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/archiso/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/archiso/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/archiso/REUSE.toml_research.md`
