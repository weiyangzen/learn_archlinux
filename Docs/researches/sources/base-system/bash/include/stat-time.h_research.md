# Research: sources/base-system/bash/include/stat-time.h

## Purpose
Portable extraction/comparison of high-resolution timestamps from `struct stat`, including access/change/modify and optional birth times.

## Important Symbols / Config
- Include guard: `STAT_TIME_H`.
- Includes `<sys/stat.h>` and selectively includes headers defining `struct timespec`.
- Fallback `struct timespec` definition when absent.
- Internal selector macros: `STAT_TIMESPEC`, `STAT_TIMESPEC_NS` for different platform field layouts.
- Inline accessors:
  - `get_stat_atime_ns`, `get_stat_ctime_ns`, `get_stat_mtime_ns`, `get_stat_birthtime_ns`
  - `get_stat_atime`, `get_stat_ctime`, `get_stat_mtime`, `get_stat_birthtime`
- Comparator: `timespec_cmp(a, b)`.
- Windows special-case: treat `st_ctime` as file creation time on native Windows (not Cygwin).

## Dependencies
- Many configure macros describing `struct stat` time field variants.
- Optional platform headers (`time.h`, `sys/time.h`, `pthread.h`).

## Integration Role
Supplies consistent timestamp semantics for shell features that need mtime/ctime precision and optional creation time handling.

## Risks
- Birth-time support is platform-fragmented and may return sentinel `{-1,-1}`.
- Heuristics that sanitize invalid birthtimes can discard rare valid edge values.

## Study Notes
- Header contains explicit workarounds for historical FreeBSD/NetBSD birthtime anomalies.
