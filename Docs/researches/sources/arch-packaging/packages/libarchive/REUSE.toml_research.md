# Research: sources/arch-packaging/packages/libarchive/REUSE.toml

## Purpose
REUSE compliance mapping for packaging repository files, assigning SPDX copyright and license metadata in bulk.

## Important symbols/config
- `version = 1`
- One `[[annotations]]` block with path globs including `PKGBUILD`, `README.md`, `keys/**`, `.SRCINFO`, `.nvchecker.toml`, and common Arch support files (`*.service`, `*.hook`, etc.).
- SPDX fields:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Consumed by REUSE tooling and license scanners.
- Should remain consistent with `LICENSE` text and file inventory.

## Integration role
Provides machine-readable licensing policy for packaging-side files to reduce per-file license headers and simplify audits.

## Risks
- Glob coverage may miss newly introduced file types if not updated.
- Includes paths not present in this package snapshot (acceptable, but may hide stale assumptions).
- Mismatch with actual file-level licensing would create compliance defects.

## Study notes
- Annotation set is broad and reusable across Arch package directories.
- Complements human-readable `LICENSE` with scanner-friendly SPDX declarations.
