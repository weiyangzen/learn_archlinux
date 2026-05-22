# Research: `sources/base-system/btrfs-progs/include/kerncompat.h`

## Purpose
`kerncompat.h` is the userspace kernel-compatibility shim for `btrfs-progs`. It provides Linux-kernel-like types, macros, lightweight stubs, and helper functions so shared code can compile and run in userspace without depending on the full kernel runtime.

## Important Symbols And Configuration
- Core type and annotation compatibility: `u8/u16/u32/u64`, `s32/s64`, `sector_t`, `__bitwise`, `__force`, `__printf`, `__cold`, `__init`, `__user`, `__pure`.
- Memory/allocation wrappers: `kmalloc`, `kzalloc`, `kstrdup`, `kfree`, `vmalloc`, `vfree`, `kvzalloc`, `kvfree`, plus `kmem_cache_*` userspace implementations.
- Diagnostics and assertions: `BUG_ON`, `BUG`, `WARN_ON`, `WARN`, `print_trace`, `warning_trace`, `bugon_trace` (with optional glibc backtrace).
- Endianness and unaligned access helpers: `cpu_to_le*`, `le*_to_cpu`, `get_unaligned_*`, `put_unaligned_*`, `__le16/__le32/__le64`, `__be*`.
- Concurrency/locking facades: `mutex`, `spinlock_t`, `rw_semaphore`, `atomic_t`, `refcount_t`, `rcu_*`, waitqueue/workqueue stubs, `READ_ONCE`/`WRITE_ONCE` (documented as simplified).
- Utility macros used widely by kernel-derived code: `container_of`, `container_of_const`, `ALIGN`, `IS_ALIGNED`, `round_up/down`, `ARRAY_SIZE`, `min_not_zero`, `IS_ERR/PTR_ERR/ERR_PTR`, `const_ilog2`, `ilog2`.
- Build toggles and libc behavior:
  - `BTRFS_DISABLE_BACKTRACE` auto-defined for non-glibc or uClibc.
  - `DEBUG_BUILD_CHECKS` gates `BUILD_ASSERT`.
  - `IS_ENABLED(c)` hardwired to `0` in this userspace layer.

## Dependencies
- Standard C and libc headers: `stdio.h`, `stdlib.h`, `errno.h`, `string.h`, `stdint.h`, `stdbool.h`, `stdarg.h`, `features.h`.
- Endianness/byteswap: `endian.h`, `byteswap.h`.
- Linux UAPI/kernel-adjacent headers: `linux/types.h`, `linux/const.h`, and conditionally `asm/types.h` with temporary `__KERNEL__` define.
- Optional backtrace support: `execinfo.h` when backtrace is enabled.

## Integration Role In Repository
- Acts as a foundational include for userspace portions of `btrfs-progs` code that originated in or tracks Linux kernel interfaces.
- Reduces patch surface during kernel/userspace sync by keeping call sites mostly kernel-shaped while providing no-op or simplified behavior in userspace.
- Defines temporary btrfs-specific sync placeholders (`btrfs_merge_delalloc_extent`, `btrfs_reloc_cow_block`, etc.) to keep builds coherent while feature parity is in progress.

## Risks And Constraints
- Many primitives are semantic stubs, not full kernel equivalents:
  - Locking and atomic ops are non-thread-safe simplifications.
  - Memory barriers and scheduling/RCU functions are mostly no-op.
  - Workqueue and waitqueue behavior is not functional parity.
- `READ_ONCE`/`WRITE_ONCE` explicitly do not provide kernel-grade lockless guarantees.
- `IS_ENABLED(c)` always false can silently diverge behavior from kernel configs if code expects runtime/compile-time feature branching.
- Error-pointer and container macros rely on disciplined usage; misuse can still compile but fail at runtime.
- `BUG_ON` aborts process in userspace, which is intentional but high impact during testing.

## Study Notes
- Read this header as a compatibility contract, not a correctness model for kernel concurrency.
- When debugging functional mismatches between kernel and userspace logic, inspect whether a path depends on real locking, RCU, wait queues, or barrier semantics absent here.
- For portability analysis, verify libc assumptions first (especially backtrace behavior and type/header availability).
- For future sync work, temporary btrfs stubbed functions near file end are high-signal markers for incomplete upstream alignment.
