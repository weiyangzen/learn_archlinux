# Research: sources/arch-packaging/packages/base/REUSE.toml

## Purpose
REUSE compliance manifest mapping multiple packaging-related file patterns to SPDX copyright and license metadata.

## Important Symbols / Config
- `version = 1`
- One `[[annotations]]` block with `path` glob list covering packaging artifacts (e.g., `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `*.service`, `*.hook`, etc.).
- `SPDX-FileCopyrightText = "Arch Linux contributors"`
- `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Consumed by REUSE/SPDX tooling for license audits.
- Complements `LICENSE` file for machine + human compliance.

## Integration Role
Standardizes license attribution across heterogeneous packaging support files without per-file headers, improving compliance automation and consistency.

## Risks
- Pattern omissions can leave new file types unannotated.
- If SPDX identifier changes without corresponding `LICENSE`/policy updates, compliance ambiguity can appear.

## Study Notes
- Inclusion of broad globs (`*.pam`, `*.socket`, `*.timer`, etc.) suggests reusable template policy across package dirs, even when some files are absent in this specific package.
