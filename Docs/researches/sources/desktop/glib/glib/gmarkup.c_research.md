# Research: sources/desktop/glib/glib/gmarkup.c

Source group: `group-009838-f080b6fccb60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/gmarkup.c`

- **Purpose**
  - Implements GLib’s lightweight, XML-like streaming parser (`GMarkupParseContext`) plus escaping/formatting helpers.
  - Handles incremental input (`parse()` chunks + `end_parse()` finalization), callback dispatch, and parser error lifecycle.

- **Important symbols/config**
  - `GMarkupParseState`: explicit FSM states for BOM handling, tag/attr parsing, text, passthrough, and error.
  - `_GMarkupParseContext`: core mutable parser state (position tracking, tag stack, attr buffers, partial chunk, subparser stack, flags).
  - `g_markup_parse_context_parse()`: main state-machine loop.
  - `g_markup_parse_context_push()/pop()`: subparser redirection mechanism.
  - `g_markup_escape_text()`, `g_markup_printf_escaped()`, `g_markup_vprintf_escaped()`: output-side escaping utilities.
  - `g_markup_collect_attributes()`: varargs attribute extraction/validation utility.

- **Dependencies**
  - GLib core types/utilities: `GString`, `GSList`, `GError`, atomics, slice allocator, UTF-8 helpers, i18n (`_()`), thread-safe refcount ops.
  - Declared API surface in `gmarkup.h`.

- **Integration role**
  - Foundation parser used by higher-level GLib/GIO components needing simple markup parsing without full XML engine.
  - Callback-driven design makes it embeddable in domain-specific parsers; subparser stack supports nested protocol layers.

- **Risks / edge cases**
  - Not full XML; behavior intentionally limited.
  - Fatal parser state: once `STATE_ERROR`, context is unusable.
  - Subparser contract is strict; missed `pop()` after `push()` can leak user data (explicit critical warning path).
  - Hard limits: max ~1000 attributes per element (`add_attribute()`), and `g_markup_collect_attributes()` tracks up to 40 collected attrs due varargs/bitmask design.
  - Input normalization/unescape behavior differs between text and attributes (CR/LF/TAB handling), which can surprise callers.
  - `set_error()` computes `s_valid` but passes `s` to `set_error_literal()` in this snapshot; worth verifying intent/upstream state.

- **Study notes**
  - Read FSM transitions around `STATE_BETWEEN_ATTRIBUTES`, `STATE_INSIDE_TEXT`, and passthrough balancing to understand chunk-boundary correctness.
  - Follow memory reuse helpers (`spare_chunks`, `spare_list_nodes`) for allocation strategy.
  - Trace error propagation path: `set_error*()`/`propagate_error()` → `mark_error()` → parser `error` callback + subparser unwind.

---

## `sources/desktop/glib/glib/gmarkup.h`

- **Purpose**
  - Public API contract for GMarkup parsing and escaping.

- **Important symbols/config**
  - Error domain/types: `G_MARKUP_ERROR`, `GMarkupError`.
  - Parse behavior flags: `GMarkupParseFlags` (`TREAT_CDATA_AS_TEXT`, `PREFIX_ERROR_POSITION`, `IGNORE_QUALIFIED`, etc.).
  - Callback vtable: `struct _GMarkupParser` (`start_element`, `end_element`, `text`, `passthrough`, `error`).
  - Context lifecycle/API: create/ref/unref/free, parse/end_parse, element stack, location/offset/tag/attribute position queries.
  - Helpers: `g_markup_escape_text()`, printf-escaped variants, `g_markup_collect_attributes()` and `GMarkupCollectType`.

- **Dependencies**
  - `glib/gerror.h`, `glib/gslist.h`, varargs.
  - Version gating macros (`GLIB_AVAILABLE_IN_*`) for ABI/API stability.

- **Integration role**
  - Defines stable ABI used by consumers and by `gmarkup.c` implementation.
  - Documents semantic boundaries (not full XML; callback expectations; error setting responsibilities).

