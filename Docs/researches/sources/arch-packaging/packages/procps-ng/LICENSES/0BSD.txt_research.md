# Research: sources/arch-packaging/packages/procps-ng/LICENSES/0BSD.txt

## Purpose
This file provides the `0BSD` license text used in the `procps-ng` Arch packaging subtree. It records the legal grant and warranty disclaimer that governs covered packaging-side material.

## Important Symbols / Config
- License identifier by path convention: `0BSD` (`LICENSES/0BSD.txt`).
- Symlink topology: `LICENSES/0BSD.txt` points to `../LICENSE`, indicating a single canonical license text reused from package root.
- Core clauses present:
  - unrestricted permission to use/copy/modify/distribute, with or without fee;
  - full "AS IS" disclaimer and liability exclusion.

## Dependencies
- Filesystem dependency on symlink target: `sources/arch-packaging/packages/procps-ng/LICENSE`.
- Process dependency on packaging/release tooling that expects SPDX-like license placement under `LICENSES/`.

## Integration Role
- Acts as the legal artifact for compliance scanning and downstream redistribution in the `procps-ng` package sources.
- The symlinked layout reduces duplication while keeping license discoverable in the standard `LICENSES/` location.

## Risks
- Symlink fragility: if `../LICENSE` is moved or removed, this path breaks and automated license checks may fail.
- Text encoding/typography risk: uses smart quotes in `“AS IS”`; strict byte-level checkers may differ from plain-ASCII templates.
- Attribution drift risk: copyright header is specific (`Arch Linux Contributors`), so reuse outside this context may need review.

## Study Notes
- File is plain UTF-8 text and human-readable.
- Size observed from manifest/local check: `646 bytes`.
- Content matches canonical short permissive 0BSD-style grant/disclaimer language.
