# Research: sources/arch-packaging/packages/exfatprogs/LICENSE

## Purpose
Repository-level license text covering Arch packaging-side files in this package directory.

## Important Symbols / Config
- Copyright: `Arch Linux Contributors`
- License grant: permissive copy/modify/distribute rights
- Warranty disclaimer and liability limitation text

## Dependencies
Aligned with `REUSE.toml` annotation (`SPDX-License-Identifier = 0BSD`) for packaging metadata files.

## Integration Role
Provides legal basis for reuse of Arch-maintained packaging artifacts (not necessarily upstream exfatprogs source license).

## Risks
- Ambiguity can arise if readers confuse packaging license (0BSD) with upstream software license (`GPL-2.0-or-later` in PKGBUILD metadata).
- Missing or inconsistent license declarations can fail compliance checks.

## Study Notes
- Text matches standard ISC/0BSD-style permissive wording used broadly in Arch packaging repos.
- Works with REUSE annotations to support automated license scanning.
