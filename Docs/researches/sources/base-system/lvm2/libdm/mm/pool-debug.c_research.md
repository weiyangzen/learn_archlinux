# Research: sources/base-system/lvm2/libdm/mm/pool-debug.c

Source group: `group-003847-4dbef154925c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/libdm/mm/dbg_malloc.c`

- **Purpose**
  - Provides libdm allocation wrappers with two modes: plain libc behavior and debug-tracking behavior (`DEBUG_MEM`), plus optional Valgrind annotations (`VALGRIND_POOL`).
  - Detects common memory bugs: overruns, double-free, and leak reporting.

- **Important symbols / configuration**
  - `struct memblock`: header prepended to each debug allocation, stores linked-list pointers, size, allocation site (`file`,`line`), id, and `magic`.
  - Global debug state: `_head`, `_tail`, `_mem_stats` (current/max block and byte counters).
  - Debug allocators: `dm_malloc_aux_debug`, `dm_zalloc_aux_debug`, `dm_realloc_aux`, `dm_free_aux`, `dm_dump_memory_debug`, `dm_bounds_check_debug`.
  - Non-debug allocators: `dm_malloc_aux`, `_dm_malloc_aligned_aux`, `dm_zalloc_aux`.
  - Public wrappers switch at compile-time:
    - `DEBUG_MEM`: wrappers route to debug allocator family.
    - no `DEBUG_MEM`: wrappers route to `malloc/realloc/free/strdup` (aligned via `posix_memalign`).

- **Dependencies**
  - `libdm/misc/dmlib.h` for logging/macros (`log_error`, `LOG_MESG`, `return_0`, etc.).
  - libc: `malloc/free/realloc/strdup/posix_memalign/getpagesize/strlen/memcpy/memset`.
  - `assert.h`, `stdarg.h`; optional Valgrind `memcheck.h`.

- **Integration role**
  - Core memory backend for libdm wrappers (`dm_malloc`, `dm_free`, etc. via macros elsewhere).
  - Used by pool implementations and likely many libdm callers to centralize diagnostics and limit huge allocations (`> 50,000,000` rejected).

- **Risks / caveats**
  - Debug tracking is global and appears non-thread-safe (shared linked list/stats without locking).
  - `dm_malloc_aligned_wrapper` under `DEBUG_MEM` ignores requested alignment (explicit FIXME).
  - Size guard is fixed threshold; may reject legitimate large workloads.
  - Heavy `assert` usage means protection primarily in debug/assert-enabled builds.

- **Study notes**
  - Boundary-canary pattern: trailing `sizeof(unsigned long)` bytes set to block id and checked on free/bounds scan.
  - Memory fill patterns (`0xBA/0xBE` on alloc, `0xDE/0xAD` on free) help detect uninitialized/use-after-free in debugging.
  - `dm_dump_memory_debug` leak output includes allocation site and printable prefix of leaked buffer.

---

### `sources/base-system/lvm2/libdm/mm/pool-debug.c`

- **Purpose**
  - Debug-oriented memory pool implementation (`DEBUG_POOL`) prioritizing correctness checks and visibility over allocator speed.

- **Important symbols / configuration**
  - `struct block`: singly linked block metadata (`next`, `size`, `data`).
  - `struct dm_pool`: pool registry/list entry, lock/crc fields, object-builder state (`begun`, `object`), block chain (`blocks`,`tail`), stats.
  - `pool_stats`: tracks serial numbers, active/max blocks, current/max bytes.
  - Key APIs: `dm_pool_create/destroy/alloc/alloc_aligned/empty/free`, object assembly trio `begin_object/grow_object/end_object`, and `abandon_object`.
  - `DEFAULT_ALIGNMENT = __alignof__(double)`; alignment parameter is mostly ignored in debug mode (`FIXME` + assert).

- **Dependencies**
  - `dmlib.h` for list, logging, allocator wrappers.
  - `assert.h`.
  - Global pool registry `_dm_pools` from `pool.c`.

- **Integration role**
  - Included by `pool.c` when `DEBUG_POOL` is defined, replacing fast allocator backend.
  - Supports leak/accounting diagnostics and lock-state misuse reporting (`p->locked` checks logged).

- **Risks / caveats**
  - `dm_pool_free` frees from target block to tail (stack-like rollback), not arbitrary single-block free.
  - `dm_pool_abandon_object` frees `p->object` block struct but not `p->object->data` (possible leak in this path).
  - Alignment argument not truly implemented in this backend.
  - No explicit mutexing inside pool operations; thread-safety depends on external usage discipline.

