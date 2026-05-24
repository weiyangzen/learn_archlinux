# Research: sources/base-system/shadow/lib/string/ctype/strisascii/strisprint.c

Source group: `group-004451-da8a30ec687a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/string/ctype/strisascii/strisdigit.c`

- **Purpose**: Out-of-line definition unit for `strisdigit()` via `extern inline`, complementing the inline header implementation.
- **Important symbols/config**:
  - Includes `config.h` (project-wide feature/config macros).
  - Declares `extern inline bool strisdigit(const char *s);` to emit/link a non-inline definition depending on compiler model.
- **Dependencies**:
  - Header `string/ctype/strisascii/strisdigit.h`.
  - `<stdbool.h>`.
- **Integration role**: Supports the project’s inline-library pattern so callers can inline in headers while still having a linkable symbol when needed.
- **Risks**:
  - `extern inline` semantics vary across C standards/compiler flags; mismatch can cause duplicate/missing symbol issues.
- **Study notes**:
  - Review build flags (`-std=gnu*`, inline semantics) when diagnosing link behavior around these helpers.

---

### `sources/base-system/shadow/lib/string/ctype/strisascii/strisdigit.h`

- **Purpose**: Implements `strisdigit()` to validate that a whole string is non-empty and composed only of ASCII digits (`0-9`).
- **Important symbols/config**:
  - `inline bool strisdigit(const char *s);`
  - Logic:
    - Rejects empty string: `if (streq(s, "")) return false;`
    - Uses `stpspn(s, "0123456789")` and checks remainder is empty (`streq(..., "")`).
- **Dependencies**:
  - `config.h`, `<stdbool.h>`.
  - Internal helpers:
    - `string/strcmp/streq.h` (`streq`)
    - `string/strspn/stpspn.h` (`stpspn`)
- **Integration role**: Part of a string-ctype utility family providing whole-string predicates (stronger than per-char `isdigit(3)` use).
- **Risks**:
  - No NULL guard; passing `NULL` is undefined/crash-prone.
  - Explicitly treats empty string as false (important semantic choice for callers).
  - Digit set is fixed ASCII, not locale/unicode-aware.
- **Study notes**:
  - Compare with sibling predicates (`strisprint`, etc.) for consistent empty-string policy.
  - Understand `stpspn` contract (returns pointer to first non-matching char).

---

### `sources/base-system/shadow/lib/string/ctype/strisascii/strisprint.c`

- **Purpose**: Out-of-line definition unit for `strisprint()` using the same `extern inline` linkage pattern.
- **Important symbols/config**:
  - Includes `config.h`.
  - `extern inline bool strisprint(const char *s);`
- **Dependencies**:
  - Header `string/ctype/strisascii/strisprint.h`.
  - `<stdbool.h>`.
- **Integration role**: Ensures a linkable symbol exists alongside header inlining.
- **Risks**:
  - Same compiler/standard sensitivity of `extern inline` as other units in this pattern.
- **Study notes**:
  - Treat this as mechanical linkage scaffolding; core behavior is in the header.

---

### `sources/base-system/shadow/lib/string/ctype/strisascii/strisprint.h`

- **Purpose**: Implements `strisprint()` to require a non-empty string where every byte is printable per `isprint(3)`.
- **Important symbols/config**:
  - `inline bool strisprint(const char *s);`
  - Rejects empty string (`streq(s, "")`).
  - Iterates until `streq(s, "")`, checks each byte:
    - `unsigned char c = *s;`
    - `if (!isprint(c)) return false;`
  - Returns true only if all chars pass.
- **Dependencies**:
  - `config.h`, `<ctype.h>`, `<stdbool.h>`.
  - Internal `string/strcmp/streq.h`.
- **Integration role**: Provides whole-string printable validation; useful for sanitization/format checks in higher-level account/system utilities.
- **Risks**:
  - No NULL check.
  - `isprint` is locale-dependent; behavior may vary by runtime locale even though path suggests “ASCII” grouping.
  - Empty string considered invalid by design.
- **Study notes**:
  - Casting to `unsigned char` before `isprint` is correct and avoids UB for negative `char`.
  - The loop’s `streq(s, "")` termination is functionally equivalent to `*s != '\0'` but depends on `streq` efficiency/inlining.

