# Research: sources/base-system/openssh-portable/regress/unittests/utf8/Makefile

Source group: `group-004311-bab56169321b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/regress/unittests/utf8/Makefile`

**Purpose**
- Defines and runs the UTF-8 unit test binary `test_utf8` within OpenSSH’s regress/unittest framework.

**Important symbols / configuration**
- `PROG=test_utf8`: output test executable name.
- `SRCS=tests.c` plus many shared OpenSSH sources (`utf8.c`, `misc.c`, `sshbuf*.c`, `log.c`, etc.): this unit test links real library/runtime code, not just a tiny isolated helper.
- `REGRESS_TARGETS=run-regress-${PROG}`: declares regress target.
- `run-regress-${PROG}` rule: executes with `env ${TEST_ENV} ./${PROG} ${UNITTEST_ARGS}`.
- `.include <bsd.regress.mk>`: relies on BSD/OpenBSD regress infrastructure for build/run conventions.

**Dependencies**
- Build-time dependency on BSD make + `bsd.regress.mk`.
- Source-level dependency on core OpenSSH utility layers (memory, logging, sshbuf, addr parsing, error mapping, cleanup/fatal handling), indicating `utf8.c` is tied into wider codebase conventions.

**Integration role**
- Acts as a bridge between OpenSSH core utility code and the unit test harness, ensuring UTF-8 formatting behavior is validated in a near-production linkage context.

**Risks**
- High coupling to many core source files can cause unrelated breakage in this unit when shared internals change.
- Portability risk outside BSD regress environment due to `.include <bsd.regress.mk>` and OpenBSD-style regress target flow.

**Study notes**
- To understand failures, inspect `utf8.c` first, then shared deps (`misc.c`, `xmalloc.c`, `ssherr*.c`) for behavior around escaping, errors, and buffer handling.

---

## FILE: `sources/base-system/openssh-portable/regress/unittests/utf8/tests.c`

**Purpose**
- Regression tests for UTF-8-aware `*mprintf()` behavior (specifically via `snmprintf`) across UTF-8 locale and `C` locale.

**Important symbols / behavior**
- `badarg()`: validates invalid multibyte input (`"\377"`) handling.
  - Expects `snmprintf` return `-1`, output buffer emptied (`""`), and width decremented to `0`.
- `one(...)`: parameterized test helper for many cases.
  - Builds test names with `utf8_`/`c_` prefix.
  - Uses sentinels:
    - `wantlen == -2` => expected length derived from `strlen(wants)`.
    - `wantwidth == -2` => width pointer passed as `NULL` (no width accounting expected).
- `tests()`:
  - Switches locale to `"en_US.UTF-8"` then `"C"` using `setlocale(LC_CTYPE, ...)`.
  - Exercises cases: empty/ascii/control chars (`\n`, `\r`, `\t`), ESC escaping, invalid UTF-8 byte sequences, truncation at buffer size, and width-limited rendering including multibyte sequences.
  - Distinguishes UTF-8 locale behavior vs C locale behavior for bytes like `\343\201\201`.
- `benchmarks()`: placeholder only (`"no benchmarks"`).

**Dependencies**
- Test harness macros from `../test_helper/test_helper.h` (`TEST_START`, `ASSERT_*`, `TEST_DONE`).
- API under test from `utf8.h` and linked implementation in `utf8.c`.
- C library locale behavior (`setlocale`, `LC_CTYPE`) directly affects expected outcomes.

**Integration role**
- Encodes contract-level expectations for `snmprintf` escaping, truncation, and width accounting, guarding behavior relied on by higher-level OpenSSH output/logging paths.

**Risks**
- Locale dependence: assumes `"en_US.UTF-8"` exists; missing locale can fail test setup.
- Behavior-sensitive assertions around return codes/width mutation may break with subtle implementation or libc changes.
- Small fixed buffer (`char buf[16]`) intentionally stresses truncation paths; changes to formatting semantics can shift expected strings/lengths.

**Study notes**
- Compare paired UTF-8 vs C-locale cases (`double_fit`, `double_spc`) to infer intended locale-specific fallback/escaping policy.
- `width` semantics are crucial: tests verify both output content and residual width value, so width side effects are part of API contract, not incidental.

