# Research: sources/base-system/shadow/lib/search/cmp/cmp.h

Source group: `group-004441-9ca436a974cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/search/cmp/cmp.c`
- **Purpose:** Translation unit that emits external definitions for the comparator inlines declared in `cmp.h`.
- **Important symbols/config:** `extern inline int cmp_int/...` declarations; includes `config.h` and `search/cmp/cmp.h`.
- **Dependencies:** Relies on header-provided inline bodies and compiler/linkage semantics for `inline`/`extern inline`.
- **Integration role:** Acts as the “anchor” object so comparator functions are available as linkable symbols when used across library/executable boundaries.
- **Risks:** `inline` linkage rules differ across dialects/compilers (GNU89 vs C99/C11 behavior), so build flags must match project expectations to avoid duplicate/missing symbol issues.
- **Study notes:** Verify where this object is compiled into the build and check project-wide `inline` policy in `config.h`/toolchain flags.

### `sources/base-system/shadow/lib/search/cmp/cmp.h`
- **Purpose:** Provides small generic integer comparators compatible with `bsearch(3)`, `lfind(3)`, and `qsort(3)`, plus a type-dispatch macro.
- **Important symbols/config:**  
  - `CMP(T)` macro using `_Generic((T){0}, ...)` to select `cmp_int`, `cmp_long`, `cmp_uint`, or `cmp_ulong`.  
  - Inline comparator functions: `cmp_int`, `cmp_long`, `cmp_uint`, `cmp_ulong`.
- **Dependencies:** Requires C11 `_Generic` support and project `config.h`; consumers must pass pointers to the exact expected scalar type.
- **Integration role:** Reusable comparator layer for search/sort helpers, reducing repeated comparator boilerplate and keeping call sites type-directed via `CMP(T)`.
- **Risks:**  
  - `CMP(T)` only handles four explicit integer types; unsupported types (e.g., `size_t`, `short`, signed/unsigned variants not listed) fail at compile time.  
  - Pointer type mismatch at call sites causes undefined behavior due to cast-and-dereference inside comparator.
- **Study notes:** Track all `CMP(...)` call sites and map actual key/element types; confirm no ABI-sensitive assumptions (e.g., `size_t` mapped implicitly to `unsigned long`) are being made.

