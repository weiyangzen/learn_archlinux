# Research: sources/base-system/btrfs-progs/libbtrfs/kerncompat.h

## Purpose
Kernel-userspace compatibility shim for libbtrfs: harmonizes types, endian helpers, unaligned access helpers, error-pointer helpers, and minimal kernel-like macros in userspace builds.

## Important Symbols / Config
- Type and checker compatibility:
- `u8/u16/u32/u64`, `s32/s64`, `__le*`/`__be*`, optional `__CHECKER__` annotations.
- Error pointer helpers:
- `ERR_PTR`, `PTR_ERR`, `IS_ERR`, `IS_ERR_OR_NULL`, `MAX_ERRNO`.
- Panic helper:
- `BUG()` prints file/line/function then aborts.
- Endian conversion macros:
- `cpu_to_le*`, `le*_to_cpu` for big-endian and little-endian hosts.
- Unaligned access:
- `get_unaligned_le*`, `put_unaligned_le*`, packed helper wrappers.
- Simplified memory-order placeholders:
- `READ_ONCE`, `WRITE_ONCE` (documented as compatibility-only, not lockless semantics).

## Dependencies
- libc headers (`stdio.h`, `stdlib.h`, `endian.h`, `byteswap.h`, `stddef.h`).
- `asm/types.h` under temporary `__KERNEL__` define for kernel-style types.

## Integration Role
Enables shared kernel-inspired structs/macros across libbtrfs source files without requiring full kernel headers or semantics.

## Risks
- `READ_ONCE/WRITE_ONCE` here are intentionally simplified; incorrect for true concurrency semantics.
- Compatibility behavior differs by libc and architecture; subtle type/alignment issues can emerge on less-common targets.
- `BUG()` is process-terminating and aggressive for library contexts.

## Study Notes
- This header is foundational; most other libbtrfs headers assume these typedefs/macros exist.
- When auditing portability bugs, inspect this file first.
