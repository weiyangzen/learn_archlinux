# Research: sources/base-system/glibc/include/programs/xasprintf.h

Source group: `group-002338-c11ee45caa44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/include/programs/xasprintf.h`

**Purpose**
- Declares a program-helper `xasprintf` wrapper for formatted string allocation with OOM checking semantics (per file header comment).

**Important symbols / configuration**
- `char *xasprintf (const char *format, ...)`
- Attributes:
  - `__format__ (__printf__, 1, 2)`: compile-time printf-style format checking.
  - `__warn_unused_result__`: warns if returned allocated string is ignored.
- Include guard: `_XASPRINTF_H`.

**Dependencies**
- No direct includes in this header; relies on compiler support for GNU attributes and prior visibility of attribute macros/keywords as used in glibc build context.

**Integration role**
- Shared declaration for glibc “program modules” tooling/utilities that need safe dynamic formatting and consistent OOM handling behavior.
- Pairs conceptually with `xmalloc`-style APIs to centralize fatal-on-allocation-failure policy.

**Risks / cautions**
- Returned pointer ownership implies caller must free it; header does not express deallocator attribute here.
- Variadic formatting still carries runtime mismatch risk if format checking is bypassed (e.g., non-literal or cast misuse).

**Study notes**
- Implementation is elsewhere; to confirm exact failure behavior (abort/exit/error path), inspect corresponding `.c` definition.
- `__warn_unused_result__` indicates call sites should not drop return value silently.

---

## FILE: `sources/base-system/glibc/include/programs/xmalloc.h`

**Purpose**
- Declares memory-allocation wrappers (`xmalloc`, `xcalloc`, `xrealloc`, `xstrdup`) for program modules, with non-NULL/failure-contract annotations.

**Important symbols / configuration**
- `xmalloc(size_t n)`: malloc-like, annotated non-null return.
- `xcalloc(size_t n, size_t s)`: calloc-like, annotated non-null return.
- `xrealloc(void *o, size_t n)`: realloc-like wrapper.
- `xstrdup(const char *)`: strdup-like, annotated non-null return.
- Attribute set communicates allocation semantics to compiler/static analysis:
  - `__attribute_malloc__`
  - `__attribute_alloc_size__`
  - `__attr_dealloc_free`
  - `__returns_nonnull` (except `xrealloc`, notably not marked nonnull here)
- Include guard: `_XMALLOC_H`.

**Dependencies**
- Includes:
  - `<sys/cdefs.h>` for glibc attribute macros.
  - `<stddef.h>` for `size_t`.

**Integration role**
- Core utility header for internal program code to avoid repetitive NULL checks and standardize allocation behavior/contracts.
- Enables optimization and diagnostics through rich function attributes across call sites.

**Risks / cautions**
- Behavioral contract depends on implementation: wrappers likely terminate on OOM; callers must understand this non-recoverable pattern.
- `xrealloc` lacking `__returns_nonnull` suggests special-case semantics may exist; callers should verify implementation before assuming infallible return.
- Allocation/deallocation expectations are tied to `free`; mixing allocators would be unsafe.

**Study notes**
- Good entry point for tracing glibc tooling memory policy.
- Follow-up: inspect implementation files to verify exact error handling and any size-overflow protections.

