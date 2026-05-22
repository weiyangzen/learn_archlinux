# Research: sources/arch-packaging/packages/openssh/REUSE.toml

## Purpose
REUSE compliance mapping for packaging files, establishing uniform copyright/license metadata.

## Important symbols/config
- `version = 1`.
- Annotation path globs cover `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, and typical packaging extensions (`*.service`, `*.socket`, `*.pam`, `*.hook`, `*.conf`, etc.).
- Declares `SPDX-FileCopyrightText = "Arch Linux contributors"`.
- Declares `SPDX-License-Identifier = "0BSD"` for covered files.

## Dependencies
Used by REUSE/SPDX tooling during compliance checks.

## Integration role
Central compliance policy for local packaging-side files and templates.

## Risks
- Files outside listed globs can become non-compliant if not separately annotated.
- Needs updates when new file types are added.

## Study notes
Complements `LICENSE` and package license installation strategy.
