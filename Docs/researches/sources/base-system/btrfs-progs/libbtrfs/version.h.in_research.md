# Research: sources/base-system/btrfs-progs/libbtrfs/version.h.in

## Purpose
Template header for build-time generation of libbtrfs version macros.

## Important Symbols / Config
- `BTRFS_LIB_MAJOR`, `BTRFS_LIB_MINOR`, `BTRFS_LIB_PATCHLEVEL`: substituted from build system variables.
- `BTRFS_LIB_VERSION`: numeric composite (`major*10000 + minor*100 + patch`).
- `BTRFS_BUILD_VERSION`: printable string containing package version.

## Dependencies
- Autotools/configure substitution tokens:
- `@LIBBTRFS_MAJOR@`, `@LIBBTRFS_MINOR@`, `@LIBBTRFS_PATCHLEVEL@`, `@PACKAGE_VERSION@`.

## Integration Role
Exposes compile-time and runtime-identifiable library version metadata for consumers and diagnostics.

## Risks
- Incorrect build substitution yields misleading ABI/version reporting.
- Numeric encoding assumes bounded component widths (conventional but implicit).

## Study Notes
- Generated output should be checked when investigating version mismatch bugs in downstream builds.
