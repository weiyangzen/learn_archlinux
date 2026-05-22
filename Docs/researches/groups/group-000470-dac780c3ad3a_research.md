# Group Research: group-000470-dac780c3ad3a

## Scope summary
This group covers Arch packaging metadata for `mkinitcpio-archiso`: build recipe, derived package index metadata, release-tracking config, submodule plumbing, and licensing/compliance manifests.

## Cross-file observations
- `PKGBUILD` is the authoritative build/install contract; `.SRCINFO` mirrors it for machine consumption.
- `.nvchecker.toml` supports upstream tag tracking and should stay synchronized with source location/tag conventions.
- `LICENSE` + `REUSE.toml` define packaging-file legal provenance (0BSD-style), while `PKGBUILD` declares packaged software license as `GPL-3.0-or-later`.
- `.git` confirms this package tree is a git submodule in the superproject.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/packages/mkinitcpio-archiso/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/mkinitcpio-archiso/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/mkinitcpio-archiso/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/mkinitcpio-archiso/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/mkinitcpio-archiso/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/mkinitcpio-archiso/REUSE.toml_research.md`
