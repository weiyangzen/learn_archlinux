# Research: sources/arch-packaging/packages/iproute2/REUSE.toml

## Purpose
REUSE compliance manifest assigning SPDX copyright/license metadata to file groups in this package directory.

## Important Symbols / Config
- `version = 1`
- Annotation block 1:
  - Paths include `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, service/unit/template patterns, etc.
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`
- Annotation block 2:
  - Path: `0001-make-iproute2-fhs-compliant.patch`
  - `SPDX-FileCopyrightText = "iproute2 contributors"`
  - `SPDX-License-Identifier = "GPL-2.0-or-later"`

## Dependencies
Used by REUSE/SPDX tooling and by maintainers for auditing license provenance in packaging repositories.

## Integration Role
Separates licensing domains between Arch-authored packaging artifacts and imported/upstream-derived patch content.

## Risks
- New files not matched by existing patterns may become non-compliant.
- Incorrect annotation scope can misrepresent legal status of packaged artifacts.

## Study Notes
- Licensing split is coherent with the local `LICENSE` file and presence of a patch sourced from upstream context.
- Pattern coverage includes common Arch package adjunct files (`*.service`, `*.tmpfiles`, `*.hook`, etc.).
