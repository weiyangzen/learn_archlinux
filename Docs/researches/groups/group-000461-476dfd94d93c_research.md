# Group Research Trace: group-000461-476dfd94d93c

## Scope summary
This group covers Arch packaging metadata and build logic for `sources/arch-packaging/packages/linux-firmware`, including source tracking (`.nvchecker.toml`), VCS linkage (`.git`), generated package metadata (`.SRCINFO`), legal/compliance files (`LICENSE`, `REUSE.toml`), and the full split-package implementation (`PKGBUILD`).

## Cross-file integration highlights
- `PKGBUILD` is authoritative for split package behavior; `.SRCINFO` is its declarative projection for package infrastructure.
- `.nvchecker.toml` drives upstream version discovery that should trigger `PKGBUILD.pkgver` updates.
- `LICENSE` + `REUSE.toml` define packaging-script licensing/compliance, while split package functions ship vendor firmware licenses.
- `.git` confirms this package is managed as a submodule checkout in the larger repo.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/packages/linux-firmware/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/linux-firmware/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/linux-firmware/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/linux-firmware/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/linux-firmware/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/linux-firmware/REUSE.toml_research.md`

## Risks to track
- `.SRCINFO`/`PKGBUILD` drift.
- Firmware split glob fragility under upstream tree churn.
- REUSE glob coverage drift when new packaging files are introduced.
