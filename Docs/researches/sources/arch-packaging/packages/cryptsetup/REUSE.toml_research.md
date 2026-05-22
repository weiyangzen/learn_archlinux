# Research: sources/arch-packaging/packages/cryptsetup/REUSE.toml

## Purpose
Declares REUSE/SPDX metadata policy for packaging files in this directory.

## Important symbols/config
- `version = 1` for REUSE config format.
- Single `[[annotations]]` block covering globs such as `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `keys/**`, and common packaging unit files (`*.service`, `*.timer`, `*.hook`, etc.).
- Assigned SPDX fields:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Depends on REUSE-compliant tooling interpreting TOML annotations.
- Tied to presence/consistency of `LICENSE` file content.

## Integration role
Provides centralized license annotation defaults so packaging assets pass compliance checks without per-file boilerplate headers.

## Risks
- New file types not covered by `path` globs may appear unlicensed to compliance scanners.
- Mismatch between annotation scope and actual file ownership/license could create legal ambiguity.

## Study notes
- Extend `path` list when adding new packaging artifact extensions.
- Keep SPDX capitalization/text stable to avoid false negatives in tooling.
