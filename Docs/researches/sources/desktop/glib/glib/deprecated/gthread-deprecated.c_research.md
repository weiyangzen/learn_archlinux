# Research: sources/desktop/glib/glib/deprecated/gthread-deprecated.c

Source group: `group-009856-911a2c4efae0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/deprecated/gallocator.c`
- **Purpose:** Legacy compatibility shim for deprecated `GAllocator`/`GMemChunk` APIs; mostly redirects allocation to slice allocator.
- **Important symbols/configuration:** `struct _GMemChunk { guint alloc_size; }`; `g_mem_chunk_new/alloc/alloc0/free/destroy`; many no-op stubs (`g_mem_chunk_clean`, `g_list_push_allocator`, etc.); `g_allocator_new()` returns sentinel `(void*)1`.
- **Dependencies:** `gallocator.h`, `glib/gmessages.h` (`g_return_*`), `glib/gslice.h`.
- **Integration role:** Preserves ABI/API for old callers while internally relying on modern `g_slice_*`.
- **Risks:** Sentinel allocator and no-op functions can mask logic bugs in legacy callers expecting real allocator behavior; deprecation warnings intentionally suppressed.
- **Study notes:** Treat this as compatibility-only behavior, not a real allocator implementation.

## `sources/desktop/glib/glib/deprecated/gallocator.h`
- **Purpose:** Public deprecated declarations/macros for old chunk allocator API.
- **Important symbols/configuration:** `G_ALLOC_*` constants; convenience macros (`g_chunk_new`, `g_mem_chunk_create`); opaque `GAllocator`/`GMemChunk`; all functions marked `GLIB_DEPRECATED`.
- **Dependencies:** `glib/gtypes.h`; include guard forces inclusion via `<glib.h>`.
- **Integration role:** Header-side ABI continuity for codebases built against historical GLib APIs.
- **Risks:** Macros hide that backend semantics are now simplified/stubbed.
- **Study notes:** Mapping to modern replacements is mostly `g_slice`/normal allocation, not custom prealloc pools.

## `sources/desktop/glib/glib/deprecated/gcache.c`
- **Purpose:** Deprecated reference-counted object cache keyed by user-defined keys.
- **Important symbols/configuration:** `GCache`, internal `GCacheNode{value,ref_count}`; dual hash tables (`key_table`, `value_table`); API `g_cache_new/insert/remove/*_foreach/destroy`.
- **Dependencies:** `gcache.h`, `gslice.h`, `ghash.h`, `gtestutils.h`.
- **Integration role:** Old shared-resource cache abstraction; now superseded by `GHashTable` patterns.
- **Risks:** `g_cache_destroy()` does not free contained keys/values; callback ordering in `g_cache_key_foreach()` differs from typical expectations; `g_cache_value_foreach()` exposes internal nodes and is deprecated for that reason.
- **Study notes:** Removal path hinges on refcount reaching zero, then both tables + user destroy funcs fire.

## `sources/desktop/glib/glib/deprecated/gcache.h`
- **Purpose:** Deprecated cache API declarations and callback typedefs.
- **Important symbols/configuration:** `GCache` typedef deprecated in favor of `GHashTable`; `GCacheNewFunc`, `GCacheDupFunc`, `GCacheDestroyFunc`; exported cache operations.
- **Dependencies:** `glib/glist.h`; direct-include guard.
- **Integration role:** Keeps old source compatible while steering users toward hash tables.
- **Risks:** Typedef names can imply symmetric key/value semantics, but usage is subtle (notably `GCacheDupFunc` docs clarify key usage).
- **Study notes:** `G_GNUC_BEGIN_IGNORE_DEPRECATIONS` wraps declarations to keep internal build noise low.

## `sources/desktop/glib/glib/deprecated/gcompletion.c`
- **Purpose:** Deprecated string/data completion engine (prefix matching with optional cached narrowing).
- **Important symbols/configuration:** `GCompletion` state (`items`, `cache`, `prefix`, `func`, `strncmp_func`); main APIs `g_completion_add/remove/clear/complete/complete_utf8/set_compare/free`; helper `completion_check_cache`.
- **Dependencies:** `gcompletion.h`, list/string/messaging/UTF-8 helpers (`glist`, `gstrfuncs`, `gunicode`, etc.), libc `strncmp/strlen/strncpy`.
- **Integration role:** Legacy shell-like completion helper; can operate on raw strings or user objects via extractor callback.
- **Risks:** Cache invalidation is manual and partial; matching compares bytes (customizable) and may mis-handle locale/collation expectations; API returns internal lists (`transfer none`) that must not be mutated.
- **Study notes:** `g_completion_complete_utf8()` post-filters to avoid returning partial UTF-8 characters in `new_prefix`.

