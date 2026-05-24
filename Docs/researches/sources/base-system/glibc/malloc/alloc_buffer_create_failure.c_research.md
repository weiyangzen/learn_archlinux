# Research: sources/base-system/glibc/malloc/alloc_buffer_create_failure.c

Source group: `group-002408-0b68f6e5ffd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/malloc/Depend`
- **Purpose:** Declares subdir-level build/runtime dependency groups for `malloc` within glibc.
- **Important symbols/config:** `dlfcn`, `nptl`, `htl`, `rt` indicate linkage/test/use of dynamic loader, threading libraries, and realtime components.
- **Dependencies:** Pulls in thread and dynamic loading facilities used by allocator internals/tests.
- **Integration role:** Ensures malloc subtree is built with the right glibc component ordering.
- **Risks:** Misdeclared dependencies can cause subtle link-order/test failures, especially around threaded and preload-based tests.
- **Study notes:** Read alongside top-level glibc build rules to see how these tags expand per target.

## `sources/base-system/glibc/malloc/Makefile`
- **Purpose:** Master build/test orchestration for malloc, debug allocators, dynarray/alloc_buffer helpers, scripts (`mtrace`, `memusage`), and many test variants.
- **Important symbols/config:**
  - Test matrices: `tests`, `tests-static`, threaded variants, `tests-malloc-check`, `tests-mcheck`, `tests-malloc-hugetlb{1,2}`, `tests-malloc-largetcache`.
  - Tunables/env wiring: `MALLOC_CHECK_=3`, `GLIBC_TUNABLES` (`glibc.malloc.check`, `glibc.malloc.hugetlb`), `LD_PRELOAD=libc_malloc_debug.so`.
  - Built libs: `libmcheck.a`, `libmemusage`, `libc_malloc_debug`.
  - Compile-time toggles: `CPPFLAGS-malloc.c += -DUSE_TCACHE=1`, `CPPFLAGS-malloc-debug.c += -DUSE_TCACHE=0`.
- **Dependencies:** Perl, optional libgd/png/z for memusage graphing, shared thread library, dynamic preload tooling.
- **Integration role:** Central compatibility/test gate for allocator behavior across legacy hooks, tunables, threading, and instrumentation.
- **Risks:** Extremely combinatorial test space; exclusion lists must stay correct or CI signal becomes noisy/misleading.
- **Study notes:** Start from exclusion lists and generated threaded variants to understand intended test coverage boundaries.

## `sources/base-system/glibc/malloc/Versions`
- **Purpose:** ELF symbol version script for allocator symbols in `libc` and `libc_malloc_debug`.
- **Important symbols/config:**
  - Public ABI history: `GLIBC_2.0` through `GLIBC_2.43` (`aligned_alloc`, `reallocarray`, `mallinfo2`, `free_sized`, etc.).
  - Private/internal exports: `GLIBC_PRIVATE` helpers (`__libc_dynarray_*`, `__libc_alloc_buffer_*`, thread startup/freeres hooks).
- **Dependencies:** Tied to actual symbol definitions in malloc sources and debug DSO.
- **Integration role:** Preserves ABI/compat while allowing internal implementation evolution.
- **Risks:** Version/script mismatch causes loader or link failures and ABI regressions.
- **Study notes:** Cross-check every newly added allocator API against this file and compat stubs in `hooks.c`/`malloc-debug.c`.

## `sources/base-system/glibc/malloc/alloc_buffer_alloc_array.c`
- **Purpose:** Bump-allocation of an aligned array from fixed `alloc_buffer`.
- **Important symbols/config:** `__libc_alloc_buffer_alloc_array`, `ALIGN_UP`, `__builtin_mul_overflow`, failure marker via `alloc_buffer_mark_failed`.
- **Dependencies:** `alloc_buffer.h`, pointer arithmetic helpers.
- **Integration role:** Safe primitive used by internal fixed-buffer assembly paths.
- **Risks:** Caller must pass power-of-two `align`; function assumes this.
- **Study notes:** Good reference for overflow-safe pointer/size arithmetic pattern in glibc.

