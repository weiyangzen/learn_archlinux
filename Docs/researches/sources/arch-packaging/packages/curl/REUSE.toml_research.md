# Research: sources/arch-packaging/packages/curl/REUSE.toml

## Purpose
REUSE specification mapping SPDX license/copyright metadata onto package files.

## Important Symbols / Config
- `version = 1`.
- Annotation block 1 covers packaging/control files (`PKGBUILD`, `.SRCINFO`, service/hook/install patterns, `keys/**`, etc.) with:
- `SPDX-FileCopyrightText = "Arch Linux contributors"`
- `SPDX-License-Identifier = "0BSD"`
- Annotation block 2 targets `0000-dummy.keep` with:
- `SPDX-FileCopyrightText = "curl contributors"`
- `SPDX-License-Identifier = "MIT"`

## Dependencies
- Consumed by REUSE/license scanning tools during compliance checks.
- Works alongside local `LICENSE` file and per-file provenance.

## Integration Role
Provides auditable machine-readable licensing boundaries between Arch packaging artifacts and upstream-origin placeholder content.

## Risks
- Pattern-based coverage can omit new file types unless annotations are updated.
- Dual-license context (0BSD packaging vs MIT upstream artifacts) requires maintainers to keep provenance accurate.

## Study Notes
- The path glob set is broad and tuned for Arch package metadata conventions.
- `0000-dummy.keep` is explicitly singled out, confirming intentional provenance separation.
