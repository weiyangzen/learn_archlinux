# Research: sources/arch-packaging/packages/sudo/REUSE.toml

## Purpose
REUSE compliance metadata assigning SPDX copyright and license annotations to packaging files.

## Important symbols/config
- `version = 1`
- Single `[[annotations]]` block covering patterns: `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `keys/**`, and common packaging extensions (`*.service`, `*.pam`, etc.)
- `SPDX-FileCopyrightText = "Arch Linux contributors"`
- `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Depends on repository use of REUSE tooling and SPDX checks.
- Pattern list depends on file naming conventions.

## Integration role
Automates license attribution across packaging artifacts without per-file headers.

## Risks
- New file types not matching listed globs may miss explicit SPDX attribution.
- Inconsistent capitalization/naming could bypass coverage.

## Study notes
- Coverage intentionally broad for typical Arch auxiliary files, reducing maintenance overhead.
