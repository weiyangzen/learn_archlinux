# Research: sources/base-system/btrfs-progs/libbtrfsutil/libbtrfsutil.pc.in

## Purpose
`pkg-config` template for distributing compile/link metadata of `libbtrfsutil`.

## Important symbols/config
- Variables: `@prefix@`, `@exec_prefix@`, `@libdir@`, `@includedir@` substituted at build/install time.
- Metadata: name/description/version URL.
- Consumer flags:
  - `Cflags: -I${includedir}`
  - `Libs: -L${libdir} -lbtrfsutil`

## Dependencies
- Filled by build system with `BTRFS_VERSION_PLAIN` and install paths.

## Integration role
- Standard integration entry for downstream C projects using `pkg-config`.

## Risks
- Incorrect substitution or install layout breaks compile/link discovery downstream.

## Study notes
- Very small but packaging-critical for external consumers.
