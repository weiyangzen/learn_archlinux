# Group Research: group-000391-c8fe19c7f1f0

## Scope summary
This group covers Arch packaging metadata and repository-governance files for `sources/arch-packaging/packages/archinstall`. Together they define package build/runtime behavior (`PKGBUILD`/`.SRCINFO`), update tracking (`.nvchecker.toml`), licensing compliance (`LICENSE`/`REUSE.toml`), and git repository wiring (`.git`).

## Cross-file observations
- Package version and dependency declarations are consistent between `PKGBUILD` and `.SRCINFO` (`4.3-1`).
- Signature verification is explicitly pinned via one PGP key and detached `.sig` source.
- Licensing context is split by concern: package metadata declares upstream software license (`GPL-3.0-only`) while repository packaging content is annotated as `0BSD`.
- `.git` confirms this path is backed by parent repository module metadata, relevant for contributor workflow integrity.

## Per-file research docs
- `Docs/researches/sources/arch-packaging/packages/archinstall/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/archinstall/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/archinstall/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/archinstall/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/archinstall/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/archinstall/REUSE.toml_research.md`
