# Research: sources/arch-packaging/pacman/scripts/libmakepkg/executable/strip.sh.in

## Purpose
Ensures `strip` is available when binary/object stripping is enabled.

## Important symbols/config
- `LIBMAKEPKG_EXECUTABLE_STRIP_SH`: include guard.
- `executable_functions+=('executable_strip')`.
- `executable_strip()`: conditional on `check_option "strip" "y"`, then checks `type -p strip`.

## Dependencies
- Sources: `util/message.sh`, `util/option.sh`.
- External binary: `strip` (binutils).

## Integration role
Prevents late-stage packaging failures in symbol/object stripping routines.

## Risks
- No validation of target compatibility or strip flags; only command existence is checked.

## Study notes
Small but high-impact guard because stripping is common in release-oriented packaging defaults.
