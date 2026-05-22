# Research: sources/arch-packaging/packages/procps-ng/REUSE.toml

## Purpose
Defines SPDX/REUSE license annotation defaults for packaging-related files in this directory.

## Important Symbols / Config
- `version = 1` REUSE schema marker.
- Single `[[annotations]]` block covering many packaging file patterns:
  - explicit files like `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`
  - globs such as `keys/**`, `*.service`, `*.timer`, `*.desktop`, etc.
- Assigned metadata:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
Used by REUSE compliance tooling to infer licensing for matched files; depends on path patterns matching real repository layout.

## Integration Role
Provides scalable licensing coverage without per-file headers across common Arch packaging auxiliary files.

## Risks
- Files outside listed patterns may become unlabeled in compliance checks.
- Over-broad patterns can accidentally apply `0BSD` to files intended to carry different licensing metadata.

## Study Notes
- Strategy matches the local `LICENSE` file text and typical Arch packaging convention for metadata/scripts.
- This file governs packaging assets only, not necessarily upstream project source licensing.
