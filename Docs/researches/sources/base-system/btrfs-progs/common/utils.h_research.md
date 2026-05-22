# Research: sources/base-system/btrfs-progs/common/utils.h

## Purpose
Declares the main common utility interface consumed across `btrfs-progs` command and helper code.

## Important Symbols/Config
- `enum exclusive_operation` maps command-level exclusive tasks (`balance`, `device add/remove/replace`, `resize`, etc.).
- Core APIs for fs info, fsid lookup, mount/root lookup, space info (`get_df`), group/profile strings, exclusive-op checks.
- Global config model:
- `struct btrfs_config` with `output_format`, `verbose`, `dry_run`, parameter list.
- `bconf_*` functions to initialize and mutate runtime behavior.
- PRNG and environment helpers (`rand_*`, `init_rand_seed`, `get_env_bool`).
- Inline helpers:
- `btrfs_type_to_imode(...)` maps Btrfs dir item type to POSIX mode bits.
- `btrfs_err_str(...)` maps kernel error enums to user-facing messages.

## Dependencies
- `kernel-lib/list.h` and `kernel-shared/volumes.h` plus `kerncompat.h` and POSIX stat/bool types.

## Integration Role
Defines a high-impact shared interface; many commands indirectly depend on this header for FS discovery, behavior flags, and messaging consistency.

## Risks
- Large API surface encourages accidental cross-layer dependencies.
- Global mutable state (`bconf`) can complicate concurrency and test isolation.
- Inline arrays/indexed mappings assume kernel constants remain in expected ranges.

## Study Notes
For safer evolution, document which APIs are command-layer only versus reusable library-grade helpers.
