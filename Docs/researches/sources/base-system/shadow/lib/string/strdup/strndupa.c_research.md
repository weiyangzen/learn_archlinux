# Research: sources/base-system/shadow/lib/string/strdup/strndupa.c

Source group: `group-004458-cc80b2bf222e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/shadow/lib/string/strdup/memdup.c](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/lib/string/strdup/memdup.c)
- **Purpose:** Translation unit wrapper; currently only includes `config.h` and `memdup.h` with no emitted logic.
- **Important symbols/config:** None defined here; depends on build-wide `config.h`.
- **Dependencies:** `string/strdup/memdup.h`.
- **Integration role:** Likely present for build-system consistency (module/file parity) while behavior lives in header macros.
- **Risks:** Easy to assume runtime implementation exists here; it is header-only today.
- **Study notes:** Real behavior is in `memdup.h`.

## [sources/base-system/shadow/lib/string/strdup/memdup.h](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/lib/string/strdup/memdup.h)
- **Purpose:** Type-safe memory duplication macro for single objects.
- **Important symbols/config:**  
  - `memdup_T(p, T)` and helper `memdup_T_(p, T)`  
  - Uses GNU statement-expression style `({ ... })`.
- **Dependencies:** `alloc/malloc.h` (`malloc_T`), likely `typeas(...)` from shared config/type utilities, `stddef.h`.
- **Integration role:** Provides low-friction object copy allocation used by other code without handwritten `malloc+copy`.
- **Risks:**  
  - Shallow copy only (`*new_ = *p`), not deep duplication.  
  - `p == NULL` is UB (dereference).  
  - Compiler portability risk if non-GNU extensions are not supported.
- **Study notes:** Verify where `typeas` is defined and whether `malloc_T` has overflow/diagnostic behavior.

## [sources/base-system/shadow/lib/string/strdup/strdup.c](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/lib/string/strdup/strdup.c)
- **Purpose:** Stub translation unit for `strdup` helpers.
- **Important symbols/config:** No symbols implemented here.
- **Dependencies:** `string/strdup/strdup.h`.
- **Integration role:** Build-system anchor; interface behavior is macro-based in header.
- **Risks:** None direct; potential confusion due empty `.c`.
- **Study notes:** Check callers of `xstrdup` rather than this file for effective behavior.

## [sources/base-system/shadow/lib/string/strdup/strdup.h](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/lib/string/strdup/strdup.h)
- **Purpose:** Defines exit-on-allocation-failure string duplication helper.
- **Important symbols/config:** `xstrdup(s)  -> exit_if_null(strdup(s))`.
- **Dependencies:** libc `strdup` (`<string.h>`), project `exit_if_null.h`.
- **Integration role:** Centralizes fail-fast allocation policy for duplicated strings.
- **Risks:**  
  - If `s` is invalid/NULL, underlying `strdup` behavior is undefined or crash-prone.  
  - Macro form may hide control flow (program exits on failure).
- **Study notes:** Confirm `exit_if_null` semantics (logging, exit code, cleanup behavior).

## [sources/base-system/shadow/lib/string/strdup/strndup.c](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/lib/string/strdup/strndup.c)
- **Purpose:** Stub translation unit for bounded string-dup helpers.
- **Important symbols/config:** None defined in file.
- **Dependencies:** `string/strdup/strndup.h`.
- **Integration role:** Structural parity with other module components.
- **Risks:** None direct.
- **Study notes:** Actual utility macros are header-defined.

## [sources/base-system/shadow/lib/string/strdup/strndup.h](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/lib/string/strdup/strndup.h)
- **Purpose:** Helpers for duplicating fixed-size char arrays safely into heap strings.
- **Important symbols/config:**  
  - `strndup_a(s) -> strndup(s, countof(s))`  
  - `xstrndup_a(s) -> exit_if_null(strndup_a(s))`.
- **Dependencies:** libc `strndup`, `sizeof.h` (`countof`), `exit_if_null.h`.
- **Integration role:** Convenience for “array may not be NUL-terminated” sources.
- **Risks:**  
  - `countof` is only meaningful for arrays; passing pointer values can mis-size.  
  - Duplicates up to full array length, which may include non-text bytes if caller intent is unclear.
- **Study notes:** Validate `countof` macro safeguards against pointer misuse.

## [sources/base-system/shadow/lib/string/strdup/strndupa.c](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/lib/string/strdup/strndupa.c)
- **Purpose:** Stub translation unit for stack-based duplication helpers.
- **Important symbols/config:** No runtime symbols defined here.
- **Dependencies:** `string/strdup/strndupa.h`.
- **Integration role:** Module organization/build inclusion.
- **Risks:** None direct.
- **Study notes:** Behavior lives in macro definitions in header.

## [sources/base-system/shadow/lib/string/strdup/strndupa.h](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/lib/string/strdup/strndupa.h)
- **Purpose:** Stack-allocation variant for bounded string duplication.
- **Important symbols/config:**  
  - Fallback `strndupa(s, n)` if not provided by platform.  
  - `strndupa_a(s) -> strndupa(s, countof(s))`.
- **Dependencies:** `<alloca.h>`, `<string.h>`, `sizeof.h`.
- **Integration role:** Avoids heap allocation for temporary bounded copies.
- **Risks:**  
  - `alloca` uses stack: large `n` can exhaust stack.  
  - Lifetime is current stack frame only.  
  - Macro evaluates `n` more than once (`alloca(n+1)` and `strncat(..., n)`), so side-effect expressions are unsafe.
- **Study notes:** Prefer sanitized/small `n`; avoid passing expressions with side effects.

