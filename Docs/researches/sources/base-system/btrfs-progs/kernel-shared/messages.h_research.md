# Research: sources/base-system/btrfs-progs/kernel-shared/messages.h

## Purpose
Defines the shared btrfs logging/assertion/error-handling macro surface used across kernel-shared code.

## Important symbols/config
- Logging wrappers: `btrfs_crit/err/warn/info`, `*_rl`, `btrfs_debug` variants.
- Core print hook: `btrfs_printk` -> `_btrfs_printk` (or no-op when printk disabled).
- RCU-wrapped emission macros: `btrfs_printk_in_rcu`, `btrfs_printk_rl_in_rcu`.
- Assertion framework: `ASSERT(...)` (supports optional printf payload on modern compilers).
- Error/panic entry points: `btrfs_handle_fs_error`, `btrfs_panic`.
- 32-bit capacity constants and warning APIs (`BTRFS_32BIT_MAX_FILE_SIZE`, threshold).

## Dependencies
- Includes `kerncompat.h`, `kernel-lib/bitops.h`, `common/messages.h`.
- References `btrfs_fs_info` and kernel-style build flags (`CONFIG_PRINTK`, `DEBUG`, `CONFIG_BTRFS_ASSERT`).

## Integration role
This header is the canonical observability interface. Most shared modules depend on these macros for consistent severity tagging, rate limiting, asserts, and fatal escalation behavior.

## Risks
- Macro-heavy interface can obscure control flow and side effects (RCU scope, ratelimiting).
- Build-flag combinations (`DEBUG`, dynamic debug, printk off) significantly change behavior; tests must account for that.

## Study notes
- Start from macros used in `tree-checker.c` and `transaction.c`, then map to `messages.c` implementation.
- The optional-argument assert macro mechanics are nontrivial and compiler-version sensitive.
