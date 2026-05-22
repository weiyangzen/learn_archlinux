# Research: sources/base-system/btrfs-progs/kernel-shared/messages.c

## Purpose
Implements btrfs shared logging/error helpers: error decoding, filesystem error reporting, ratelimited printk path, and panic-report formatting.

## Important symbols/config
- `btrfs_decode_error(int)`: maps key errno values to btrfs-readable strings.
- `__btrfs_handle_fs_error(...)`: common fatal/nonfatal fs error reporter.
- `_btrfs_printk(...)`: central formatted logger with loglevel extraction and per-level ratelimiting.
- `__btrfs_panic(...)`: emits fatal context prior to caller-side `BUG()`.
- `CONFIG_PRINTK`, `CONFIG_PRINTK_INDEX` gates output/index behavior.
- 32-bit warning paths: `btrfs_warn_32bit_limit`, `btrfs_err_32bit_limit` (conditional build).

## Dependencies
- Includes `ctree.h`, `messages.h`, stdarg/errno support.
- Uses `btrfs_fs_info`, `super_block`, state/flag helpers and rate-limit infrastructure.

## Integration role
Provides uniform log shape (`root/device/function/line/error`) across tree, checker, transaction, and UUID paths; makes corruption and state transitions diagnosable while preserving kernel-compatible macros from `messages.h`.

## Risks
- Some full kernel-side remediation is explicitly disabled (`#if 0`), so logs may imply stronger handling than userspace actually does.
- Formatting and ratelimit behavior are critical for debuggability; accidental changes can suppress high-value diagnostics.

## Study notes
- Pair with `messages.h` macro layer to understand how callers map `btrfs_err/warn/info/debug` to this implementation.
- Error code conventions (`-EUCLEAN`, `-EROFS`) are central to checker/transaction flow.
