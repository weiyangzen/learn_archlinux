# Research: sources/base-system/shadow/lib/time/day_to_str.c

Source group: `group-004461-40f8c862cda1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/lib/time/day_to_str.c`

### Purpose
Translation unit that provides the out-of-line definition point for `day_to_str()` by using `extern inline` against the header implementation.

### Important symbols / configuration
- `extern inline void day_to_str(size_t size, char buf[size], long day);`
  - Pairs with the inline definition in the header.
- Includes:
  - `config.h`
  - `time/day_to_str.h`

### Dependencies
- Depends entirely on the header’s inline body and project build conventions for `inline`/`extern inline` semantics.

### Integration role
- Ensures linkable symbol availability when needed (depending on compiler/optimization/inlining behavior), while keeping logic centralized in the header.

### Risks
- `inline`/`extern inline` behavior is compiler- and standard-mode-sensitive; misconfiguration can cause duplicate-definition or missing-symbol issues.
- No standalone logic here, so correctness is fully coupled to header implementation discipline.

### Study notes
- Verify project-wide policy for inline functions in C (GNU89 vs C99 semantics, compiler flags).
- Check whether other time helpers follow the same “header inline + extern inline TU” pattern for consistency.

---

## `sources/base-system/shadow/lib/time/day_to_str.h`

### Purpose
Converts a “days since Unix epoch” value (`long day`) into a printable string, with explicit sentinel outputs for invalid/unrepresentable cases.

### Important symbols / configuration
- Macro:
  - `day_to_str_a(str, day)` uses `countof(str)` for fixed-size arrays.
- API:
  - `inline void day_to_str(size_t size, char buf[size], long day);`
- Behavior:
  - `day < 0` → `"never"`
  - overflow in `day * DAY` → `"future"`
  - `gmtime_r` failure → `"future"`
  - `strftime("%F")` failure (or buffer too small) → `"future"`

### Dependencies
- Project headers:
  - `defines.h` (likely provides `DAY`)
  - `sizeof.h` (`countof`)
  - `string/strcpy/strtcpy.h` (`strtcpy`)
- C/POSIX:
  - `<time.h>` (`time_t`, `struct tm`, `gmtime_r`, `strftime`)
- Compiler builtin:
  - `__builtin_mul_overflow`

### Integration role
- Low-level formatting utility for any code paths storing dates as day-count integers and needing stable textual output.
- Defensive fallback strings avoid hard failures and keep callers simple.

### Risks
- Semantic ambiguity of sentinel strings:
  - `"future"` conflates multiple failure modes (overflow, conversion failure, formatting failure).
- Uses UTC via `gmtime_r`; if consumers expect localtime semantics, output may differ from user expectations.
- Buffer-size handling relies on `strftime`; too-small buffers silently map to `"future"` rather than explicit truncation/error signaling.
- `long` day range + `DAY` scaling may vary by platform width/time_t limits.

### Study notes
- Confirm `DAY` definition and type to ensure intended arithmetic width.
- Locate call sites to validate whether `"never"`/`"future"` are user-facing or internal markers.
- Check whether i18n/localization is intentionally avoided (`"%F"` fixed ISO date format).

