# Research: sources/base-system/shadow/lib/search/l/lsearch.h

Source group: `group-004442-568f860dac65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/search/l/lfind.c`
- **Purpose**: Out-of-line definition anchor for `lfind_()` declared `inline` in the header, ensuring linkage/emission works across translation units/toolchains.
- **Important symbols/config**:
  - `extern inline void *lfind_(...)` (GNU/C inline model pattern).
  - Includes `config.h` and `search/l/lfind.h`.
- **Dependencies**:
  - Header implementation in `lfind.h`.
  - `stddef.h` for `size_t`.
- **Integration role**: Complements header-only inline wrapper so callers can use `lfind_` without duplicate/undefined symbol issues depending on compiler inline semantics.
- **Risks**:
  - Inline linkage behavior differs across compilers/standards (`extern inline` pitfalls).
  - Correct behavior depends on consistent compile flags/`config.h` feature settings.
- **Study notes**: Review project-wide inline policy (GNU89 vs C99 inline semantics) to confirm this pattern is intentional and portable enough for supported toolchains.

### `sources/base-system/shadow/lib/search/l/lfind.h`
- **Purpose**: Type-safer wrapper layer around libc `lfind(3)` plus convenience macros.
- **Important symbols/config**:
  - `lfind_T`, `lfind_T_`: typed macro wrappers using `_Generic` checks.
  - `LFIND(T, ...)`: auto-comparator variant via `CMP(T)`.
  - `inline void *lfind_(...)`: wraps libc `lfind()` by converting `n` value to required `&n` pointer form.
  - Uses `typeas(T)` and `sizeof(T)` abstraction.
- **Dependencies**:
  - `<search.h>` for `lfind`.
  - `search/cmp/cmp.h` for `CMP(T)`.
  - `sizeof.h` for `typeas`.
  - `config.h`, `<stddef.h>`.
- **Integration role**: Provides safer and cleaner call sites for linear search in shadow code, reducing manual `sizeof`/comparator boilerplate and some type mismatches.
- **Risks**:
  - `_Generic` and `typeof` are compiler-feature dependent (non-portable to strict non-GNU compilers).
  - Returns `(T *)` even if array is `const T *` (constness drop at macro boundary).
  - Wrapper passes a local copy of `n`; fine for `lfind` (read-only count) but not reusable for APIs that mutate count.
- **Study notes**: Compare with `lsearch` wrapper style to understand consistency in mutability and const-correctness guarantees across the search helpers.

### `sources/base-system/shadow/lib/search/l/lsearch.c`
- **Purpose**: Translation unit that includes `lsearch.h`; likely present to force/centralize compilation unit for macro/header-based API and keep module symmetry with `lfind.c`.
- **Important symbols/config**: No symbols defined directly in shown snippet.
- **Dependencies**:
  - `config.h`
  - `search/l/lsearch.h`
- **Integration role**: Minimal stub module; may be used for build-system grouping or future out-of-line additions.
- **Risks**:
  - If intentionally empty, low runtime risk; potential maintenance confusion if developers expect concrete code here.
- **Study notes**: Check build files to see whether this TU is required for consistency or only conventional scaffolding.

### `sources/base-system/shadow/lib/search/l/lsearch.h`
- **Purpose**: Type-safer macro front-end for libc `lsearch(3)` (search-or-insert in linear table).
- **Important symbols/config**:
  - `lsearch_T`, `lsearch_T_`: macro wrapper with `_Generic` checks.
  - `LSEARCH(T, ...)`: convenience form injecting `CMP(T)`.
  - Enforces `a` as `T *` (mutable array), consistent with insert semantics.
- **Dependencies**:
  - `<search.h>` for `lsearch`.
  - `search/cmp/cmp.h` for comparator macro.
  - `sizeof.h` for `typeas`.
  - `config.h`.
- **Integration role**: Standardizes call pattern for mutable linear table operations, reducing repetitive size/comparator wiring and improving type intent at call sites.
- **Risks**:
  - Macro does not return the `lsearch` result pointer (wrapper is `do { ... } while (0)`), so callers cannot directly capture inserted/found element through this API.
  - Uses GNU extensions (`typeof` via comparator typing and `_Generic`), so portability is constrained.
  - Caller must pass correct `size_t *n` (since raw `lsearch` is called); misuse can corrupt bounds/count handling.
- **Study notes**: Verify whether lack of return value is deliberate API design (side-effect-only use) or a potential ergonomics/bug risk versus `lsearch(3)` expectations.

