# Research: sources/arch-packaging/packages/linux-firmware/REUSE.toml

## Purpose
REUSE compliance annotation file mapping packaging-side files to SPDX metadata for automated license scanning.

## Important symbols/config
- `version = 1` REUSE manifest format.
- One `[[annotations]]` block covering multiple path globs (`PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `keys/**`, service/hook/install-style files).
- Declared metadata:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- REUSE/SPDX tooling expecting TOML annotations.
- Consistency with repository `LICENSE` text and actual file set.

## Integration role
Supplies machine-readable licensing metadata for packaging infrastructure and compliance audits, reducing per-file SPDX header overhead.

## Risks
- Coverage gaps if new file types are added but not matched by existing globs.
- Overbroad assumptions if included files contain third-party content requiring distinct SPDX IDs.

## Study notes
- Scope is packaging metadata/scripts; firmware blob licensing is separately handled by upstream license files and split-package `license` arrays.
- This file is concise but high-impact for automated legal checks.
