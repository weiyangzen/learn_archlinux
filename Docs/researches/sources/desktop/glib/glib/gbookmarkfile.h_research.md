# Research: sources/desktop/glib/glib/gbookmarkfile.h

Source group: `group-009830-9f0a0f14bde4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/gatomic.h`
- **Purpose:** Public atomic API plus compiler/arch-specific macro fast paths for integer and pointer atomics.
- **Important symbols/config:** `g_atomic_int_*`, `g_atomic_pointer_*`; feature gates `G_ATOMIC_LOCK_FREE`, `__GCC_HAVE_SYNC_COMPARE_AND_SWAP_4`, `__ATOMIC_SEQ_CST`, `_GLIB_GCC_HAVE_SYNC_SWAP`; versioned additions (`*_full`, `*_exchange` in 2.74).
- **Dependencies:** `gtypes.h`, `glib-typeof.h`, GCC/Clang atomic builtins (`__atomic_*` preferred, `__sync_*` fallback), GLib assertion/type macros.
- **Integration role:** Core low-level concurrency primitive used by refcounting, locks, and thread-safe state updates across GLib.
- **Risks:** Heavy macro indirection (debuggability), historical `volatile` API surface, strict type/size assumptions, fallback semantics depend on compiler barriers and may be fragile on unusual toolchains.
- **Study notes:** `*_compare_and_exchange_full()` returns previous value via `preval`; fallback branch emulates seq-cst behavior explicitly with barriers.

## `sources/desktop/glib/glib/gbacktrace.c`
- **Purpose:** Debug-on-error helpers: interactive query (`g_on_error_query`) and stack trace capture (`g_on_error_stack_trace`).
- **Important symbols/config:** `glib_on_error_halt` global; `DEBUGGER` (`lldb` on Apple, else `gdb`); `HAVE_STACK_TRACE`; Unix `fork/exec/select/waitpid` path; Windows `MessageBoxW`/`G_BREAKPOINT`/`g_abort`.
- **Dependencies:** GLib utilities (`g_get_prgname`, `_g_fprintf`, `g_abort`), Unix process/signal/pipe APIs, Windows debugger APIs.
- **Integration role:** Diagnostics path used from logging/error handlers during development and crash triage.
- **Risks:** Not fully thread-safe (explicitly noted), busy-wait halt loop, signal-handler shared flag (`stack_trace_done`) is minimalistic, debugger invocation may fail or block in restricted environments.
- **Study notes:** Child debugger output is filtered to likely frame lines (`#` for gdb, `*`/line heuristic for lldb).

## `sources/desktop/glib/glib/gbacktrace.h`
- **Purpose:** Public declarations for error-query/stack-trace helpers and portable `G_BREAKPOINT()`.
- **Important symbols/config:** `g_on_error_query`, `g_on_error_stack_trace`, architecture/compiler-specific `G_BREAKPOINT()` macro.
- **Dependencies:** `gtypes.h`, `signal.h`; platform/compiler preprocessor branches.
- **Integration role:** Header contract for runtime debugging entry points used by GLib and consumers.
- **Risks:** Breakpoint behavior varies by target (inline asm, `__debugbreak`, `__builtin_trap`, or `SIGTRAP`).

## `sources/desktop/glib/glib/gbase64.c`
- **Purpose:** Base64 encode/decode implementation (streaming and one-shot APIs).
- **Important symbols/config:** `g_base64_encode_step/close`, `g_base64_decode_step`, convenience wrappers `g_base64_encode/decode/decode_inplace`; lookup tables `base64_alphabet`, `mime_base64_rank`.
- **Dependencies:** GLib alloc/assert/guard macros (`g_return_*`, `g_malloc`, `g_malloc0`, `g_assert`), libc `strlen`.
- **Integration role:** Shared utility for binary↔text transport in higher-level GLib/GIO components.
- **Risks:** Decoder is permissive (ignores non-base64 chars), line-break mode uses `\n` only (not CRLF), in-place decode requires nontrivial input length (`input_length > 1` check).
- **Study notes:** Streaming state uses `state` and `save`; negative decode state encodes padding context.

## `sources/desktop/glib/glib/gbase64.h`
- **Purpose:** Public API surface for Base64 routines.
- **Important symbols/config:** Streaming and one-shot encode/decode prototypes; `G_GNUC_MALLOC` annotations on allocating functions.
- **Dependencies:** `gtypes.h`.
- **Integration role:** Stable header consumed by callers needing chunked or full-message Base64 processing.
- **Risks:** Caller must size output buffers correctly for `*_step()` APIs.

## `sources/desktop/glib/glib/gbitlock.c`
- **Purpose:** Bit-level lock primitives over `gint`/pointer values with futex-backed waiting and wakeups.
- **Important symbols/config:** `g_bit_lock*`, `g_pointer_bit_lock*`; futex path (`HAVE_FUTEX`/`HAVE_FUTEX_TIME64`) vs mutex/cond emulation; contention hash `g_bit_lock_contended[11]`; optional x86 `USE_ASM_GOTO`.
- **Dependencies:** `gatomic`, `gthread`, `gthreadprivate` (`g_futex_simple`), `GSList`, `GMutex/GCond`, endian/size assumptions.
- **Integration role:** Very low-level synchronization used where embedding lock bits inside existing words/pointers is valuable.
- **Risks:** Unsupported locking of multiple bits in same word can deadlock; only low 32 bits supported for pointer locks; spurious wakeups/fairness unspecified; object-lifetime hazards after unlock are explicitly warned.
- **Study notes:** Big-endian 64-bit needs address adjustment for futex integer view (`g_futex_int_address`); unlock-and-set APIs combine state update with lock release atomically.

