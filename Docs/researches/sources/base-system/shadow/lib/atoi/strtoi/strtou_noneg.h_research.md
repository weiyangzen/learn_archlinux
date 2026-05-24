# Research: sources/base-system/shadow/lib/atoi/strtoi/strtou_noneg.h

Source group: `group-004436-90711cdcdeb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/lib/atoi/strtoi/strtoi.c`
- **Purpose:** Emits an external definition for `strtoi_` (which is implemented inline in the header) so linkage works across translation units.
- **Important symbols/config:** `extern inline intmax_t strtoi_(...)`; includes `config.h` and `atoi/strtoi/strtoi.h`.
- **Dependencies:** Relies on header-provided inline body and C99/C11 inline semantics chosen by project/compiler flags.
- **Integration role:** Part of a header+stub pattern: fast inline use in callers, plus one emitted definition for non-inlined calls.
- **Risks:** Inline linkage behavior can differ by compiler mode if project flags are inconsistent.
- **Study notes:** Verify how `config.h` controls inline semantics globally.

## `sources/base-system/shadow/lib/atoi/strtoi/strtoi.h`
- **Purpose:** Defines bounded signed integer parsing helper `strtoi_` with explicit status reporting.
- **Important symbols/config:**  
  - `strtoi_(const char *s, char **endp, int base, intmax_t min, intmax_t max, int *status)`  
  - Status codes used: `EINVAL`, `ECANCELED`, `ERANGE`, `ENOTSUP`, `0`  
  - Clamps return value to `[min, max]` via `MAX/MIN`.
- **Dependencies:** `strtoimax`, `errno`, `sys/param.h` (`MAX/MIN`), `attr.h` annotations, `config.h`.
- **Integration role:** Central parser utility for strict numeric fields: requires full-string consumption (`**endp == '\0'`) for success.
- **Risks:**  
  - Returns clamped value even on error; callers must check `status`.  
  - Uses `ENOTSUP` for trailing characters (nonstandard semantic choice).  
  - Base validation rejects invalid base with synthesized fallback return.
- **Study notes:** Good API design for “parse + range-check + syntax-check” in one call while preserving caller `errno`.

## `sources/base-system/shadow/lib/atoi/strtoi/strtou.c`
- **Purpose:** Emits an external definition for inline `strtou_`.
- **Important symbols/config:** `extern inline uintmax_t strtou_(...)`; includes matching header.
- **Dependencies:** Same inline/linkage model as `strtoi.c`.
- **Integration role:** Completes unsigned parser linkage support.
- **Risks:** Same compiler-inline semantic sensitivity as other `extern inline` stubs.
- **Study notes:** Pattern parity with signed variant suggests deliberate library-wide convention.

## `sources/base-system/shadow/lib/atoi/strtoi/strtou.h`
- **Purpose:** Defines bounded unsigned integer parser `strtou_` with strict status reporting.
- **Important symbols/config:**  
  - `strtou_(..., uintmax_t min, uintmax_t max, int *status)`  
  - Same status scheme as signed version.  
  - Invalid base returns `MAX(min, 0)`.
- **Dependencies:** `strtoumax`, `errno`, `MAX/MIN`, attribute macros.
- **Integration role:** Unsigned counterpart to `strtoi_`; enforces full consumption and range bounds.
- **Risks:**  
  - Clamped return on failures requires strict `status` checks.  
  - `strtoumax` behavior with signed text can be subtle; wrapper partially addresses negatives elsewhere (`strtou_noneg`).
- **Study notes:** API symmetry with `strtoi_` simplifies caller patterns.

## `sources/base-system/shadow/lib/atoi/strtoi/strtou_noneg.c`
- **Purpose:** Emits external definition for inline `strtou_noneg`.
- **Important symbols/config:** `extern inline uintmax_t strtou_noneg(...)`.
- **Dependencies:** Depends on header logic and same inline/linkage convention.
- **Integration role:** Linkage anchor for “unsigned, reject negatives” helper.
- **Risks:** Same `extern inline` portability concerns.
- **Study notes:** Exists to keep wrapper logic inline-friendly but still link-safe.

## `sources/base-system/shadow/lib/atoi/strtoi/strtou_noneg.h`
- **Purpose:** Adds a precheck to reject negative numeric text before unsigned conversion.
- **Important symbols/config:**  
  - `strtou_noneg(...)`  
  - Calls `strtoi_(s, ..., 0, 1, status)`; if return is `0` and status is `ERANGE`, treats as negative/out-of-small-range and returns `min`; otherwise delegates to `strtou_`.
- **Dependencies:** `strtoi_`, `strtou_`, `errno` constants, attribute macros.
- **Integration role:** Defensive adapter for callers that need unsigned parsing without accepting negative representations.
- **Risks:**  
  - Negative-detection is heuristic via tiny signed-range probe; behavior depends on `strtoi_` status semantics.  
  - `*endp`/`status` may reflect probe parse state before final parse path.
- **Study notes:** Clever reuse of existing parser/status logic instead of manually scanning for `'-'`; verify edge cases like whitespace/sign prefixes in tests.

