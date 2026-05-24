# Research: sources/base-system/glibc/stdio-common/tfformat.c

Source group: `group-002590-5d6f33b4518f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/stdio-common/tfformat.c`

**Purpose**
- Regression test for `sprintf`/`sscanf` floating-point formatting behavior in glibc (`stdio-common`).
- Verifies many format-flag/precision/width combinations across `%f/%e/%E/%g/%G/%a/%A`-style cases, including rounding edge cases, signed zero, NaN/Inf, and very large/small exponents.
- Also checks round-trip stability path: `double -> "%.999g" string -> sscanf("%lg") -> double`.

**Important Symbols / Configuration**
- `sprint_double_type`: test case tuple (`line`, `value`, `result`, `format_string`).
- `sprint_doubles[]`: massive golden dataset; each entry anchors expected output.
- `required_precision = 13`: global tolerance control used by `matches`.
- `matches(char *result, const char *desired)`: exact char compare until enough digits seen; after `required_precision` digits, allows numeric tail differences digit-by-digit.
- `#ifndef __PCCNECV70__`: excludes a subset of cases for that toolchain/target.
- Sentinel terminator `{0}` marks end of test array.

**Dependencies**
- Standard headers: `<math.h>`, `<stdio.h>`.
- Runtime/library functions: `sprintf`, `sscanf`, `printf`, `isnan`.
- Macros/constants: `NAN`, `INFINITY`, `__LINE__`.

**Integration Role**
- Acts as a libc conformance/regression test in glibc’s test suite for float formatting/parsing paths.
- Guards behavior across formatting flags (`+`, space, `#`, `0`, `-`), field widths, precision extremes, and special values.
- Helps detect unintended behavior changes in core stdio float conversion code.

**Risks / Caveats**
- `matches` is intentionally permissive after 13 digits; this can hide low-significance formatting differences.
- Uses `sprintf`/`sscanf` without bounds checks in logic (buffer is large enough here, but pattern is inherently unsafe outside controlled tests).
- Round-trip equality check uses direct `double` comparison (`dptr->value != d`) except NaN handling; sensitive to parser/formatter implementation changes.
- Large hardcoded corpus is maintenance-heavy and hard to audit manually.

**Study Notes**
- Good file to study libc float-format corner cases: alternate form (`#`), exponent normalization, rounding boundaries, and signed zero behavior.
- NaN/Inf expectations include sign/uppercase variants (`%f` vs `%F`) and width-padding interactions.
- The final “special test” (`1 / 2^49`, checked with `"%.100g"`) targets high-precision decimal conversion correctness.

