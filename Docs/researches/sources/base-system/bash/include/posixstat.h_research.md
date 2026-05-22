# Research: sources/base-system/bash/include/posixstat.h

## Purpose
Provides POSIX-like `stat` file-type and permission macros when host headers are incomplete, inconsistent, or broken.

## Important Symbols / Config
- Include guard: `_POSIXSTAT_H_`.
- Includes `<sys/stat.h>` then repairs/mints macros.
- Handles broken macro sets via `STAT_MACROS_BROKEN` undef/reset.
- Defines or maps `S_IF*` and `S_IS*` families (`BLK/CHR/DIR/REG/FIFO/LNK/SOCK`).
- Permission macro synthesis (`S_IRUSR`, `S_IWUSR`, etc.) when missing.
- Convenience non-standard masks: `S_IRUGO`, `S_IWUGO`, `S_IXUGO`.

## Dependencies
- Configure symbols like `STAT_MACROS_BROKEN` plus platform `_S_IF*` alternatives.

## Integration Role
Ensures file mode and type checks in shell builtins and filesystem-sensitive logic compile and behave uniformly.

## Risks
- Emulated constants may diverge from niche platform kernel semantics.
- Non-standard compatibility assumptions can hide platform-specific edge behavior.

## Study Notes
- Includes explicit MinGW-oriented fallback comments for partially defined permission groups.
