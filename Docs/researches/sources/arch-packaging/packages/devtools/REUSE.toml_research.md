# Research: sources/arch-packaging/packages/devtools/REUSE.toml

## Purpose
REUSE compliance configuration assigning SPDX licensing metadata to packaging-related files.

## Important symbols/config
- `version = 1`.
- One `[[annotations]]` block with path globs including:
  - `PKGBUILD`, `README.md`, `.SRCINFO`, `.nvchecker.toml`.
  - Service/config/install file patterns (`*.service`, `*.socket`, `*.timer`, etc.).
  - `keys/**` and other packaging support files.
- SPDX fields:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
Consumed by REUSE tooling (`reuse` CLI) for license linting and SPDX metadata generation.

## Integration role
Defines default legal attribution for packaging repository files, complementing `LICENSE` and helping automated compliance checks in maintainer workflows.

## Risks
- Broad globs may unintentionally cover new files that should have different licensing metadata.
- If directory structure changes, annotation coverage can become incomplete without visible runtime failure.

## Study notes
- Confirms split between repository metadata license (`0BSD`) and packaged software license declared in `PKGBUILD` (`GPL-3.0-or-later`).
