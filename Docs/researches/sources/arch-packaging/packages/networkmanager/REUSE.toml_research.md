# Research: sources/arch-packaging/packages/networkmanager/REUSE.toml

## Purpose
REUSE compliance mapping file that assigns SPDX copyright/license metadata to packaging-related files.

## Important symbols/config
- `version = 1` REUSE config schema.
- One `[[annotations]]` block applies to patterns including `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, service/unit/install templates, and `keys/**`.
- Declares:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Depends on REUSE tooling and SPDX conventions.
- Logically coupled with local `LICENSE` file content and package-maintainer file additions.

## Integration role
Centralizes legal tagging for non-upstream packaging assets so automated compliance checks can run without per-file header duplication.

## Risks
- Pattern omissions can leave new files unannotated, causing compliance drift.
- Broad patterns may accidentally annotate files that need different licensing/provenance.

## Study notes
- Update annotation patterns whenever new packaging artifact types are introduced.
- Periodic REUSE linting should be part of packaging CI/release hygiene.
