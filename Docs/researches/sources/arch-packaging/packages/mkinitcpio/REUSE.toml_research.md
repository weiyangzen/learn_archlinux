# Research: sources/arch-packaging/packages/mkinitcpio/REUSE.toml

## Purpose
REUSE compliance manifest mapping file patterns to SPDX copyright/license metadata.

## Important Symbols / Config
- `version = 1`.
- Annotation block 1:
  - Broad packaging file patterns (`PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, service/hooks/etc.).
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`.
  - `SPDX-License-Identifier = "0BSD"`.
- Annotation block 2:
  - `patch-udev.patch` specifically.
  - Copyright `mkinitcpio contributors`.
  - License `GPL-2.0-only`.

## Dependencies
Depends on REUSE tooling/conventions and consistent file naming/pattern coverage.

## Integration Role
Clarifies licensing boundaries between Arch packaging glue (0BSD) and upstream-derived patch content (GPL-2.0-only), supporting automated compliance scans.

## Risks
- New files outside listed patterns may become unannotated unless manifest is maintained.
- Incorrect pattern assumptions can misclassify legal provenance.

## Study Notes
- This file resolves the apparent license duality seen across `LICENSE` and package metadata.
- Explicit patch-level annotation is a strong provenance practice.
