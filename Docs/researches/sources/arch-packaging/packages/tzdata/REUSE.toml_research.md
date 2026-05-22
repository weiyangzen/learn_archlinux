# Research: `sources/arch-packaging/packages/tzdata/REUSE.toml`

## Purpose
Declares REUSE compliance metadata and SPDX annotations for packaging-related files in this directory.

## Important Symbols/Config
- `version = 1`
- One `[[annotations]]` block with path globs including:
  - `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `README.md`, and common packaging file extensions (`*.service`, `*.hook`, etc.)
- SPDX fields:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- REUSE tooling/parser compatibility with TOML v1 annotation format.
- Consistent file coverage by listed globs; new file types may require manifest updates.

## Integration Role
Provides machine-readable licensing attribution for auditing and CI checks, reducing per-file header requirements across packaging metadata.

## Risks
- Annotation list may miss newly introduced file patterns, causing partial compliance.
- If repository license policy changes, this central annotation can become stale and mislabel files.

## Study Notes
- Configuration is concise and centralized, intended for low-friction license maintenance in packaging repositories.
