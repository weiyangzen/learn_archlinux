# Research: sources/arch-packaging/packages/filesystem/REUSE.toml

## Purpose
SPDX/REUSE compliance mapping for licensing metadata across package files.

## Important symbols/config
- `version = 1`.
- Single annotation block covering `PKGBUILD`, `.SRCINFO`, common config/script/art asset globs.
- Applies `SPDX-FileCopyrightText = "Arch Linux contributors"` and `SPDX-License-Identifier = "0BSD"`.

## Dependencies
- Used by REUSE tooling and license CI checks.

## Integration role
Central source of per-file license attribution for this package subtree.

## Risks
- Missing paths in annotations can create compliance gaps.

## Study notes
- Includes both explicit file names (e.g., `arch-release`) and broad globs (`*.conf`, `*.sh`, `*.svg`, `*.png`).
