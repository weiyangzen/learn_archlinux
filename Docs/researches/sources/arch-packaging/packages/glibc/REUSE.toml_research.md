# Research: sources/arch-packaging/packages/glibc/REUSE.toml

## Purpose
REUSE compliance mapping that assigns SPDX copyright and license metadata to file globs.

## Important symbols/config
- `version = 1`.
- Annotation groups:
  - General packaging files (`PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, service/hook globs) -> `0BSD`.
  - `locale-gen`, `locale.gen.txt` -> `GPL-2.0-only`.
  - `sdt.h`, `sdt-config.h` -> `CC0-1.0`.
  - `*.patch` -> copyright `GLIBC contributors`, `GPL-2.0-or-later`.

## Dependencies
- REUSE tooling / SPDX-aware scanners.

## Integration role
- Enables automated legal checks in packaging repos and clarifies mixed-license asset boundaries.

## Risks
- Glob over/under-match can mislabel files and create compliance gaps.
- New file types must be added explicitly to remain compliant.

## Study notes
- Mirrors package-specific mixed provenance: Arch-authored scripts, upstream-imported patches, and public-domain probe headers.
