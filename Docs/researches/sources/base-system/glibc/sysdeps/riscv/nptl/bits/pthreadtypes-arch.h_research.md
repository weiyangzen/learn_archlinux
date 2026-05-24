# Research: sources/base-system/glibc/sysdeps/riscv/nptl/bits/pthreadtypes-arch.h

Source group: `group-002989-c70a8768f8c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/riscv/nptl/bits/pthreadtypes-arch.h`

**Purpose**
- Defines RISC-V ABI-facing size/alignment macros for opaque pthread/NPTL types in glibc.
- Ensures public `pthread_*` objects have stable architecture-specific layouts across compilation units and libraries.

**Important symbols / configuration**
- Fixed-size macros:
  - `__SIZEOF_PTHREAD_MUTEXATTR_T = 4`
  - `__SIZEOF_PTHREAD_COND_T = 48`
  - `__SIZEOF_PTHREAD_CONDATTR_T = 4`
  - `__SIZEOF_PTHREAD_RWLOCKATTR_T = 8`
  - `__SIZEOF_PTHREAD_BARRIERATTR_T = 4`
- Word-size split via `#if __WORDSIZE == 64`:
  - 64-bit: `ATTR=56`, `MUTEX=40`, `RWLOCK=56`, `BARRIER=32`
  - 32-bit: `ATTR=32`, `MUTEX=32`, `RWLOCK=48`, `BARRIER=20`
- Alignment hooks:
  - `__LOCK_ALIGNMENT`
  - `__ONCE_ALIGNMENT`
  - Both empty on this target (no extra attribute applied).

**Dependencies**
- `#include <bits/endian.h>` (indirectly ties into architecture/ABI config headers).
- Relies on toolchain-provided `__WORDSIZE`.

**Integration role**
- Consumed by glibc pthread type declarations and initializers to match internal struct sizes.
- Part of the libc ABI contract: incorrect values can break binary compatibility and synchronization object correctness across DSOs.

**Risks**
- Any size mismatch versus internal structs (for mutex/rwlock/etc.) can cause memory corruption or silent runtime lock failures.
- ABI changes here are high-risk and effectively versioned forever for existing binaries.

**Study notes**
- Cross-check these constants against corresponding internal struct definitions under `sysdeps/riscv/nptl/bits/*`.
- Validate 32-bit vs 64-bit packing assumptions during any porting/refactor work.


### FILE: `sources/base-system/glibc/sysdeps/riscv/nptl/bits/struct_rwlock.h`

**Purpose**
- Declares RISC-V internal layout of `struct __pthread_rwlock_arch_t` and static initializer macro used by pthread rwlock internals.
- Encodes futex-related state fields and ABI-stable padding strategy.

**Important symbols / configuration**
- Core state fields:
  - `__readers`, `__writers`
  - `__wrphase_futex`, `__writers_futex`
  - `__cur_writer`, `__shared`, `__flags`
- Explicit padding for extensibility:
  - `__pad3`, `__pad4`, plus `__pad1/__pad2` variants.
- Conditional layout:
  - 64-bit path stores `__shared` as `int` and has two `unsigned long` pads.
  - 32-bit path packs `__flags`/`__shared` into bytes with endian-dependent ordering.
- Initializer macro:
  - `__PTHREAD_RWLOCK_INITIALIZER(__flags)` emits field-order-correct zero/init list for each ABI/endianness case.

**Dependencies**
- Uses predefined macros: `__WORDSIZE`, `__BYTE_ORDER`, `__BIG_ENDIAN`.
- Coupled to pthread headers/macros that embed or initialize rwlocks.

**Integration role**
- Backend storage model for `pthread_rwlock_t` on RISC-V; must match size constants from `pthreadtypes-arch.h`.
- Supports lock algorithm internals (reader/writer counters, futex wait channels, current-writer tracking, process-shared flagging).

**Risks**
- Reordering or resizing fields can break ABI and static initializer correctness.
- Endianness-specific byte packing is a subtle failure point for cross-compilation/testing.
- Padding retained “for safety/future extensibility”; removing it may reduce forward-compatibility headroom.

**Study notes**
- Verify this struct’s `sizeof` matches `__SIZEOF_PTHREAD_RWLOCK_T` for both word sizes.
- Compare with other architectures’ rwlock structs to understand shared NPTL invariants vs RISC-V-specific choices.


