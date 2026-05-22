# Research: sources/arch-packaging/packages/iptables/REUSE.toml

## Purpose
REUSE compliance manifest assigning SPDX metadata across packaging files in this directory.

## Important symbols/config
- `version = 1`.
- Annotation set 1 maps most packaging files (`PKGBUILD`, `.SRCINFO`, `.service`, `.rules`, flush scripts, etc.) to:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`
- Annotation set 2 maps `*.patch` to GPL-2.0-only with upstream iptables contributor attribution.

## Dependencies
Couples with `LICENSE` and any license-scanning CI expecting REUSE-compatible metadata.

## Integration role
Separates local packaging licensing from upstream patch/source licensing for compliance clarity.

## Risks
New files not matching current globs may become unannotated and fail compliance checks.

## Study notes
The explicit inclusion of `iptables-legacy-flush` and `iptables-nft-flush` indicates these scripts are treated as Arch-authored packaging assets.
