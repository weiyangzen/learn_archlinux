# Group Research Trace: group-000388-7889d10e05eb

## Scope summary
This group covers Arch packaging metadata and compliance files for `sources/arch-packaging/packages/arch-install-scripts`. The set collectively defines package build/install behavior (`PKGBUILD`), exported metadata (`.SRCINFO`), update monitoring (`.nvchecker.toml`), repository linkage (`.git` gitdir pointer), and legal/compliance framing (`LICENSE`, `REUSE.toml`).

## Cross-file integration notes
- `PKGBUILD` is the source of truth; `.SRCINFO` reflects its packaged fields.
- `.nvchecker.toml` version-tracking config aligns with `PKGBUILD` tag scheme (`v` prefix).
- `REUSE.toml` marks packaging/control files as `0BSD`-licensed metadata artifacts, while package manifest license for shipped software remains `GPL-2.0-only`.
- `.git` confirms this package directory is attached through superproject module metadata.

## Risks across the group
- Synchronization drift between `PKGBUILD` and `.SRCINFO`.
- Upstream signing/tag convention or maintainer key changes can break fetch/verify/update pipelines.
- Potential confusion between packaging-file license annotations and packaged upstream software license.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/packages/arch-install-scripts/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/arch-install-scripts/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/arch-install-scripts/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/arch-install-scripts/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/arch-install-scripts/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/arch-install-scripts/REUSE.toml_research.md`
