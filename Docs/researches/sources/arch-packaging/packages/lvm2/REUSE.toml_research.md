# Research: sources/arch-packaging/packages/lvm2/REUSE.toml

## Purpose
REUSE compliance metadata mapping file globs to SPDX copyright/license annotations.

## Important Symbols / Config
- `version = 1` REUSE spec format.
- Annotation block 1 marks packaging/control assets (`PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, service/socket hooks, etc.) as:
- `SPDX-FileCopyrightText = "Arch Linux contributors"`
- `SPDX-License-Identifier = "0BSD"`
- Annotation block 2 marks patch file:
- path `0001-libdm-Makefile-add-an-empty-target-install_lvm2.patch`
- `SPDX-FileCopyrightText = "lvm2 contributors"`
- `SPDX-License-Identifier = "LGPL-2.1-only"`

## Dependencies
Depends on reuse-tooling interpretation of glob patterns and on repository files matching these patterns.

## Integration Role
Provides machine-parseable licensing provenance for automated compliance checks in packaging repositories.

## Risks
- Missing new file patterns can create silent compliance gaps.
- Incorrect attribution on patches can misstate provenance and legal obligations.

## Study Notes
- Clearly separates packaging-authored material (0BSD) from upstream-derived patch content (LGPL-2.1-only).
