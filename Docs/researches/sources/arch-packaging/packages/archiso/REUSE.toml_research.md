# Research: sources/arch-packaging/packages/archiso/REUSE.toml

## Purpose
Repository compliance manifest for REUSE/SPDX attribution across packaging file patterns.

## Important Symbols / Config
- `version = 1`
- One annotation block covering explicit files (`PKGBUILD`, `README.md`, `.SRCINFO`, `.nvchecker.toml`) and glob patterns (`*.install`, `*.service`, etc.)
- Declares:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
Relies on REUSE tooling interpreting TOML annotations and matching listed path globs.

## Integration Role
Ensures consistent license metadata for packaging-side files, supporting automated compliance checks.

## Risks
- Newly added files outside listed paths/patterns may miss SPDX coverage.
- Divergence between actual license headers and annotation claims can cause compliance failures.

## Study Notes
When adding new file types, update this manifest early to avoid REUSE lint drift.