- **Study notes**
  - Object growth strategy reallocates logical object into a new block and copies prior content.
  - `_pool_crc` / `_pool_protect` are stubs in debug backend (warnings indicate not implemented).

---

### `sources/base-system/lvm2/libdm/mm/pool-fast.c`

- **Purpose**
  - High-performance pool allocator backend used when `DEBUG_POOL` is not set; optimized for bump allocation and cheap bulk rollback.

- **Important symbols / configuration**
  - `struct chunk`: contiguous memory region with bump pointers (`begin`,`end`) and backward link (`prev`).
  - `struct dm_pool`: active chunk stack, one-entry spare chunk cache, pool name, chunk sizing, in-progress object fields, lock/crc fields.
  - Creation rounds `chunk_hint + header` up to next power of two.
  - Core internals: `_align_chunk`, `_new_chunk`, `_free_chunk`, `_pool_crc`, `_pool_protect`.
  - Object-builder APIs use `object_len` + staged growth in current/new chunk.
  - Optional modes:
    - `VALGRIND_POOL`: marks memory defined/noaccess around pool operations.
    - `DEBUG_ENFORCE_POOL_LOCKING`: page-aligned allocations + `mprotect` support.

- **Dependencies**
  - `base/memory/zalloc.h`, `dmlib.h`.
  - libc/memory: `malloc` family, `posix_memalign` (conditional), `memcpy`, `strlen`.
  - `mprotect` usage via `pool.c` lock/unlock path.
  - Global `_pagesize/_pagesize_mask` from `pool.c` under lock-enforcement mode.

- **Integration role**
  - Default pool engine included by `pool.c`.
  - Supports efficient short-lived allocations and transactional “free back to pointer” semantics (`dm_pool_free` rewinds chunk stack).

- **Risks / caveats**
  - `dm_pool_free` expects pointer within pool-managed chunk range; invalid pointers only logged as internal error.
  - Alignment logic assumes power-of-two `alignment` (bitmask math), caller must obey.
  - In lock-enforcement mode, correctness depends on page alignment and `mprotect` ranges; boundary math bugs would be high impact.
  - Not a general-purpose free-per-object allocator; usage model must match monotonic/rollback allocation.

- **Study notes**
  - Spare-chunk cache avoids frequent free/alloc oscillation (“bobbling”).
  - Growth path in `dm_pool_grow_object` migrates in-progress object to new chunk when capacity insufficient.
  - `_pool_crc` hashes chunk memory (excluding some tail space) for mutation detection across lock/unlock.

---

### `sources/base-system/lvm2/libdm/mm/pool.c`

- **Purpose**
  - Front controller for pool subsystem: selects backend (`pool-debug.c` vs `pool-fast.c`), maintains global pool registry, and provides common helpers (`strdup`, `zalloc`, lock/unlock, leak check).

- **Important symbols / configuration**
  - Global registry: `static DM_LIST_INIT(_dm_pools)` + `static pthread_mutex_t _dm_pools_mutex`.
  - Compile-time backend switch:
    - `#ifdef DEBUG_POOL` includes debug backend.
    - else includes fast backend.
  - Optional lock-enforcement globals (`DEBUG_ENFORCE_POOL_LOCKING`): `_pagesize`, `_pagesize_mask`, `ALIGN_ON_PAGE`.
  - Public APIs: `dm_pool_strdup`, `dm_pool_strndup`, `dm_pool_zalloc`, `dm_pools_check_leaks`, `dm_pool_locked`, `dm_pool_lock`, `dm_pool_unlock`.

- **Dependencies**
  - `dmlib.h`, `pthread`, `sys/mman.h`.
  - Backend-provided internals: `_pool_crc`, `_pool_protect`, `struct dm_pool` fields (`locked`, `crc`, `name`, etc.).

- **Integration role**
  - Central glue between callers and pool backend implementation.
  - Process-global leak reporting for unreleased pools; lock/unlock policy abstraction for mutation protection.

- **Risks / caveats**
  - `dm_pool_lock/unlock` behavior quality depends on backend implementation:
    - debug backend stubs `_pool_crc/_pool_protect`, so enforcement/checking may be effectively no-op there.
  - Lock misuse is runtime-checked but not compile-time enforced.
  - Global registry requires consistent create/destroy pairing to avoid leak reports at shutdown.

- **Study notes**
  - `dm_pool_unlock` verifies CRC only after restoring writable protection; mismatch flags post-fact tampering/corruption.
  - Leak checker logs each unreleased pool and ends with internal error marker, making it suitable for shutdown diagnostics.