## `sources/base-system/glibc/malloc/alloc_buffer_allocate.c`
- **Purpose:** Creates an `alloc_buffer` backed by `malloc`.
- **Important symbols/config:** `__libc_alloc_buffer_allocate`; invalid buffer sentinel on malloc failure.
- **Dependencies:** `malloc`, `alloc_buffer_create`.
- **Integration role:** Bridges heap allocation into fixed-buffer API style.
- **Risks:** Caller owns returned pointer via `pptr`; must free externally.
- **Study notes:** Failure model is “invalid struct state” instead of errno-only.

## `sources/base-system/glibc/malloc/alloc_buffer_copy_bytes.c`
- **Purpose:** Copies raw bytes into buffer object passed by value.
- **Important symbols/config:** `__libc_alloc_buffer_copy_bytes`, `alloc_buffer_alloc_bytes`, `memcpy`.
- **Dependencies:** `alloc_buffer.h`, libc string routines.
- **Integration role:** Functional-style update of buffer state without requiring addressable caller object.
- **Risks:** Silent transition to failed state if allocation fails; caller must inspect buffer state.
- **Study notes:** Pattern reused by string helper below.

## `sources/base-system/glibc/malloc/alloc_buffer_copy_string.c`
- **Purpose:** NUL-terminated string copy into alloc buffer.
- **Important symbols/config:** `__libc_alloc_buffer_copy_string` delegates to byte-copy with `strlen(src)+1`.
- **Dependencies:** `alloc_buffer_copy_bytes`, `strlen`.
- **Integration role:** Convenience API for internal string packing.
- **Risks:** Requires valid `src`; no explicit NULL guard.
- **Study notes:** Thin wrapper; behavior fully inherits failure semantics of byte-copy path.

## `sources/base-system/glibc/malloc/alloc_buffer_create_failure.c`
- **Purpose:** Hard-fail path for invalid alloc buffer construction.
- **Important symbols/config:** `__libc_alloc_buffer_create_failure`, `__snprintf`, `__libc_fatal`.
- **Dependencies:** glibc fatal reporting internals.
- **Integration role:** Enforces fail-fast invariant for corrupted/invalid fixed-buffer setup.
- **Risks:** Process-terminating; inappropriate use in recoverable paths would be severe.
- **Study notes:** `start` is currently unused in message; size is key diagnostic.

## `sources/base-system/glibc/malloc/arena.c`
- **Purpose:** Core multi-thread arena/heap management for ptmalloc.
- **Important symbols/config:**
  - Heap sizing: `HEAP_MIN_SIZE`, `HEAP_MAX_SIZE`, hugetlb-aware `heap_min_size`.
  - TLS arena binding: `static __thread mstate thread_arena`.
  - Global coordination: `free_list_lock`, `list_lock`, `free_list`, `narenas`.
  - Lifecycle: `__ptmalloc_init`, atfork handlers, `__malloc_arena_thread_freeres`.
  - Arena selection/creation: `arena_get2`, `_int_new_arena`, `reused_arena`, `get_free_list`.
  - Heap ops: `alloc_new_heap`, `grow_heap`, `shrink_heap`, `heap_trim`.
- **Dependencies:** mmap/mprotect/madvise, tunables (`elf/dl-tunables.h`), thread locks, hugepage config (`mp_`), internal malloc chunk/arena structures.
- **Integration role:** Concurrency scaling layer between allocation requests and underlying chunk allocator.
- **Risks:** Explicit FIXME-noted data races around arena list traversal (`next_to_use`/`next` sync); lock-order correctness is critical for fork/thread safety.
- **Study notes:** Trace lock-order rules and atfork paths first; then study tunable-driven hugepage behavior and arena limit policy.