## `sources/desktop/glib/glib/deprecated/gcompletion.h`
- **Purpose:** Public deprecated interface for completion subsystem.
- **Important symbols/configuration:** Exposes full `struct _GCompletion` layout (non-opaque), callback types, and deprecated function prototypes.
- **Dependencies:** `glib/glist.h`; include guard requiring `<glib.h>`.
- **Integration role:** ABI-stable header for old completion users.
- **Risks:** Public struct invites direct field mutation, increasing fragility across implementations.
- **Study notes:** Deprecation is “rarely used API,” not an immediate removal; code can still compile with warnings.

## `sources/desktop/glib/glib/deprecated/gmain.h`
- **Purpose:** Deprecated macro aliases from old `g_main_*` names to modern `g_main_loop_*` / `g_main_context_*`.
- **Important symbols/configuration:** `g_main_new/run/quit/destroy/is_running/iteration/pending/set_poll_func` macros, each with deprecation macro annotations.
- **Dependencies:** Includes `<glib/gmain.h>`.
- **Integration role:** Source compatibility bridge for pre-2.2 naming.
- **Risks:** Macro indirection can obscure actual API in diagnostics and docs.
- **Study notes:** No runtime logic here; purely compile-time remapping.

## `sources/desktop/glib/glib/deprecated/grel.c`
- **Purpose:** Deprecated relation/table abstraction with indexed tuple lookup (effectively limited to 2-field tuples).
- **Important symbols/configuration:** `GRelation` internals (`all_tuples`, per-field index tables, `count`); `GRealTuples`; tuple hash/equality only implemented for `fields==2`; APIs for insert/select/delete/count/exists/index/print.
- **Dependencies:** `grel.h`, `ghash`, `gslice`, `gstring`, varargs, memory/string utilities.
- **Integration role:** Historical mini-relational container with optional per-field hash indices.
- **Risks:** Hard runtime restriction to 2 fields (`g_return`/`g_error` paths); pointer-identity comparison semantics can surprise users; indexed deletion has complex cross-table maintenance and leaves TODO about pruning empty hash tables.
- **Study notes:** `g_relation_index()` must be called before inserts; without index, select/delete/count on that field fail via guards.

## `sources/desktop/glib/glib/deprecated/grel.h`
- **Purpose:** Deprecated public declarations for relation/tuples API.
- **Important symbols/configuration:** Opaque `GRelation`; partially public `GTuples { guint len; }`; varargs insert/exists signatures; deprecated markers on all APIs.
- **Dependencies:** `glib/gtypes.h`; include guard policy.
- **Integration role:** Legacy ABI surface for older “relation” users.
- **Risks:** Public `GTuples.len` but hidden storage model means misuse risk if consumers assume contiguous struct layout.
- **Study notes:** Return/access pattern is `g_relation_select()` -> `g_tuples_index()` -> `g_tuples_destroy()`.

## `sources/desktop/glib/glib/deprecated/gthread-deprecated.c`
- **Purpose:** Compatibility implementation for pre-2.32 thread APIs (`GStaticMutex`, `GStaticRecMutex`, `GStaticRWLock`, `GStaticPrivate`, old constructors, etc.).
- **Important symbols/configuration:** Global legacy vars (`g_thread_use_default_impl`, `g_thread_functions_for_glib_use`, `g_threads_got_initialized`, `g_thread_gettime`); wrapper creators (`g_thread_create[_full]`); static lock/private machinery; old alloc/free wrappers (`g_mutex_new/free`, `g_cond_new/free`); `g_cond_timed_wait()` conversion to monotonic deadline.
- **Dependencies:** core thread/main/private internals (`gthread.h`, `gthreadprivate.h`, `deprecated/gthread.h`), locking macros (`G_LOCK_DEFINE_STATIC`), `gslice`, `garray`, `gutils`.
- **Integration role:** Preserves ABI and behavior expectations of old multithreading APIs while internally routing to modern primitives.
- **Risks:** Subtle lifetime/ownership semantics (e.g., `GStaticPrivate` index reuse, deferred cleanup); mixed old/new mutex representations increase complexity; several APIs intentionally no-op/ignored parameters (`priority`, `bound`), which can hide caller assumptions.
- **Study notes:** File combines real synchronization logic (RW lock and static-private state) with many thin wrappers; not merely aliases.

## `sources/desktop/glib/glib/deprecated/gthread.h`
- **Purpose:** Deprecated public thread header exposing old types/macros/functions.
- **Important symbols/configuration:** Legacy `GThreadPriority`, `GThreadFunctions`, `GStaticMutex/RecMutex/RWLock/Private`, `G_STATIC_*_INIT` macros, `g_thread_supported()` macro fixed to `1`, old constructors and thread creation APIs.
- **Dependencies:** includes modern `<glib/gthread.h>` plus `pthread.h` on non-Windows for ABI fields.
- **Integration role:** Maintains compile-time/source compatibility for old threading model and static sync objects.
- **Risks:** ABI-compat placeholder fields (`unused`, pthread members) are non-portable implementation details; deprecated macros may encourage continued use of legacy synchronization patterns.
- **Study notes:** Header shows migration targets directly via `GLIB_DEPRECATED_IN_2_32_FOR(...)`, useful for systematic refactoring.

