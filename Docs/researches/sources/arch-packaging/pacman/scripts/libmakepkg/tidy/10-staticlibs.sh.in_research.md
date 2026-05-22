# Research: sources/arch-packaging/pacman/scripts/libmakepkg/tidy/10-staticlibs.sh.in

## Purpose
Provides `tidy_staticlibs`, which removes static libraries (`*.a`) when the `staticlibs` packaging option is disabled, but only if a corresponding shared object exists.

## Important symbols and config
- Sourcing guard: `LIBMAKEPKG_TIDY_STATICLIBS_SH`.
- Shared helper path setup via `MAKEPKG_LIBRARY`.
- Imports:
  - `util/message.sh`
  - `util/option.sh`
- Hook registration:
  - `packaging_options+=('staticlibs')`
  - `tidy_remove+=('tidy_staticlibs')`
- Main behavior:
  - Gate: `check_option "staticlibs" "n"`.
  - Enumerates `*.a` files with `find ... -print0`.
  - Deletes `libfoo.a` only when `libfoo.so` exists as file or symlink.

## Dependencies
- Shell read loop with null-delimited `find` output.
- Core utilities: `find`, `rm`.
- makepkg option plumbing and status messaging.

## Integration role
Part of tidy removal pipeline intended to shrink packages while preserving static-only libraries when no shared counterpart is present.

## Risks
- Shared-library detection is simplistic (`${l%.a}.so` only) and may miss versioned SONAME patterns like `.so.1` if unversioned `.so` symlink is absent.
- Operates from working directory root; wrong cwd could remove unintended archives.

## Study notes
- Safer than unconditional static library pruning because it preserves archives for packages that intentionally ship static-only artifacts.
- Uses null-safe file iteration, unlike some older shell cleanup snippets.