## `sources/base-system/glibc/malloc/dynarray-skeleton.c`
- **Purpose:** Macro-template implementation generating type-safe dynamic arrays.
- **Important symbols/config:**
  - Required macros: `DYNARRAY_STRUCT`, `DYNARRAY_ELEMENT`, `DYNARRAY_PREFIX`.
  - Optional behavior macros: `DYNARRAY_ELEMENT_FREE`, `DYNARRAY_ELEMENT_INIT`, `DYNARRAY_INITIAL_SIZE`, `DYNARRAY_FINAL_TYPE`.
  - Generated APIs: init/free/add/emplace/resize/finalize/at/clear/remove_last/failure handling.
- **Dependencies:** `malloc/dynarray.h` runtime helpers (`__libc_dynarray_*`), `malloc/realloc/free`, `errno`.
- **Integration role:** Reusable internal container facility replacing ad-hoc scratch-buffer growth patterns.
- **Risks:** Macro misuse can generate surprising semantics; `at` is fatal on bounds error; deferred failure state must be checked.
- **Study notes:** Understand scratch-vs-heap transition and failure marker model before using template in new subsystems.

## `sources/base-system/glibc/malloc/dynarray.h`
- **Purpose:** Shared dynarray ABI for skeleton-generated code and helper implementations.
- **Important symbols/config:** `struct dynarray_header`, `__dynarray_error_marker`, `__libc_dynarray_emplace_enlarge/resize/resize_clear/finalize/at_failure`.
- **Dependencies:** std types; hidden proto machinery when not `_ISOMAC`.
- **Integration role:** Contract layer between macro-generated typed frontend and untyped backend helpers.
- **Risks:** Backend helpers expect consistent `scratch` and `element_size`; mismatch breaks memory safety.
- **Study notes:** This header documents intended usage model better than individual helper C files.

## `sources/base-system/glibc/malloc/dynarray_at_failure.c`
- **Purpose:** Handles out-of-bounds dynarray access failures.
- **Important symbols/config:** `__libc_dynarray_at_failure` prints fatal message in libc builds, `abort()` otherwise.
- **Dependencies:** `stdio` and libc fatal path.
- **Integration role:** Centralized hard-fail endpoint used by generated `at` accessor.
- **Risks:** Non-recoverable termination; callers must avoid relying on bounds exceptions.
- **Study notes:** Distinguishes behavior for `_LIBC` vs non-libc builds/tests.

## `sources/base-system/glibc/malloc/dynarray_emplace_enlarge.c`
- **Purpose:** Growth policy for adding one element.
- **Important symbols/config:** exponential growth (`allocated + allocated/2 + 1`), small-element bootstrap sizes, overflow checks (`INT_MULTIPLY_WRAPV`), scratch-to-heap migration.
- **Dependencies:** `malloc/realloc/memcpy`, `errno`.
- **Integration role:** Performance-sensitive expansion backend for `add`/`emplace`.
- **Risks:** Allocation failure propagated as `false`; caller must convert into failed state consistently.
- **Study notes:** Compare with `resize` behavior (exact sizing) to understand two growth strategies.

## `sources/base-system/glibc/malloc/dynarray_finalize.c`
- **Purpose:** Produces final right-sized heap array from dynarray contents.
- **Important symbols/config:** handles failed state, empty-array special case, copies used elements, frees old non-scratch storage.
- **Dependencies:** `malloc/free/memcpy`.
- **Integration role:** Ownership transfer point used by generated `finalize`.
- **Risks:** On allocation failure returns `false` without freeing caller state (caller responsible).
- **Study notes:** Semantics intentionally split between helper and skeleton wrapper to keep typed behavior centralized.

## `sources/base-system/glibc/malloc/dynarray_resize.c`
- **Purpose:** Resizes dynarray to exact requested element count.
- **Important symbols/config:** no over-allocation for explicit resize path; overflow -> `ENOMEM`; scratch-aware realloc/malloc+copy.
- **Dependencies:** `intprops`, `malloc/realloc/memcpy`.
- **Integration role:** Backend for typed resize APIs and clear-resize wrapper.
- **Risks:** Caller must initialize new elements if needed (unless using clear/init wrapper).
- **Study notes:** Distinct from emplace growth, optimized for “known final size” operations.

