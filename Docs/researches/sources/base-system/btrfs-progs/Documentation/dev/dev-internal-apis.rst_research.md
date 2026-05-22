# Research: sources/base-system/btrfs-progs/Documentation/dev/dev-internal-apis.rst

## Purpose
Index of reusable internal userspace helper APIs in `btrfs-progs` meant to reduce ad-hoc duplicate implementations.

## Important symbols/config
- Option parsing helpers (`clean_args_no_options`, `check_argc_*`, `usage_*`, `parse_*`, getopt/getopt_long usage).
- Unit-format subsystem (`get_unit_mode_from_arg`, `pretty_size_mode`, `UNITS_*`, `HELPINFO_UNITS_*`).
- Path utilities (`PATH_MAX`, `path_cat_out`, `path_cat_out3`, `path_is_*`).
- Dynamic pointer array utility (`common/array.h`).
- TODO list of under-documented helper headers (cpu/device/messages/sysfs/etc.).

## Dependencies
- Depends on `common/*` headers and conventions inside `btrfs-progs` userspace code.
- Implicit dependency on Linux path limits and libc option parsing.

## Integration role
Acts as a refactoring map and onboarding pointer for choosing established helpers over open-coded logic.

## Risks
- Not exhaustive; stale if helper APIs evolve without doc updates.
- TODO backlog indicates discoverability gaps for contributors.

## Study notes
- Treat as a starting index; verify signatures and semantics in headers/callers before adoption.
