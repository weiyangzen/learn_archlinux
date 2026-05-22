# Research: sources/arch-packaging/pacman/scripts/libmakepkg/source/local.sh.in

## Purpose
Handles local, non-URL source entries by verifying they exist in expected build context; no network fetching or extraction logic.

## Important symbols and config
- Guard: `LIBMAKEPKG_SOURCE_LOCAL_SH`.
- Imports: `util/message.sh`, `util/pkgbuild.sh`.
- `download_local(netfile)`:
  - Resolves path via `get_filepath`.
  - If found: emits `Found <file>`.
  - If missing: emits fatal error (`"...not found...and is not a URL."`) and exits with missing-file semantics.

## Dependencies
- Runtime helpers: `get_filepath`, `get_filename`, logging helpers.
- Runtime context: local build directory state and source path mapping.

## Integration role
Fallback/local source validator in makepkg source handling. It complements protocol and VCS modules by covering plain local-path entries.

## Risks and edge cases
- Hard-fail behavior on missing files can stop builds early; correct but strict.
- No checksum/extract functions in this module, so downstream behavior depends on broader source pipeline.

## Study notes
- Minimal implementation by design: presence check only.
- Pairs with `file.sh.in`, which handles actual extraction for source files once staged.
