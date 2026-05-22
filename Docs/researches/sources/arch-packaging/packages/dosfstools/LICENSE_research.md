# Research: sources/arch-packaging/packages/dosfstools/LICENSE

## Purpose
Repository-side license text for Arch packaging files in this package directory.

## Important Symbols / Config
- Copyright holder label: `Arch Linux Contributors`.
- Grants broad rights to use/copy/modify/distribute.
- Warranty disclaimer and liability limitation language.
- Text corresponds to permissive `0BSD`-style terms.

## Dependencies
- Semantically tied to `REUSE.toml` annotations (`SPDX-License-Identifier = "0BSD"`).
- Applies to packaging repo content, not necessarily upstream `dosfstools` project licensing.

## Integration Role
Provides legal basis for redistribution and modification of packaging metadata/scripts in this folder.

## Risks
- Potential confusion between packaging license (`0BSD`) and packaged software license (`GPL-3.0-or-later` in `PKGBUILD`).
- Downstream users may misattribute scope if they do not read SPDX annotations.

## Study Notes
- This is the standard concise permissive license used across Arch packaging repositories.
- Important to keep distinction: package recipe files vs upstream source code license.
