# Research: sources/arch-packaging/packages/archinstall/REUSE.toml

## Purpose
REUSE compliance manifest declaring default copyright and SPDX license annotations for packaging-related file patterns.

## Important symbols/config
- `version = 1`
- One `[[annotations]]` block covering `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `README.md`, and many packaging glob patterns (`*.service`, `*.hook`, etc.)
- `SPDX-FileCopyrightText = "Arch Linux contributors"`
- `SPDX-License-Identifier = "0BSD"`

## Dependencies
Used by REUSE/license-scanning tooling to infer metadata without per-file SPDX headers.

## Integration role
Defines compliance defaults for repository packaging assets and aligns with `LICENSE` text.

## Risks
- New file types not matching listed globs may become unannotated in compliance scans.
- If package metadata claims different licensing semantics without clarification, reviewers may misinterpret legal scope.

## Study notes
Centralized annotation strategy keeps packaging files lightweight while preserving SPDX traceability.
