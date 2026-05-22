# Research: sources/base-system/btrfs-progs/Makefile.extrawarn

## Purpose
Encapsulates compiler warning policy and feature-detection helpers for optional strict warning modes.

## Important Symbols/Config
- Helper macros: `try-run`, `cc-option`, `cc-disable-warning`.
- Supports `W=1/2/3` levels mapped to progressively stricter warning bundles.
- Exports `BUILD_ENABLE_EXTRA_GCC_CHECKS` from command-line `W`.
- Adds clang-specific warning suppressions when extra checks are not explicitly requested.

## Dependencies
- Used by top-level `Makefile` via `include Makefile.extrawarn`.
- Relies on compiler support probing at build time.

## Integration Role
Provides portable warning controls across gcc/clang versions without hard-failing on unsupported flags.

## Risks
- Warning presets can diverge from current compiler diagnostics over time.
- Over-suppression may hide legitimate new warnings.

## Study Notes
Unknown `W=` values trigger a make error, so CI scripts should pin accepted levels only.
