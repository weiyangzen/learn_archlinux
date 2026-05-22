# Research: sources/arch-packaging/packages/cryptsetup/LICENSE

## Purpose
Repository-local license text for packaging files in this directory.

## Important symbols/config
- Copyright holder: `Arch Linux Contributors`.
- License grant language matches `0BSD` (permission without fee + warranty disclaimer).

## Dependencies
- Referenced by `REUSE.toml` SPDX annotations for compliance mapping.
- Applies to packaging metadata/scripts, not necessarily upstream `cryptsetup` project code license.

## Integration role
Provides legal basis for reuse/distribution of Arch packaging artifacts in this subtree.

## Risks
- Potential confusion between packaging license (`0BSD`) and upstream software license (`GPL-2.0-or-later` in package metadata).
- Compliance tooling may flag mismatches if SPDX annotations drift.

## Study notes
- Keep SPDX identifiers in `REUSE.toml` aligned with this file’s effective license text.
- Distinguish packaging-layer legal metadata from packaged software license metadata.
