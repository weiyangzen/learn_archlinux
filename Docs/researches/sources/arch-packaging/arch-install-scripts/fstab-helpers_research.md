# Research: sources/arch-packaging/arch-install-scripts/fstab-helpers

## Purpose
Provides reusable helpers and filesystem metadata tables for `genfstab` mount parsing and option normalization.

## Important Symbols/Config
- `declare -A pseudofs_types`: extensive pseudo-filesystem registry (derived from util-linux list).
- `declare -A fsck_types`: filesystem-to-fsck capability map.
- Escaping utilities:
  - `mangle` / `unmangle` for fstab-safe whitespace/backslash encoding.
  - `valid_number_of_base` and `try_cast` for robust escape parsing.
- Option-string manipulation suite:
  - `optstring_match_option`, `optstring_remove_option`, `optstring_append_option`, `optstring_prepend_option`, `optstring_get_option`, `optstring_has_option`, `optstring_normalize`.
- Device-mapper resolver: `dm_name_for_devnode` via `/sys/class/block/*/dm/name`.

## Dependencies
- Bash associative arrays and parameter expansion.
- Kernel sysfs (`/sys/class/block`) for dm mapping.

## Integration Role
Abstracts complex escaping and mount-option semantics out of `genfstab.in`, keeping generator logic readable and consistent.

## Risks
- Static `pseudofs_types` and `fsck_types` can lag new filesystem types.
- Option parser is comma-delimited and string-based; unusual option syntax could evade intended normalization.

## Study Notes
- Another include-style file (`#!/hint/bash`), intended for m4 inclusion rather than direct execution.
