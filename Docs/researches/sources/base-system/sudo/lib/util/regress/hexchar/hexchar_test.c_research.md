# Research: sources/base-system/sudo/lib/util/regress/hexchar/hexchar_test.c

Source group: `group-008288-9f23bb33e5c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/lib/util/regress/hexchar/hexchar_test.c`

**Purpose**
- Regression test driver for `sudo_hexchar()`, validating 2-digit hex parsing across all byte values and a few invalid inputs.
- Ensures both lowercase and uppercase hex pairs decode correctly to `0..255`, and malformed inputs return `-1`.

**Important symbols / configuration**
- `struct hexchar_test { char hex[3]; int value; }`: table row for input/output expectations.
- `SUDO_ERROR_WRAP 0`: disables sudo error-wrapping behavior for this test build.
- `sudo_dso_public int main(...)`: exported `main` symbol style used in sudo sources.
- `initprogname()` / `getprogname()`: sudo utility APIs for consistent test logging.
- Test corpus size: `ntests = 256 + 256 + 3` (lowercase set, uppercase set, 3 invalid cases).

**Dependencies**
- Sudo headers: `<sudo_compat.h>`, `<sudo_util.h>` (for `sudo_hexchar`, `strlcpy`, program-name helpers).
- Standard C libs: `stdio.h`, `stdlib.h`, `string.h`.
- Build config include: `<config.h>`.

**Integration role**
- Part of sudo’s `lib/util/regress` tests; acts as a low-level correctness guard for hex decoding utility behavior.
- Exit code equals error count, making it CI/harness-friendly for pass/fail aggregation.

**Risks / limitations**
- No `calloc()` failure check before use.
- Invalid coverage is narrow (only empty/partial, non-hex alpha, signed-like string); does not probe whitespace, overlong strings, embedded NULs, or NULL pointer handling.
- Error output does not print the failing input string, reducing debugging detail.

**Study notes**
- Data generation uses nibble extraction (`(i & 0xf0) >> 4`, `i & 0x0f`) against explicit hex digit tables; this cleanly validates case-insensitive acceptance.
- `hex[3]` allows 2 chars + NUL; valid test rows rely on zero-initialization from `calloc`.
- Success summary is printed unconditionally when `ntests != 0`, with integer-percent success calculation.

