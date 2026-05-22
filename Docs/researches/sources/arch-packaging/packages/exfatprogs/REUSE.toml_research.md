# Research: sources/arch-packaging/packages/exfatprogs/REUSE.toml

## Purpose
REUSE compliance configuration declaring default copyright and SPDX license metadata for packaging-side files.

## Important Symbols / Config
- Schema marker: `version = 1`
- One `[[annotations]]` block covering a path set including:
  - packaging control files (`PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`)
  - optional package helper files (`*.install`, `*.service`, `*.timer`, etc.)
  - key material/docs globs (`keys/**`, `README.md`)
- Declared metadata:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
Used by REUSE tooling and CI/compliance checks. Depends on path globs matching actual file placement.

## Integration Role
Centralizes licensing attribution for Arch-maintained packaging files and reduces per-file header duplication.

## Risks
- Missing globs for newly added file types can leave compliance gaps.
- Overbroad globs could misclassify files that should carry different licensing metadata.

## Study Notes
- Complements the plain `LICENSE` file and aligns with modern SPDX-first packaging workflows.
- Includes many standard Arch packaging extension patterns even if not currently present.