## `sources/desktop/glib/glib/gbitlock.h`
- **Purpose:** Public declarations/macros for bit locks and pointer-bit locks.
- **Important symbols/config:** APIs for lock/trylock/unlock and newer `*_and_get`/`*_unlock_and_set`; GNUC wrapper macros enforce pointer-sized argument checks.
- **Dependencies:** `gtypes.h`, GLib availability/version macros.
- **Integration role:** Header layer exposing lock-bit primitives used by internals and advanced consumers.
- **Risks:** API retains historical `volatile` qualifiers; misuse with wrong storage width is UB despite macro checks on GNU compilers.

## `sources/desktop/glib/glib/gbookmarkfile.c`
- **Purpose:** Full implementation of `GBookmarkFile` (XBEL/desktop-bookmark parse, mutate, serialize, file I/O).
- **Important symbols/config:** Core structs `BookmarkItem`, `BookmarkMetadata`, `BookmarkAppInfo`, `GBookmarkFile`; parser state machine (`ParserState`, GMarkup callbacks); XBEL and freedesktop namespace constants.
- **Dependencies:** Broad GLib stack: `GMarkup`, `GDateTime`, `GHashTable`, `GList`, file utils, shell quoting, URI conversion, i18n error messages.
- **Integration role:** GLib’s bookmark persistence subsystem for desktop apps, including metadata (mime/groups/apps/private/icon) and timestamp management.
- **Risks:** Namespace handling is intentionally approximate (commented non-conformant XML-NS behavior); items without registered applications are skipped on dump (easy data-loss surprise); legacy `atoi/atol` parsing is weak; list/hash dual-index must stay consistent.
- **Study notes:** `g_bookmark_file_add_item()` auto-fills `added/modified/visited`; app exec strings are stored quoted and expanded on read (`%u/%f` support).

## `sources/desktop/glib/glib/gbookmarkfile.h`
- **Purpose:** Public API/type docs for bookmark files and error domain.
- **Important symbols/config:** `GBookmarkFileError` enum + `G_BOOKMARK_FILE_ERROR`; full CRUD/load/save/query API; deprecations from `time_t` APIs to `GDateTime` APIs (2.66+).
- **Dependencies:** `gdatetime.h`, `gerror.h`, `time.h`.
- **Integration role:** Stable contract for apps persisting desktop bookmarks with metadata.
- **Risks:** API semantics require at least one registered application per bookmark for serialization to include it; mixed deprecated/new time APIs can cause migration pitfalls.

## `sources/desktop/glib/glib/gbsearcharray.h`
- **Purpose:** Header-only binary-searchable dynamic array utility.
- **Important symbols/config:** `GBSearchConfig`, `GBSearchArray`, flags `G_BSEARCH_ARRAY_ALIGN_POWER2`/`AUTO_SHRINK`, inline ops for create/lookup/insert/replace/remove.
- **Dependencies:** `glib.h`, `string.h`; GLib alloc/assert/macros.
- **Integration role:** Lightweight sorted-array container optimized for lookup/ordered insertion without external .c linkage.
- **Risks:** Not thread-safe; realloc invalidates pointers; large-size math uses `guint` (overflow risk at very large scales); correctness depends on strict comparator consistency.
- **Study notes:** `lookup_fuzzy` supports exact, sibling, and insertion-position semantics via `sibling_or_after` mode.

## `sources/desktop/glib/glib/gbytes.c`
- **Purpose:** Immutable refcounted byte-sequence type (`GBytes`) implementation.
- **Important symbols/config:** Constructors (`new`, `new_take`, `new_static`, `new_with_free_func`, `new_from_bytes`), ref/unref, hash/equal/compare, zero-copy transfer (`unref_to_data/array`), bounds-safe region access (`g_bytes_get_region`).
- **Dependencies:** `gatomic` refcount helpers, `garray` (`GByteArray`), `gmem`, `grefcount`, libc `memcmp/memcpy`.
- **Integration role:** Core ownership/immutability primitive used across GLib/GIO for safe shared byte buffers.
- **Risks:** Zero-copy steal only works for specific ownership shapes (`free_func == g_free`, `user_data == data`, unique ref); consumers may assume mutable/aligned storage incorrectly; `g_bytes_unref_to_array` length narrowing concerns are documented.
- **Study notes:** Small payload optimization via `GBytesInline` reduces allocations; `new_from_bytes` flattens nested slices by referencing original base bytes.

## `sources/desktop/glib/glib/gbytes.h`
- **Purpose:** Public API declarations for `GBytes`.
- **Important symbols/config:** Constructor/ownership APIs, comparison/hash utilities, and `g_bytes_get_region` (since 2.70).
- **Dependencies:** `gtypes.h`, `garray.h`.
- **Integration role:** Header contract for immutable byte buffers used in collections, I/O APIs, and message framing.
- **Risks:** Caller must respect immutability and ownership-transfer annotations (`take`, `unref_to_*`).

