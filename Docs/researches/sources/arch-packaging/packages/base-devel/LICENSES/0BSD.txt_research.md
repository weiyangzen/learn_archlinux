# Research: sources/arch-packaging/packages/base-devel/LICENSES/0BSD.txt

## Purpose
Provides the 0BSD-style permissive license text used by the `base-devel` packaging subtree so downstream users and tooling can verify redistribution/use rights.

## Important symbols/config
- No code symbols are defined; this is legal policy text.
- Core grant: permission to use/copy/modify/distribute for any purpose, with or without fee.
- Core disclaimer: software is provided "AS IS" with warranty and liability disclaimers.

## Dependencies
- Referenced through the packaging license layout at `sources/arch-packaging/packages/base-devel/LICENSES/`.
- Filesystem context indicates `0BSD.txt` is symlinked to `../LICENSE`, so effective content depends on the target license file staying aligned.

## Integration role
- Acts as compliance metadata in source/package distribution.
- Supports SPDX-like or package-manager license checks by keeping canonical license text in-tree.

## Risks
- Symlink target drift risk: if `../LICENSE` changes unexpectedly, `LICENSES/0BSD.txt` semantics change without editing this path directly.
- Typographic variant risk: uses curly quotes in `“AS IS”`; tools expecting ASCII-only canonical text may flag false differences.

## Study notes
- File size is 646 bytes and type is UTF-8 text.
- Text matches the standard short permissive 0BSD disclaimer structure plus Arch Linux contributor copyright line.
