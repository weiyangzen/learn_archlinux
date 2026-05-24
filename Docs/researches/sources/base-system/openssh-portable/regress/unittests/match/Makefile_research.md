# Research: sources/base-system/openssh-portable/regress/unittests/match/Makefile

Source group: `group-004303-c73f2683d654`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/regress/unittests/match/Makefile`

**Purpose**
- Builds and runs the `match` unit-test executable (`test_match`) in OpenSSH regress infrastructure.

**Important symbols/configuration**
- `PROG=test_match`: output test binary name.
- `SRCS=tests.c`: local test driver.
- Additional `SRCS+=...`: pulls in production code from `usr.bin/ssh`-equivalent sources (`match.c`, `addrmatch.c`, `misc.c`, buffer/log/error/helpers, etc.) so tests exercise real matching logic.
- `REGRESS_TARGETS=run-regress-${PROG}`: registers the run target with regress framework.
- `run-regress-${PROG}` runs: `env ${TEST_ENV} ./${PROG} ${UNITTEST_ARGS}`.
- `.include <bsd.regress.mk>`: delegates compile/run wiring to BSD regress make rules.

**Dependencies**
- BSD make/regress system (`bsd.regress.mk`).
- Test runtime env vars: `TEST_ENV`, `UNITTEST_ARGS`.
- All listed OpenSSH source files must compile together in this unit-test context.

**Integration role**
- Serves as the build glue between generic regress harness and the matching-function test program.
- Ensures unit tests run against current in-tree implementations rather than mocks.

**Risks**
- Large linked source set increases coupling; unrelated changes in shared utility files can break this unit-test build.
- Behavior may depend on `TEST_ENV`/`UNITTEST_ARGS`; misconfigured CI environment can mask failures.

**Study notes**
- If failures appear, first map them to the linked production source (`match.c`, `addrmatch.c`) vs harness/util layers.
- Check `bsd.regress.mk` conventions for expected exit codes and test discovery.

---

## `sources/base-system/openssh-portable/regress/unittests/match/tests.c`

**Purpose**
- Defines unit regressions for OpenSSH matching APIs (pattern matching, pattern lists, address matching, denylist filtering).

**Important symbols/configuration**
- `tests(void)`: main test registration/execution function used by shared unittest harness.
- `benchmarks(void)`: stub; currently prints `"no benchmarks"`.
- Test harness macros from `../test_helper/test_helper.h`: `TEST_START`, `ASSERT_INT_EQ`, `ASSERT_STRING_EQ`, `TEST_DONE`.
- Local helper macro:
  - `CHECK_FILTER(string, filter, expected)` wraps `match_filter_denylist()` checks and frees returned heap string.
- APIs under test (from `match.h` and linked sources):
  - `match_pattern`
  - `match_pattern_list` (with lowercase flag behavior tested via third arg)
  - `addr_match_list`
  - `match_filter_denylist`

**Dependencies**
- C runtime headers (`stdio.h`, `stdlib.h`, `string.h`, etc.).
- OpenSSH matcher/address code linked via Makefile.
- Shared unittest framework in `regress/unittests/test_helper`.

**Integration role**
- Validates core matching semantics used by SSH config/auth logic, including wildcard behavior, negation precedence, CIDR handling, and list filtering output formatting.

**Risks**
- Multiple `/* XXX negated ... */` assertions are intentionally disabled, signaling known semantic edge cases or unresolved expected behavior.
- `addr_match_list` tests include invalid CIDR and `NULL` host cases; return code contract (`-2` parse/error, `-1` negated match, `0` no match, `1` match) is implied but not documented here.
- TODO block lists untested exported functions (`match_host_and_ip`, `match_user`, `match_list`, `addr_match_cidr_list`), leaving coverage gaps.
- No benchmark coverage; performance regressions in matching paths won’t be detected here.

**Study notes**
- Confirm exact return-value contracts in `match.c`/`addrmatch.c` before changing semantics; tests encode nuanced tri/quad-state outcomes.
- Disabled “negated” cases should be revisited when touching negation logic or list-order evaluation.
- Memory ownership for `match_filter_denylist()` is explicit here (caller frees), useful for auditing call sites.

