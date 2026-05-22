# Research: sources/arch-packaging/packages/kmod/REUSE.toml

## Purpose
REUSE compliance annotations mapping packaging files/patterns to SPDX copyright and license identifiers.

## Important symbols/config
- `version = 1`
- One annotation block covering path globs including:
  - `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `depmod-*`, `*.hook`, `keys/**`, service/timer/socket and other packaging patterns.
- SPDX fields:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
Depends on REUSE tooling expectations and consistency with actual file licensing headers/content.

## Integration role
Standardizes machine-readable license attribution across packaging assets for compliance checks.

## Risks
- Missing or outdated glob coverage can leave files unannotated.
- SPDX declaration mismatch with file reality can trigger compliance issues.

## Study notes
This file governs licensing metadata policy at scale via patterns, reducing per-file license boilerplate.
