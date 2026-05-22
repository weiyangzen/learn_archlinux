# Research: sources/arch-packaging/packages/dosfstools/REUSE.toml

## Purpose
REUSE compliance configuration mapping packaging files to SPDX copyright and license metadata.

## Important Symbols / Config
- `version = 1` for REUSE spec format.
- Single `[[annotations]]` block targets multiple packaging paths/patterns including:
  - `PKGBUILD`, `README.md`, `.SRCINFO`, `.nvchecker.toml`, `keys/**`
  - common Arch helper file globs (`*.install`, `*.service`, `*.hook`, etc.)
- Declares:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Consumed by REUSE tooling and compliance checks.
- Aligned with local `LICENSE` file text.

## Integration Role
Centralizes license metadata for packaging artifacts so each file does not require a full header.

## Risks
- Pattern-based coverage can miss newly introduced files if they do not match listed paths/globs.
- Ambiguity risk if upstream source files are added here without separate licensing treatment.

## Study Notes
- Scope clearly targets packaging infrastructure files, not upstream project payload.
- Useful anchor for automated license auditing in this repository.
