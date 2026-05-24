# Research: sources/desktop/glib/glib/gasyncqueueprivate.h

Source group: `group-009829-b7246b664573`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/docs.c`
- **Purpose:** Documentation-only aggregation file for GLib macros/typedefs/APIs that don’t have a natural implementation file.
- **Important symbols/config:** Documents conversion macros (`GINT_TO_POINTER`, `GPOINTER_TO_SIZE`), endianness APIs/macros, checked arithmetic helpers, compiler/OS feature macros, cleanup helpers (`g_autoptr` family), deprecation/visibility annotations, and Windows compatibility macros.
- **Dependencies:** No runtime logic; this feeds API reference generation and developer guidance.
- **Integration role:** Acts as canonical semantics/spec for many low-level macros spread across headers.
- **Risks:** Misuse patterns are explicitly called out (pointer-int truncation, `alloca`-style DoS vectors, deprecated-API suppression misuse, compiler-specific macro portability).
- **Study notes:** Treat this as behavioral contract text; cross-check each documented macro with its header definition when debugging platform/compiler differences.

### `sources/desktop/glib/glib/galloca.h`
- **Purpose:** Portable wrapper layer around `alloca()` with GLib-style typed convenience macros.
- **Important symbols/config:** `g_alloca`, `g_alloca0`, `g_newa`, `g_newa0`; compiler/platform branches for GCC builtin, `<alloca.h>`, MSVC `_alloca`, AIX pragma.
- **Dependencies:** `gtypes.h`, `string.h`; compile-time feature macros (`GLIB_HAVE_ALLOCA_H`, `__GNUC__`, `_MSC_VER`, etc.).
- **Integration role:** Used by internals needing fast stack allocation across toolchains.
- **Risks:** Stack exhaustion, untrusted size input DoS, integer-overflow risk in `g_newa` multiplication, `g_alloca0(size)` evaluates `size` multiple times.
- **Study notes:** Prefer heap allocators for user-influenced sizes; if using these macros, sanitize counts and avoid side-effect expressions.

### `sources/desktop/glib/glib/garcbox.c`
- **Purpose:** Implements atomic reference-counted memory “boxes” (`g_atomic_rc_box_*`).
- **Important symbols/config:** `G_ARC_BOX` header-backpointer macro; alloc/dup/acquire/release/get_size APIs; debug magic validation (`G_BOX_MAGIC`); optional trace hooks.
- **Dependencies:** `grcboxprivate.h` (layout/allocation), `grefcount.h` (atomic refcount ops), `gmessages.h` (precondition checks), `g_free`, `memcpy`.
- **Integration role:** Shared ownership primitive for non-GObject data with thread-safe refcounting.
- **Risks:** Caller must pass valid box pointer (not arbitrary memory); `clear_func` runs at refcount zero and is not safe for weak-ref style cross-thread pointer nulling.
- **Study notes:** Memory payload sits after private header; `release_full()` frees backing allocation when counter hits zero.

### `sources/desktop/glib/glib/garray.c`
- **Purpose:** Core implementation for `GArray`, `GPtrArray`, and `GByteArray`.
- **Important symbols/config:** Internal structs `GRealArray`/`GRealPtrArray`; growth helpers `g_array_maybe_expand` / `g_ptr_array_maybe_expand`; stable sorting via `g_sort_array`; atomic `ref/unref`; ownership-transfer APIs (`*_new_take`, `*_steal`); null-termination modes.
- **Dependencies:** Memory (`gmem.h`, `gslice.h`), algorithms (`gqsort.h`), atomics/refcount (`grefcount.h`), utility/runtime guards (`gmessages.h`, `gutilsprivate.h`), plus standard `memcpy/memmove`.
- **Integration role:** Foundational container layer reused broadly in GLib/GIO/GTK ecosystems.
- **Risks:**  
  - Mutation APIs are not thread-safe (only refcount ops are).  
  - Clear/destroy callback semantics differ (`GArray` clear func clears element contents; `GPtrArray` free func frees pointed objects).  
  - Ownership-transfer APIs can leak/double-free if caller assumes old ownership model.  
  - Overflow guarded in many paths, but callers must still honor API contracts (`len`, `element_size` bounds).
- **Study notes:**  
  - Queue semantics: `g_ptr_array_remove_index_fast` breaks order for speed.  
  - `g_mem_gc_friendly` affects zeroing behavior and memory retention patterns.  
  - `GByteArray` is thin wrappers over `GArray` with `elt_size = 1`.

### `sources/desktop/glib/glib/garray.h`
- **Purpose:** Public declarations/macros for dynamic array families (`GArray`, `GPtrArray`, `GByteArray`).
- **Important symbols/config:** Type definitions, struct public fields, convenience macros (`g_array_index`, append/prepend/insert val), API availability markers (`GLIB_AVAILABLE_IN_*`), deprecated annotations.
- **Dependencies:** `gtypes.h` and GLib declaration macros.
- **Integration role:** Public ABI/API boundary consumed by applications and other GLib modules.
- **Risks:** Macros can hide type/pointer pitfalls (`g_array_index` unchecked access); version-gated APIs require compile/runtime compatibility awareness.
- **Study notes:** Header exposes only minimal struct fields publicly; most behavior is controlled by private/internal fields in `garray.c`.

### `sources/desktop/glib/glib/gasyncqueue.c`
- **Purpose:** Thread-safe asynchronous queue built on `GQueue` + `GMutex` + `GCond`.
- **Important symbols/config:** `GAsyncQueue` struct (mutex/cond/queue/waiters/refcount/item_free_func), locked vs unlocked API pairs, timed pop variants, sorted insertion/sort, remove/push-front helpers.
- **Dependencies:** `gqueue`, `gthread`, `gmain` timing (`g_get_monotonic_time`, `g_get_real_time`), atomics (`g_atomic_int_*`), deprecated `GTimeVal` support.
- **Integration role:** Producer-consumer primitive for cross-thread handoff in GLib-based systems.
- **Risks:**  
  - Must respect lock discipline (`*_unlocked` only while locked) or deadlock/UB.  
  - `g_async_queue_length()` is “items - waiting_threads”, not pure queue size.  
  - Destroy requires no waiting threads at final unref.  
  - Deprecated timed APIs mix realtime/monotonic conversion logic.
- **Study notes:** Queue pushes at head and pops at tail (FIFO behavior); sorted operations invert comparator to match internal ordering.

### `sources/desktop/glib/glib/gasyncqueue.h`
- **Purpose:** Public API surface for `GAsyncQueue`.
- **Important symbols/config:** Constructors, ref/unref, lock/unlock, push/pop variants, timeout/timed operations, sorting/removal APIs, deprecations (`ref_unlocked`, `unref_and_unlock`, `timed_pop*`).
- **Dependencies:** `glib/gthread.h`, GLib availability/deprecation macros.
- **Integration role:** External contract for thread-safe queue usage.
- **Risks:** Easy misuse of deprecated and unlocked APIs; null data forbidden for push APIs.
- **Study notes:** Use modern timeout APIs (`g_async_queue_timeout_pop*`) and atomic ref APIs instead of deprecated forms.

### `sources/desktop/glib/glib/gasyncqueueprivate.h`
- **Purpose:** Private header exposing internal helper `_g_async_queue_get_mutex()`.
- **Important symbols/config:** Single private accessor returning queue mutex pointer.
- **Dependencies:** Public `gasyncqueue.h`.
- **Integration role:** Allows trusted internal modules to integrate queue locking with other synchronization logic.
- **Risks:** Internal coupling to queue internals; not for public consumers.
- **Study notes:** Keep private API usage minimal to avoid lock-order complexity across subsystems.

### `sources/desktop/glib/glib/gatomic.c`
- **Purpose:** Lowest-level implementation of GLib atomic operations across platforms/backends.
- **Important symbols/config:** `G_ATOMIC_LOCK_FREE` branch selection; GCC lock-free path, Windows Interlocked path, pthread-mutex fallback; full API coverage for int/pointer get/set/CAS/exchange/add/bitwise ops; legacy `g_atomic_int_exchange_and_add`.
- **Dependencies:** `gatomic.h`, compiler intrinsics (`__sync*`, MSVC intrinsics), Windows APIs, or pthreads in fallback.
- **Integration role:** Core primitive used by refcounting, threading, allocators, and other low-level GLib internals.
- **Risks:**  
  - File must not call higher-level GLib code (explicit recursion hazard).  
  - Build-time/runtime backend mismatch is fatal (`#error` path).  
  - Fallback mutex atomics are process-local and not interoperable with foreign atomic APIs.
- **Study notes:** Several exported functions are wrappers around macro/intrinsic forms to preserve ABI and documentation; volatile qualifiers are historical and should not drive new API design.