- **Risks / edge cases**
  - Parser callback implementations must set/report errors correctly; misuse affects parse termination semantics.
  - Namespace/qualified-name behavior depends on flags and may silently ignore content (`IGNORE_QUALIFIED`).

- **Study notes**
  - Cross-check flag docs with `gmarkup.c` behavior for CDATA and qualified-element handling.
  - Use availability annotations when targeting older GLib versions.

---

## `sources/desktop/glib/glib/gmem.c`

- **Purpose**
  - Implements GLib memory allocation wrappers, overflow-safe `_n` allocators, try/non-try APIs, aligned allocation APIs, and deprecated memory-vtable stubs.

- **Important symbols/config**
  - Core allocators: `g_malloc`, `g_malloc0`, `g_realloc`, `g_free`, `g_free_sized`.
  - Non-fatal variants: `g_try_malloc*`, `g_try_realloc*`.
  - Overflow-protected multipliers: `g_malloc_n`, `g_malloc0_n`, `g_realloc_n`, try variants (`g_size_checked_mul`).
  - Alignment APIs: `g_aligned_alloc`, `g_aligned_alloc0`, `g_aligned_free`, `g_aligned_free_sized`.
  - Deprecated hooks: `g_mem_set_vtable()`, `glib_mem_profiler_table`, `g_mem_profile()`.
  - Trace instrumentation via `TRACE(GLIB_MEM_...)`.

- **Dependencies**
  - libc allocators + platform-specific aligned alloc APIs (`posix_memalign`, `aligned_alloc`, `_aligned_malloc`, `memalign`) selected by configure macros.
  - GLib utilities/macros, tracing headers.

- **Integration role**
  - Base memory layer used throughout GLib and consumers via `gmem.h` macros (`g_new`, etc.).
  - Encodes GLib policy: “normal” alloc APIs abort on OOM (`g_error`), try APIs return `NULL`.

- **Risks / edge cases**
  - OOM in non-try APIs is process-fatal by design.
  - `g_free_sized`/`g_aligned_free_sized` require correct size/alignment; mismatch is caller error.
  - Aligned allocations must be freed with aligned-free APIs, not plain `g_free`.
  - Portability paths depend on build-time feature macros; behavior/perf vary by platform/libc.

- **Study notes**
  - Compare trace coverage between allocator functions if doing memory telemetry work.
  - Review aligned allocation rounding path (`aligned_alloc` requires size multiple of alignment).

---

## `sources/desktop/glib/glib/gmem.h`

- **Purpose**
  - Public declarations/macros for GLib allocation APIs and allocation convenience macros.

- **Important symbols/config**
  - Function declarations for all alloc/free APIs, aligned variants, and try variants.
  - Type-safe cleanup helpers:
    - `g_clear_pointer` (macro + function form; compiler-dependent implementation).
    - `g_steal_pointer` static inline + typed macro wrapper.
  - Allocation convenience macros:
    - `g_new`, `g_new0`, `g_renew`, `g_try_new*`.
    - Use compile-time optimization (`__builtin_constant_p`) to avoid `_n` calls when safe.
  - Optional `g_free` macro rewrite (when supported) to `g_free_sized` via `__builtin_object_size`.
  - Deprecated memory virtualization API (`GMemVTable`, `g_mem_set_vtable`, profiler table declarations).

- **Dependencies**
  - `gutils.h`, `glib-typeof.h`, compiler feature macros, GLib version limit macros.

- **Integration role**
  - Main include surface for memory usage across GLib ecosystem; wraps `gmem.c` with stronger type/overflow ergonomics.
  - Macro behavior can change with compiler/version/config, affecting generated code paths.

- **Risks / edge cases**
  - Macro-heavy API can hide subtle type/calling-convention issues if misused.
  - `g_clear_pointer` destroy callback must match expected calling convention.
  - Build/ABI feature macros alter behavior (`G_HAVE_FREE_SIZED`, GCC version, optimization flags).

- **Study notes**
  - When auditing allocations, inspect preprocessed output for `g_new`/`g_free` macro expansion on target toolchain.
  - Keep deprecated vtable/profiler interfaces out of new code paths.

