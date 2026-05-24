# Research: sources/base-system/openssh-portable/regress/unittests/conversion/Makefile

Source group: `group-004299-cfce1273a40b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/regress/unittests/conversion/Makefile`

### Purpose
Builds and runs the `test_conversion` unit test binary for OpenSSH conversion-related regressions.

### Important symbols / configuration
- `PROG=test_conversion`: test executable name.
- `SRCS=tests.c`: test entry file.
- Additional `SRCS+=...`: pulls core OpenSSH utility/sshbuf/log/error/address code used by the tested functions.
- `REGRESS_TARGETS=run-regress-${PROG}`: registers this test in the regress framework.
- `run-regress-${PROG}` target: runs binary with `TEST_ENV` and `UNITTEST_ARGS`.
- `.include <bsd.regress.mk>`: integrates with OpenBSD regress infrastructure.

### Dependencies
- OpenBSD `bsd.regress.mk` test harness.
- Shared source files from `usr.bin/ssh` (buffer, crypto buffer get/put, misc helpers, memory, logging, error mapping, address matching).
- Environment variables: `TEST_ENV`, `UNITTEST_ARGS`.

### Integration role
Acts as the glue between this unit test (`tests.c`) and reusable OpenSSH core utility code, ensuring conversion tests execute in the same support-code context as production components.

### Risks
- Broad source inclusion can hide tight coupling; refactors in shared utility files may break this test build unexpectedly.
- Behavior can vary if `TEST_ENV` / `UNITTEST_ARGS` are inconsistent across runners.
- Makefile assumes OpenBSD-style build system availability.

### Study notes
- Good place to map which non-test modules conversion logic depends on.
- For portability analysis, compare this unit-test Makefile with non-OpenBSD build/test paths.

---

## FILE: `sources/base-system/openssh-portable/regress/unittests/conversion/tests.c`

### Purpose
Defines regression tests for time-string conversion (`convtime`) semantics, especially parsing and overflow/invalid input handling.

### Important symbols / configuration
- `tests(void)`: main test body invoked by shared unit-test framework.
- `benchmarks(void)`: required benchmark hook; currently placeholder (`"no benchmarks"`).
- Test macros from helper framework:
  - `TEST_START(...)`, `ASSERT_INT_EQ(...)`, `TEST_DONE()`.
- `convtime(...)` (from `misc.h`): function under test.
- Uses `INT_MAX` boundary construction via `snprintf`.

### Dependencies
- `../test_helper/test_helper.h`: test harness API/macros.
- `misc.h`: exposes `convtime`.
- Standard C headers for types, formatting, limits-sensitive checks.

### Integration role
Provides focused behavioral contract checks for one conversion utility used elsewhere in OpenSSH; validates accepted formats (`s/m/h/d/w` combinations), rejects negatives, and protects integer bounds.

### Risks
- Coverage is narrow to `convtime`; no cross-function conversion interactions tested.
- Relies on `-1` as failure sentinel, so ambiguity would exist if valid domain ever expanded to include negative values.
- Overflow coverage is strong for representative cases but not exhaustive for all mixed-unit edge combinations.

### Study notes
- Expected accepted examples: `"90m"`, `"1h30m"`, `"2d"`, `"1w"`.
- Explicitly verifies:
  - negative inputs rejected,
  - exact `INT_MAX` accepted,
  - `INT_MAX+1` and multiplier-driven overflow rejected.
- If auditing parser hardening, extend from this file with malformed token-order and whitespace tests.