## `sources/base-system/glibc/malloc/dynarray_resize_clear.c`
- **Purpose:** Resize plus zero-initialize newly added tail.
- **Important symbols/config:** wraps `__libc_dynarray_resize`, then `memset` new range.
- **Dependencies:** resize helper, `string.h`.
- **Integration role:** Safe backend when element teardown expects zero-init baseline.
- **Risks:** Assumes resize succeeded and arithmetic already validated there.
- **Study notes:** Used when `DYNARRAY_ELEMENT_FREE` exists without custom init.

## `sources/base-system/glibc/malloc/hooks.c`
- **Purpose:** Compatibility-only definitions for legacy malloc hooks and morecore symbols.
- **Important symbols/config:** conditional `SHLIB_COMPAT` export of `__malloc_initialize_hook`, `__after_morecore_hook`, `__morecore`, `__malloc_hook` family.
- **Dependencies:** symbol versioning/compat macros.
- **Integration role:** Preserves old ABI for binaries expecting removed/deprecated hooks.
- **Risks:** Legacy hooks are fragile and deprecated; easy source of confusion if treated as modern extension interface.
- **Study notes:** Read with `Versions` and `malloc-debug.c` to understand what remains functional vs stub/compat only.

## `sources/base-system/glibc/malloc/malloc-check.c`
- **Purpose:** Implements `MALLOC_CHECK_` / `glibc.malloc.check` debugging allocator behavior.
- **Important symbols/config:**
  - Includes allocator core via `#include "malloc.c"` with local overrides.
  - Integrity markers: `magicbyte`, block-chain boundary bytes.
  - Validation paths: `mem2chunk_check`, `top_check`.
  - Checked ops: `malloc_check`, `free_check`, `realloc_check`, `memalign_check`.
  - Tunable callback `set_mallopt_check`, init gate `initialize_malloc_check`.
- **Dependencies:** ptmalloc internals, locking, mtag support, tunables.
- **Integration role:** Optional corruption-detection mode used by debug DSO preloading.
- **Risks:** Heavy overhead and altered allocator behavior; can expose race-sensitive behavior differently than production allocator.
- **Study notes:** Important subtlety: magic-byte inversion during realloc validation and rollback on failure.

## `sources/base-system/glibc/malloc/malloc-debug.c`
- **Purpose:** `libc_malloc_debug.so` interposing allocator with mcheck/mtrace/malloc-check support.
- **Important symbols/config:**
  - Debug hook flags: `MALLOC_MCHECK_HOOK`, `MALLOC_MTRACE_HOOK`, `MALLOC_CHECK_HOOK`.
  - Lazy init via initial hooks (`malloc_hook_ini` etc.) and `generic_hook_ini`.
  - Interposed entrypoints for all major allocation APIs, plus `free_sized`/`free_aligned_sized`.
  - Fallback forwarding using `dlsym(RTLD_NEXT, ...)` for admin APIs (`mallopt`, `malloc_info`, etc.) when not in check mode.
  - Compat stubs for removed `malloc_get_state`/`malloc_set_state`.
- **Dependencies:** libc allocator symbols, dlfcn, mcheck/mtrace/malloc-check modules, shlib compat.
- **Integration role:** Main debugging preload DSO and ABI-compat shim for historical hook workflows.
- **Risks:** Interposition ordering and init assumptions (single-threaded early init) are sensitive; mixed hook modes can be hard to reason about.
- **Study notes:** Track control flow by hook-flag checks per API; this file is policy glue more than allocator core logic.

## `sources/base-system/glibc/malloc/malloc-internal.h`
- **Purpose:** Internal malloc subsystem declarations used across libc.
- **Important symbols/config:** fork hooks, thread freeres hook, debug init, allocator init (`__ptmalloc_init`).
- **Dependencies:** allocator machine/sysdep/size/hugepage headers.
- **Integration role:** Narrow internal interface boundary for lifecycle and platform glue.
- **Risks:** Misuse outside intended init/fork/thread phases can break allocator invariants.
- **Study notes:** Good entry point for mapping who calls malloc lifecycle hooks in libc startup/thread teardown paths.

