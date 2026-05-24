# Research: sources/base-system/shadow/lib/alloc/reallocf.h

Source group: `group-004434-8df024f5bec1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/lib/alloc/calloc.c`
- **Purpose**: Minimal translation unit for the `alloc/calloc` module; it just includes [`calloc.h`] and project config.
- **Important symbols/config**: No symbols defined here; behavior lives entirely in macros from the header.
- **Dependencies**: `config.h`, `alloc/calloc.h`.
- **Integration role**: Keeps module structure consistent with other alloc wrappers (separate `.c` + `.h` units), even though logic is header-only.
- **Risks**: Easy to misread as dead code; real behavior is macro-based in header.
- **Study notes**: Treat this file as a build/organization anchor, not implementation.

### FILE: `sources/base-system/shadow/lib/alloc/calloc.h`
- **Purpose**: Type-aware calloc convenience macros, plus exit-on-failure variant.
- **Important symbols/config**:
  - `calloc_T(n, T)`: allocates `n * sizeof(T)` and returns `T *`.
  - `xcalloc_T(n, T)`: wraps `calloc_T` with `exit_if_null(...)`.
  - Uses `typeas(T)` (from `sizeof.h`) to normalize type input.
- **Dependencies**: `<stdlib.h>` (`calloc`), `exit_if_null.h`, `sizeof.h`, `config.h`.
- **Integration role**: Provides safer/cleaner call sites in shadow codebase by centralizing typed allocation patterns.
- **Risks**:
  - Macro + GNU statement-expression style may reduce portability.
  - `xcalloc_T` exits process on allocation failure; not suitable for recoverable error paths.
- **Study notes**: Compare usage sites of `calloc_T` vs `xcalloc_T` to map fatal vs non-fatal memory policy.

### FILE: `sources/base-system/shadow/lib/alloc/malloc.c`
- **Purpose**: Out-of-line definition anchor for inline `mallocarray(...)`.
- **Important symbols/config**: `extern inline void *mallocarray(size_t nmemb, size_t size);`
- **Dependencies**: `alloc/malloc.h`, `<stddef.h>`, `config.h`.
- **Integration role**: Ensures one external symbol exists when inline semantics require it (compiler/linker mode dependent).
- **Risks**: Inline/extern-inline semantics differ across toolchains/standards; can cause duplicate/missing symbol issues if misconfigured.
- **Study notes**: Check project C standard and compiler flags to confirm expected inline linkage model.

### FILE: `sources/base-system/shadow/lib/alloc/malloc.h`
- **Purpose**: Typed malloc helpers and overflow-aware `mallocarray` wrapper.
- **Important symbols/config**:
  - `malloc_T(n, T)`, `xmalloc_T(n, T)`.
  - `mallocarray(nmemb, size)` implemented as `reallocarray(NULL, nmemb, size)`.
  - Attributes: `ATTR_ALLOC_SIZE(1,2)`, `ATTR_MALLOC(free)` for static analysis/optimization hints.
- **Dependencies**: `<stdlib.h>` (`reallocarray`), `attr.h`, `exit_if_null.h`, `sizeof.h`, `config.h`.
- **Integration role**: Standardizes array allocation through `reallocarray` to inherit overflow checking behavior and typed return convenience.
- **Risks**:
  - Relies on `reallocarray` availability or compatibility shim.
  - `xmalloc_T` aborts on OOM.
- **Study notes**: Verify where `reallocarray` is provided (libc vs compatibility layer via build config).

### FILE: `sources/base-system/shadow/lib/alloc/realloc.c`
- **Purpose**: Minimal translation unit for realloc helper macros.
- **Important symbols/config**: No direct symbols here; header contains macro logic.
- **Dependencies**: `config.h`, `alloc/realloc.h`.
- **Integration role**: Keeps module layout parallel to other alloc components.
- **Risks**: Similar to `calloc.c`, behavior is indirect and may be overlooked.
- **Study notes**: Focus analysis on `realloc.h`, not this file.

### FILE: `sources/base-system/shadow/lib/alloc/realloc.h`
- **Purpose**: Type-safe realloc helpers with array-aware sizing and exit-on-failure variant.
- **Important symbols/config**:
  - `realloc_T(p, n, T)` + `_Generic(p, T *: (void)0)` compile-time pointer-type check.
  - `reallocarray_(p, n, size)` maps zero `n`/`size` to `1` via GNU `?:` shorthand.
  - `xrealloc_T(...)` wraps with `exit_if_null`.
- **Dependencies**: `<stdlib.h>` (`reallocarray`), `exit_if_null.h`, `sizeof.h`, `config.h`.
- **Integration role**: Enforces typed realloc usage and avoids ambiguous zero-size realloc behavior.
- **Risks**:
  - GNU extensions (`({ ... })`, `?:`) and C11 `_Generic` affect portability.
  - Coercing zero to one changes semantics vs code expecting free-on-zero behavior.
  - `xrealloc_T` exits process on failure.
- **Study notes**: Audit callers that pass `n==0` to ensure this intentional semantic normalization is acceptable.

### FILE: `sources/base-system/shadow/lib/alloc/reallocf.c`
- **Purpose**: Out-of-line definition anchor for inline `reallocarrayf(...)`.
- **Important symbols/config**: `extern inline void *reallocarrayf(void *p, size_t nmemb, size_t size);`
- **Dependencies**: `alloc/reallocf.h`, `<stddef.h>`, `config.h`.
- **Integration role**: Supports linker-visible symbol emission for inline function depending on compilation model.
- **Risks**: Same inline linkage portability concerns as `malloc.c`.
- **Study notes**: Keep paired with header semantics when reasoning about final binary symbols.

### FILE: `sources/base-system/shadow/lib/alloc/reallocf.h`
- **Purpose**: Realloc helpers that free original pointer on allocation failure (`reallocf` behavior), with typed wrappers.
- **Important symbols/config**:
  - `reallocf_T(p, n, T)` with `_Generic` pointer-type check.
  - `reallocarrayf_(...)` zero-to-one normalization.
  - `reallocarrayf(...)`: calls `reallocarray`; on `NULL`, calls `free(p)`.
  - Attributes: `ATTR_ALLOC_SIZE(2,3)`, `ATTR_MALLOC(free)`.
- **Dependencies**: `<stdlib.h>` (`reallocarray`, `free`), `<stddef.h>`, `attr.h`, `sizeof.h`, `config.h`.
- **Integration role**: Offers a one-call failure-cleanup pattern, reducing leak risk in resize paths.
- **Risks**:
  - On failure, original pointer is freed; callers must not attempt fallback using old buffer.
  - Same portability concerns: GNU/C11 features and `reallocarray` availability.
  - Zero-to-one conversion may hide intentional zero-size logic.
- **Study notes**: Distinguish call sites that need classic `realloc` semantics from those that explicitly want free-on-failure ownership transfer.

