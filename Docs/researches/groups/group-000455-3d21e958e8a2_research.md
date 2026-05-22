# Group Research: group-000455-3d21e958e8a2

## Scope summary
This group covers Arch packaging metadata and build logic for the `libarchive` package. The files form a complete maintenance set: executable package recipe (`PKGBUILD`), generated metadata (`.SRCINFO`), automated version-check config (`.nvchecker.toml`), licensing artifacts (`LICENSE`, `REUSE.toml`), and git module linkage (`.git`).

## Integration highlights
- `PKGBUILD` is the authoritative build contract and trust policy (signed git tag + maintainer keys).
- `.SRCINFO` externalizes dependency/version/source metadata for repository tooling and must track `PKGBUILD` exactly.
- `.nvchecker.toml` tracks upstream tags with `v` prefix and feeds update workflows.
- `LICENSE` + `REUSE.toml` describe packaging-file licensing (`0BSD`-style / SPDX `0BSD`) distinct from upstream runtime license metadata (`BSD-2-Clause`).
- `.git` ties this directory to superproject module storage, affecting portability and git automation assumptions.

## Main risks across group
- Metadata drift between `PKGBUILD` and `.SRCINFO`.
- Update automation fragility if upstream tagging conventions change.
- License/compliance ambiguity if packaging-file and upstream-code license scopes are conflated.
- Git pointer fragility when directory is moved outside its parent repository layout.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/packages/libarchive/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/libarchive/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/libarchive/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/libarchive/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/libarchive/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/libarchive/REUSE.toml_research.md`
