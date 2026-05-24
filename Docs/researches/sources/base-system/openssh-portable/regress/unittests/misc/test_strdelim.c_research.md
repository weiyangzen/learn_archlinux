# Research: sources/base-system/openssh-portable/regress/unittests/misc/test_strdelim.c

Source group: `group-004304-a07691001287`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/regress/unittests/misc/Makefile`
- **Purpose:** Builds and runs `test_misc`, the misc-unit-test binary for OpenSSH portable regress.
- **Important symbols/config:** `PROG=test_misc`; `SRCS` aggregates local test files plus production sources from ssh/sshd trees; `REGRESS_TARGETS=run-regress-${PROG}`; runner uses `env ${TEST_ENV} ./${PROG} ${UNITTEST_ARGS}`.
- **Dependencies:** OpenBSD-style regress infra via `.include <bsd.regress.mk>`; links directly against misc/log/addr/sshbuf/etc implementation units.
- **Integration role:** This file is the wiring layer ensuring tests execute against real library code, not mocks.
- **Risks:** Source list is manual; missing/extra units can silently skew test fidelity. Environment-driven args can alter behavior across runners.
- **Study notes:** The explicit inclusion of `misc.c` and parser helpers explains why these tests validate tokenization, time parsing, and formatting behavior end-to-end.

### `sources/base-system/openssh-portable/regress/unittests/misc/test_argv.c`
- **Purpose:** Regression tests for argv tokenization and cleanup helpers (`argv_split`, `argv_free`).
- **Important symbols/config:** `RESET_ARGV()` macro centralizes free/reset; `argv_split(..., comments_flag)` exercised with `0/1`.
- **Dependencies:** `misc.h` APIs; `test_helper` assertion macros.
- **Integration role:** Protects shell-like parsing semantics used by config/option parsing paths.
- **Risks:** No test for `argv_assemble` (explicit `XXX`), so round-trip behavior is uncovered.
- **Study notes:** Coverage is strong on quoting, escaping, whitespace, and comment handling edge cases.

### `sources/base-system/openssh-portable/regress/unittests/misc/test_convtime.c`
- **Purpose:** Validates textual time parsing (`convtime`, `convtime_double`) and absolute timestamp parsing (`parse_absolute_time`).
- **Important symbols/config:** Boundary checks around `INT_MAX`; error signaling via `-1` or negative double; format errors checked against `SSH_ERR_INVALID_FORMAT`.
- **Dependencies:** `misc.h`, `ssherr.h`, std integer/time formatting.
- **Integration role:** Guards timeout/expiry parsing used by user-facing options and internal scheduling.
- **Risks:** Local-time parsing cases are intentionally weak (commented DST/TZ ambiguity); UTC-suffixed paths are strongly checked.
- **Study notes:** Good numeric/format negative tests (rejects `inf`, `nan`, exponent, fractional non-second units).

### `sources/base-system/openssh-portable/regress/unittests/misc/test_expand.c`
- **Purpose:** Tests string expansion utilities: env-var expansion, percent-token substitution, and combined expansion.
- **Important symbols/config:** `ASSERT_DOLLAR_EQ`; explicit `parseerr` checks distinguish syntax errors vs missing vars; temporary quiet logging around expected failures.
- **Dependencies:** `setenv/unsetenv`, `log_init`, `dollar_expand`, `percent_expand`, `percent_dollar_expand`.
- **Integration role:** Validates substitution mechanisms used in config/path templating.
- **Risks:** Depends on process environment state; tests set only a small variable set (`FOO`, `BAR`, missing `BAZ`).
- **Study notes:** Error-model contract is important: missing variable returns `NULL` with `parseerr=0`, malformed template sets `parseerr=1`.

### `sources/base-system/openssh-portable/regress/unittests/misc/test_hpdelim.c`
- **Purpose:** Exercises host/port delimiter parsing via `hpdelim`.
- **Important symbols/config:** `START_STRING`/`DONE_STRING` allocate mutable input; tests host-only, `:port`, `host:port`, bracketed IPv6, malformed bracket case.
- **Dependencies:** `misc.h` parser, `xmalloc.h` for `xstrdup`.
- **Integration role:** Protects split logic likely used by hostspec parsing and connection setup.
- **Risks:** Narrow error coverage (only missing `]` explicitly); no broader malformed-port validation here.
- **Study notes:** Behavior is incremental: first `hpdelim` returns host token, second returns port token.

### `sources/base-system/openssh-portable/regress/unittests/misc/test_misc.c`
- **Purpose:** Broad unit coverage for miscellaneous helpers (string trimming, prefix checks, arglist ops, formatting, casing, path checks, list helpers).
- **Important symbols/config:** Subtests (`test_chop`, `test_rtrim`, `test_strprefix`, `test_fmt_timeframe`, `test_arglist`, etc.); `arglist` lifecycle and realloc behavior validated.
- **Dependencies:** `misc.h` core helpers; `xmalloc.h`; `test_helper`.
- **Integration role:** Acts as catch-all regression shield for utility functions heavily reused across OpenSSH.
- **Risks:** Mostly deterministic functional checks; limited adversarial/memory-failure scenarios.
- **Study notes:** `fmt_timeframe` format thresholds (seconds/days/weeks) and `freeargs(NULL)` safety contract are explicitly documented by tests.

### `sources/base-system/openssh-portable/regress/unittests/misc/test_parse.c`
- **Purpose:** Verifies parsing of `user@host:path` forms and SSH URI parsing.
- **Important symbols/config:** `parse_user_host_path`, `parse_uri("ssh", ...)`; checks user/host/path extraction and numeric port.
- **Dependencies:** `misc.h` parse routines.
- **Integration role:** Confirms canonical source/target spec parsing used in SSH/SCP-style address handling.
- **Risks:** Minimal negative-case coverage in this file; focus is happy-path for IPv4/IPv6/bracket variants.
- **Study notes:** Includes behavior for empty path after colon mapping to `"."`.

### `sources/base-system/openssh-portable/regress/unittests/misc/test_ptimeout.c`
- **Purpose:** Tests poll timeout helper abstraction (`ptimeout_*`).
- **Important symbols/config:** `ptimeout_init`, deadline setters in sec/ms/monotime, getters for `ms` and `timespec*`.
- **Dependencies:** `misc.h` timeout helpers, `monotime()`, `poll.h`, `time.h`.
- **Integration role:** Ensures timeout normalization for `poll/ppoll` call sites.
- **Risks:** Monotime assertions are range-based, so still sensitive to unusual runtime timing/skew environments.
- **Study notes:** Confirms “earliest deadline wins” behavior and past deadlines clamp to zero.

### `sources/base-system/openssh-portable/regress/unittests/misc/test_strdelim.c`
- **Purpose:** Regression tests for token delimiter functions `strdelim` and `strdelimw`.
- **Important symbols/config:** Extensive tokenization scenarios: whitespace, `=`, quotes, bad quotes; multiple inline `XXX` comments documenting questionable legacy semantics.
- **Dependencies:** `misc.h`, `xmalloc.h`, `test_helper`.
- **Integration role:** Preserves parser compatibility for config-style key/value and word splitting.
- **Risks:** Tests intentionally codify arguably undesirable behavior (`""` token instead of `NULL`, odd quote handling), potentially freezing quirks.
- **Study notes:** Valuable file for understanding historical parser contracts vs ideal behavior; `XXX` notes mark potential refactor hazards.

### `sources/base-system/openssh-portable/regress/unittests/misc/test_xextendf.c`
- **Purpose:** Validates incremental string builder `xextendf`.
- **Important symbols/config:** Cases for NULL/empty base string, separator variants (NULL/empty/literal), formatted append, multi-append accumulation.
- **Dependencies:** `misc.h` (`xextendf`), `xmalloc.h`, test assertions.
- **Integration role:** Guards dynamic formatting used where compound strings are assembled progressively.
- **Risks:** No explicit stress/large-input or allocation-failure behavior checks.
- **Study notes:** Clarifies separator rule: separator inserted only when existing string is non-empty and separator is non-NULL/non-empty.

### `sources/base-system/openssh-portable/regress/unittests/misc/tests.c`
- **Purpose:** Central test dispatcher for this unit-test binary.
- **Important symbols/config:** `tests()` calls each module test in sequence; `benchmarks()` placeholder prints `"no benchmarks"`.
- **Dependencies:** All test function declarations from sibling files; linked by Makefile.
- **Integration role:** Entry-point glue used by shared `test_helper` harness to execute the misc test suite.
- **Risks:** Sequence is fixed and stateful side effects could leak across tests (e.g., env/log level), though individual tests mostly self-reset.
- **Study notes:** Useful quick index of suite scope: parse, time, expand, argv, delimiter, timeout, extendf, and generic misc helpers.

