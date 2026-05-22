# Group Research Trace: group-000444-d02d5898d694 (Worker slot 70)

## Scope Summary
Reviewed 8 files under `sources/arch-packaging/packages/iana-etc`.
The group centers on Arch Linux packaging for `iana-etc`: deterministic source pinning, update detection/fetch tooling, generated `/etc` compatibility data, and layered licensing metadata.

## Key Group Insights
- Packaging is reproducibility-oriented: versioned XML snapshots + fixed SHA-256 checksums.
- `PKGBUILD` contains all transformation logic; `.SRCINFO` mirrors it for tooling.
- Update pipeline splits responsibilities:
  - `.nvchecker.toml` detects new service registry dates.
  - `iana-versioned.sh` snapshots upstream XML into date-versioned mirror files.
- Legal/provenance has two layers: repository contribution license (`LICENSE`, REUSE 0BSD annotations) and upstream data claim (`license-from-upstream`).
- Main technical risk surface is fragile XML-to-text transformation in `gawk` plus asynchronous versioning between service/protocol datasets.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/packages/iana-etc/.SRCINFO_research.md`
- `Docs/researches/sources/arch-packaging/packages/iana-etc/.git_research.md`
- `Docs/researches/sources/arch-packaging/packages/iana-etc/.nvchecker.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/iana-etc/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/packages/iana-etc/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/packages/iana-etc/REUSE.toml_research.md`
- `Docs/researches/sources/arch-packaging/packages/iana-etc/iana-versioned.sh_research.md`
- `Docs/researches/sources/arch-packaging/packages/iana-etc/license-from-upstream_research.md`
