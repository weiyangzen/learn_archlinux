# Research: `sources/arch-packaging/packages/tzdata/LICENSE`

## Purpose
Repository/package-level license text granting broad reuse rights for Arch-maintained packaging content.

## Important Symbols/Config
- Copyright: `Arch Linux Contributors`
- Permission grant: use/copy/modify/distribute for any purpose with or without fee
- Warranty/liability disclaimer: software provided "AS IS"

## Dependencies
- Referenced by packaging/compliance workflows; copied into package license path during `package()`.
- Aligns with REUSE annotations (`SPDX-License-Identifier = 0BSD`) for metadata-driven license scanning.

## Integration Role
Serves as the legal basis for this packaging layer and as install-time license artifact (`/usr/share/licenses/tzdata/LICENSE`).

## Risks
- Potential confusion with upstream tz database licensing if consumers conflate Arch packaging license with bundled upstream data/code licensing.
- Compliance drift if SPDX metadata and text file diverge in future edits.

## Study Notes
- Text matches standard 0BSD-style wording and is short/simple for automated compliance interpretation.
