# Research: sources/arch-packaging/packages/polkit/REUSE.toml

## Purpose
Defines SPDX licensing annotations for files in this package directory under REUSE compliance.

## Important symbols/config
- `version = 1`.
- Annotation block 1 marks packaging/support files (`PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, unit templates, hooks, etc.) as:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`
- Annotation block 2 marks `*.patch` as:
  - `SPDX-FileCopyrightText = "polkit contributors"`
  - `SPDX-License-Identifier = "LGPL-2.0-or-later"`

## Dependencies
Applies to repository file globs; must reflect actual file authorship/licensing and align with LICENSE practice.

## Integration role
Automates license provenance mapping for compliance tooling and downstream redistribution.

## Risks
- Missing or stale glob coverage can leave files without SPDX attribution.
- Incorrect classification between Arch packaging files and upstream-derived patches can create legal risk.

## Study notes
This file encodes dual-origin licensing boundary: Arch packaging metadata vs upstream polkit patch content.
