# Research: sources/arch-packaging/packages/networkmanager/LICENSE

## Purpose
Repository-level license text for Arch packaging-side files in this directory.

## Important symbols/config
- Copyright holder: `Arch Linux Contributors`.
- License terms correspond to `0BSD`-style permissive grant (use/copy/modify/distribute with warranty disclaimer).

## Dependencies
- Referenced by compliance metadata (notably `REUSE.toml` annotations declaring SPDX identifiers).

## Integration role
Provides legal provenance for packaging scripts/metadata maintained by Arch contributors, separate from upstream NetworkManager licensing.

## Risks
- If SPDX declarations and license text diverge, compliance automation may flag inconsistencies.
- Ambiguity can arise if readers confuse packaging license with upstream software license.

## Study notes
- Validate with `REUSE.toml` whenever adding new packaging files.
- Distinguish clearly between packaging artifact license and built software component licenses.
