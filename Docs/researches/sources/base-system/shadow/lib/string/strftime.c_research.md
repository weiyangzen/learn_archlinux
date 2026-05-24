# Research: sources/base-system/shadow/lib/string/strftime.c

Source group: `group-004449-223bc7437813`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/string/README`

- **Purpose**: Project-wide policy and taxonomy for `lib/string` APIs in shadow; defines preferred wrappers/macros and banned/discouraged libc string calls.
- **Important symbols/configuration**:
  - Safety conventions: uppercase wrapper macros, `*_a()` array-bound wrappers using `countof()`.
  - `x*()` wrappers: fail-fast (exit on error), explicitly discouraged for library code.
  - `strn*()` usage restricted to `[[gnu::nonstring]]`-style fixed buffers (not normal C strings), mostly `utmp(5)` fields.
  - Replacement guidance: `streq` over `strcmp`, `strcaseeq` over `strcasecmp`, `stprintf/seprintf` over `snprintf`, `strtcpy/stpecpy` over `strlcpy/strlcat`, `aprintf` over `asprintf`, etc.
- **Dependencies**: Depends conceptually on local utility headers/APIs (`countof`, wrapper families under `lib/string/*`) and standard libc/time/string primitives.
- **Integration role**: Acts as the contract for contributors and reviewers; drives consistent secure-string patterns across base-system code.
- **Risks**:
  - Some listed APIs are marked unimplemented/to-be-removed; callers must verify availability before adoption.
  - Heavy macro use can obscure debugging/type behavior if misapplied.
  - Some wrappers (e.g., statement-expression style elsewhere) may rely on compiler extensions.
- **Study notes**:
  - Treat this as normative style guidance, not just documentation.
  - Cross-check real header availability for any “Unimplemented” entries before refactors.

---

### `sources/base-system/shadow/lib/string/strerrno.c`

- **Purpose**: Minimal translation unit for `strerrno` component.
- **Important symbols/configuration**: Includes `config.h` and `string/strerrno.h`; no functions or data defined.
- **Dependencies**: Build/system configuration via `config.h`; API surface effectively comes from header macro.
- **Integration role**: Keeps module presence in build layout; may be placeholder for future non-macro implementation.
- **Risks**:
  - Empty `.c` files can be intentional but may confuse maintainers if no comment explains why.
- **Study notes**:
  - Verify build scripts/Makefiles to confirm why this TU exists (packaging, unity builds, symbol grouping, etc.).

---

### `sources/base-system/shadow/lib/string/strerrno.h`

- **Purpose**: Provides `strerrno()` convenience macro to stringify current `errno`.
- **Important symbols/configuration**:
  - Include guard: `SHADOW_INCLUDE_LIB_STRING_STRERRNO_H_`.
  - Macro: `#define strerrno() ({(const char *){strerror(errno)};})`
    - Uses GNU statement-expression (`({ ... })`), not standard C.
    - Reads global/thread-local `errno` at call time.
- **Dependencies**: `config.h`, `<errno.h>`, `<string.h>` (`strerror`).
- **Integration role**: Standardizes `errno` string retrieval callsites and improves readability (`strerrno()` vs repeated `strerror(errno)`).
- **Risks**:
  - Portability risk on non-GNU compilers due to statement-expression extension.
  - `strerror()` storage/thread behavior is libc-dependent; pointer lifetime/reentrancy concerns can exist in some environments.
  - Macro form may evaluate in contexts where function semantics were expected.
- **Study notes**:
  - Confirm project’s compiler baseline (likely GCC/Clang with GNU extensions).
  - Check whether `strerror_r` is preferred in multi-thread-sensitive paths.

---

### `sources/base-system/shadow/lib/string/strftime.c`

- **Purpose**: Minimal translation unit for `strftime` helper wrapper.
- **Important symbols/configuration**: Includes `config.h` and local `"strftime.h"`; no function bodies.
- **Dependencies**: Module-level dependency on header-defined macro.
- **Integration role**: Likely build/organization placeholder matching module naming conventions.
- **Risks**:
  - Same maintainability ambiguity as other empty module files.
- **Study notes**:
  - Inspect build references to determine if this TU is required for consistency or future extension.

---

### `sources/base-system/shadow/lib/string/strftime.h`

- **Purpose**: Adds `strftime_a()` macro wrapper for safer array-sized `strftime` calls.
- **Important symbols/configuration**:
  - Include guard: `SHADOW_INCLUDE_LIB_STRFTIME_H_`.
  - Macro: `#define strftime_a(dst, fmt, tm)  strftime(dst, countof(dst), fmt, tm)`
  - Relies on `countof()` from `"sizeof.h"` to avoid manual size arguments.
- **Dependencies**: `config.h`, `<time.h>`, local `"sizeof.h"` (for `countof`).
- **Integration role**: Enforces bounds-aware call pattern and reduces caller mistakes when `dst` is a real array.
- **Risks**:
  - If `dst` is a pointer (not array), `countof(dst)` may misbehave or fail depending on macro design.
  - Still relies on caller checking `strftime` return value (`0` for truncation/failure).
- **Study notes**:
  - Review `countof` implementation to confirm compile-time diagnostics for pointer misuse.
  - Track whether project code consistently handles zero return from `strftime_a()`.

