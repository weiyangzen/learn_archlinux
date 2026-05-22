# Research: sources/arch-packaging/packages/coreutils/REUSE.toml

## Purpose
Declares REUSE compliance annotations for packaging-repo files, mapping common file patterns to SPDX copyright and license metadata.

## Important symbols/config
- `version = 1`
- `[[annotations]]` block applies to paths including:
  - `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `README.md`
  - operational/config patterns (`*.install`, `*.service`, `*.hook`, etc.)
  - directories like `keys/**`
- SPDX fields:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
Consumed by REUSE tooling for license audits; no build/runtime dependency effect.

## Integration role
Provides standardized licensing metadata at scale across packaging files, complementing the local `LICENSE` text and reducing per-file header boilerplate.

## Risks
- Pattern coverage gaps for newly introduced file types could cause compliance drift.
- Case/path mismatches may leave files unannotated if naming conventions change.

## Study notes
The annotation scope intentionally targets packaging infrastructure artifacts, reinforcing that packaging repo code is permissively licensed independent of upstream software licensing.
