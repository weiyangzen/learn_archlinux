# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/gzip.sh.in

## Purpose
Confirms `gzip` exists when the `zipman` option is enabled for compressing man/info pages.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_GZIP_SH`: include guard.
- `executable_functions+=('executable_gzip')`.
- `executable_gzip()`: `check_option "zipman" "y"` then `type -p gzip`.

## Dependencies
- Sources: `util/message.sh`, `util/option.sh`.
- External binary: `gzip`.

## Integration role
Preflight validation for documentation compression stage in package post-processing.

## Risks
- Only enforces presence when `zipman` is active; custom compression workflows are outside this module.

## Study notes
Another option-gated single-binary check module; tightly scoped and intentionally minimal.
