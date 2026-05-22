# Group Research: group-000425-cb1d40b269b0 (Worker slot 66)

## Group Summary
This group covers Arch packaging metadata for `dosfstools`. The set includes build recipe logic (`PKGBUILD`), generated package metadata (`.SRCINFO`), update tracking (`.nvchecker.toml`), submodule linkage (`.git`), and licensing/compliance declarations (`LICENSE`, `REUSE.toml`).

Key findings:
- Packaging targets `dosfstools` version `4.2-5` for `x86_64` with runtime dependency on `glibc`.
- Source verification uses both detached signatures and SHA-256 checksums, anchored to one maintainer PGP key.
- Build prep applies an upstream commit patch focused on reproducibility for mkfs behavior.
- Licensing is split by scope: upstream package license in `PKGBUILD` (`GPL-3.0-or-later`) vs packaging-file license in repo metadata (`0BSD`).
- Submodule gitdir indirection confirms this package directory is managed as a git submodule.

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/packages/dosfstools/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/dosfstools/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/dosfstools/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/dosfstools/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/dosfstools/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/dosfstools/REUSE.toml_research.md`
