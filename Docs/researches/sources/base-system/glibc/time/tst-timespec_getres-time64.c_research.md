# Research: sources/base-system/glibc/time/tst-timespec_getres-time64.c

Source group: `group-003271-29e027d4eb06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/time/tst-strftime3.c`
- **Purpose:** Large data-driven round-trip test for `strftime`/`strptime`, focused on locale-sensitive `%EY` (Japanese eras), encoding correctness (`UTF-8`, `EUC-JP`), and transition boundaries (BCE/CE, 1873, 1912, 1926, 1989, 2019).
- **Important symbols/config:** `Data` table, `NDATA`, `STRBUFLEN`, `TMBUFLEN`, `COMPARE_STRINGS`, `tm_to_printed`, locale switching via `setlocale(LC_TIME/LC_CTYPE, ...)`.
- **Dependencies:** libc time/locale APIs, glibc test helpers (`<support/check.h>`, `<support/test-driver.c>`), diagnostic macros from `<libc-diag.h>`.
- **Integration role:** Regression guard for locale database + time formatting/parsing behavior; catches subtle string/encoding mismatches and round-trip field consistency issues.
- **Risks:** Test is highly locale-data dependent; missing locales fail hard. `print_string_hex` assumes conversion path via `mbsrtowcs`; diagnostics may be noisy if environment encoding is unusual.
- **Study notes:** Good reference for `%EY` expectations around era boundaries and for robust mismatch debugging output in multibyte contexts.

### `sources/base-system/glibc/time/tst-strftime4-time64.c`
- **Purpose:** Time64 variant build hook for `tst-strftime4.c`.
- **Important symbols/config:** Single include of implementation file.
- **Dependencies:** Build-system time64 configuration.
- **Integration role:** Reuses same logic under alternate ABI/`time_t` mode.
- **Risks:** Include-wrapper pattern can hide compile-option divergence if not tracked in build rules.
- **Study notes:** Standard glibc pattern for dual test coverage (native + time64).

### `sources/base-system/glibc/time/tst-strftime4.c`
- **Purpose:** Regression test for bug 30053 (`strftime("%s")`/`strptime("%s")` around `2^31` epoch second).
- **Important symbols/config:** `TZ=UTC0`, `wrap = 2147483648LL`, `gmtime`, `strftime("%s")`, `strptime("%s")`, `mktime`, `sizeof(time_t)` gate.
- **Dependencies:** time conversion APIs + test macros.
- **Integration role:** Verifies post-2038 correctness on systems with wider `time_t`.
- **Risks:** Unsupported on 32-bit `time_t`; behavior depends on `%s` support and UTC setup.
- **Study notes:** Minimal, strong boundary test for signed 32-bit wrap transition.

### `sources/base-system/glibc/time/tst-strptime-whitespace.c`
- **Purpose:** Confirms `strptime` accepts arbitrary whitespace between tokens.
- **Important symbols/config:** `_XOPEN_SOURCE`, input string with tabs/spaces, format `"%A%d %b%Y"`.
- **Dependencies:** `strptime`, legacy `test-skeleton.c`.
- **Integration role:** Guards parser tokenization behavior against strict-whitespace regressions.
- **Risks:** Locale-dependent weekday/month names are avoided by using English + likely default locale, but still somewhat environment-sensitive.
- **Study notes:** Targeted parser permissiveness check.

### `sources/base-system/glibc/time/tst-strptime.c`
- **Purpose:** Broad `strptime` functional test across formats, locales, week-number semantics, and month declension variants.
- **Important symbols/config:** `day_tests[]`, `tm_tests[]`, locale switching (`LC_ALL`), checks for `tm_wday`, `tm_yday`, `tm_mon`, `tm_mday`.
- **Dependencies:** locale catalogs (`ja_JP`, `pl_PL`, `ru_RU`, etc.), `strftime` for verification display, `test-skeleton.c`.
- **Integration role:** Core regression net for parsing rules, especially locale morphology (`%B` vs `%OB`, `%b` vs `%Ob`) and week-based date derivation.
- **Risks:** Heavy dependence on installed/generated locales; failures may reflect locale-data changes rather than parser code bugs.
- **Study notes:** Valuable map of edge-case expectations for localized month-name parsing and week calculations.

### `sources/base-system/glibc/time/tst-strptime2.c`
- **Purpose:** Exhaustive `%z` offset parser test (valid/invalid shape, sign, colon, digit counts, minute-range validation).
- **Important symbols/config:** `mkbuf`, `compare`, `LONG_MAX` sentinel for expected parse failure, optional `--verbose` CLI wiring.
- **Dependencies:** `strptime("%s %z")`, `tm.tm_gmtoff`, `test-skeleton.c`, `libc-diag.h`.
- **Integration role:** Systematic fuzz-like boundary sweep for timezone-offset grammar correctness.
- **Risks:** Assumes `%z` populates `tm_gmtoff` consistently; platform/libc differences outside glibc would diverge.
- **Study notes:** Good specimen for tableless combinational parser testing.

### `sources/base-system/glibc/time/tst-strptime3.c`
- **Purpose:** Regression/safety test ensuring `strptime` does not crash on non-zero-initialized `struct tm`, and updates derived fields consistently.
- **Important symbols/config:** `memset(&tm, 0xaa, ...)`, staged parsing (`%Y`, `%d`, `%b`, `%M`, `%S`, `%H`), expected `tm_wday/tm_yday` checks.
- **Dependencies:** `strptime`, `test-skeleton.c`.
- **Integration role:** Protects against undefined-memory assumptions in parser internals.
- **Risks:** Expectations rely on glibc field recomputation behavior after partial updates.
- **Study notes:** Demonstrates practical robustness contract for partial parse accumulation.

### `sources/base-system/glibc/time/tst-time-time64.c`
- **Purpose:** Time64 wrapper for `tst-time.c`.
- **Important symbols/config:** Include-only wrapper.
- **Dependencies:** Build config.
- **Integration role:** Ensures same `time()` assertions under time64 mode.
- **Risks:** Same as wrapper class generally.
- **Study notes:** Pattern repeat.

### `sources/base-system/glibc/time/tst-time.c`
- **Purpose:** Basic correctness/monotonicity sanity test for `time()`.
- **Important symbols/config:** `time(&out)` vs return equality, non-`-1` checks, `sleep(2)` then strict increase.
- **Dependencies:** `time`, `sleep`, support test framework.
- **Integration role:** Smoke test for kernel/libc integration and API contract.
- **Risks:** Relies on wall clock moving forward; unusual clock adjustments could cause flakiness.
- **Study notes:** Simple but high-signal runtime sanity check.

### `sources/base-system/glibc/time/tst-timegm-time64.c`
- **Purpose:** Time64 wrapper for `tst-timegm.c`.
- **Important symbols/config:** Include-only.
- **Dependencies:** Build config.
- **Integration role:** Extends `timegm` boundary tests to time64 builds.
- **Risks:** Wrapper-class risk only.
- **Study notes:** Standard reuse pattern.

### `sources/base-system/glibc/time/tst-timegm.c`
- **Purpose:** Validates `timegm`/`timelocal` conversion at epoch, 2038 edge (`0x7fffffff`), and post-edge (`0x80000000` for 64-bit).
- **Important symbols/config:** `do_test_func(time_t (*)(struct tm *))`, `setenv("TZ", ":")` before `timelocal`, `sizeof(time_t)` guard.
- **Dependencies:** `timegm`, `timelocal` alias behavior, timezone setup.
- **Integration role:** Confirms UTC conversion semantics and 64-bit boundary correctness.
- **Risks:** `timelocal` expectations assume `TZ=:` neutral behavior; portability outside glibc is weaker.
- **Study notes:** Clear focused boundary-value tests for conversion APIs.

### `sources/base-system/glibc/time/tst-timespec_get-time64.c`
- **Purpose:** Time64 wrapper for `tst-timespec_get.c`.
- **Important symbols/config:** Include-only.
- **Dependencies:** Build config.
- **Integration role:** Re-run same checks under time64 ABI.
- **Risks:** Wrapper-class.
- **Study notes:** Standard.

### `sources/base-system/glibc/time/tst-timespec_get.c`
- **Purpose:** Basic tests for `timespec_get` across multiple glibc timebases.
- **Important symbols/config:** `test_timespec_get(timebase)`, checks return equals requested base and `0 <= tv_nsec < 1e9`.
- **Dependencies:** `TIME_UTC`, `TIME_MONOTONIC`, `TIME_ACTIVE`, `TIME_THREAD_ACTIVE`.
- **Integration role:** Verifies API wiring and nanosecond range invariants.
- **Risks:** Assumes all listed timebases are supported by target glibc/kernel pairing.
- **Study notes:** Shows glibc-specific extension beyond C standard `TIME_UTC`.

### `sources/base-system/glibc/time/tst-timespec_getres-time64.c`
- **Purpose:** Time64 wrapper for `tst-timespec_getres.c`.
- **Important symbols/config:** Include-only.
- **Dependencies:** Build config.
- **Integration role:** Dual-ABI coverage.
- **Risks:** Wrapper-class.
- **Study notes:** Standard.

### `sources/base-system/glibc/time/tst-timespec_getres.c`
- **Purpose:** Tests `timespec_getres` success/failure behavior and compares reported resolution with `clock_getres`.
- **Important symbols/config:** Invalid cases (`timebase=0`, `ts=NULL`), then `TIME_UTC`, `TIME_MONOTONIC`, `TIME_ACTIVE`, `TIME_THREAD_ACTIVE`; cross-check currently hardcoded to `CLOCK_REALTIME`.
- **Dependencies:** `timespec_getres`, `clock_getres`, support macros.
- **Integration role:** API conformance + resolution consistency guard.
- **Risks:** Helper signature has `clockid/timebase` params but body uses fixed `TIME_UTC`/`CLOCK_REALTIME`; may reduce intended per-timebase validation depth.
- **Study notes:** Good place to inspect if future failures appear on non-realtime clocks.

### `sources/base-system/glibc/time/tst-tzfile-fault.c`
- **Purpose:** Fault-injection regression for bug 31931 using very short `TZ` (`"TZ=/"`) placed adjacent to fault boundary.
- **Important symbols/config:** `support_next_to_fault_allocate`, `putenv`, `tzset`, cleanup to avoid dangling `environ` pointer.
- **Dependencies:** glibc support fault harness, timezone parser path.
- **Integration role:** Memory-safety guard against out-of-bounds/segfault in TZ handling.
- **Risks:** Depends on allocator/fault harness semantics; primarily catches crash class, not semantic correctness.
- **Study notes:** Strong example of targeted hardening test for env-var parsing.

### `sources/base-system/glibc/time/tst-tzname.c`
- **Purpose:** Verifies `tzset` updates `tzname[0]` correctly across TZ changes (BZ #19253).
- **Important symbols/config:** `TZDEFRULES`, transition `TZ=STD-1DST` then back, compare against duplicated baseline.
- **Dependencies:** `setenv`, `tzset`, global `tzname`.
- **Integration role:** Regression guard for global timezone-name state refresh logic.
- **Risks:** Uses `strdup` result without NULL check; small test robustness gap (not functional target risk).
- **Study notes:** Directly exercises mutable global state behavior in `tzset.c`.

### `sources/base-system/glibc/time/tst-y2039-time64.c`
- **Purpose:** Time64 wrapper for `tst-y2039.c`.
- **Important symbols/config:** Include-only.
- **Dependencies:** Build config.
- **Integration role:** Ensures y2039 localtime regression check under time64 mode.
- **Risks:** Wrapper-class.
- **Study notes:** Standard.

### `sources/base-system/glibc/time/tst-y2039.c`
- **Purpose:** Regression test for bug 22639 in 2039 localtime conversion with DST rules.
- **Important symbols/config:** `TZ="PST8PDT,M3.2.0,M11.1.0"`, timestamp `2187810000LL`, expected `"2039-04-30 14:00:00 PDT"`, both `localtime` and `localtime_r`.
- **Dependencies:** timezone parsing/conversion stack (`tzset`, `localtime`, `strftime`).
- **Integration role:** Verifies far-future DST transition handling and thread-safe API parity.
- **Risks:** Unsupported on 32-bit `time_t`; expected string tightly coupled to TZ rule interpretation.
- **Study notes:** Useful known-good sample for post-2038 localtime behavior.

### `sources/base-system/glibc/time/tst_wcsftime.c`
- **Purpose:** Simple executable test for wide-character formatting/output.
- **Important symbols/config:** `wcsftime` with `L"%H:%M:%S  %Y-%m-%d\n"` expected length `21`, weekday print via `%A`.
- **Dependencies:** `time`, `gmtime`, `wprintf`, wide I/O locale behavior.
- **Integration role:** Smoke test for `wcsftime` basic operation and output length contract.
- **Risks:** Output text locale-dependent for `%A`; test only asserts first call length.
- **Study notes:** Minimal functional coverage, mostly runtime sanity.

### `sources/base-system/glibc/time/tzfile.c`
- **Purpose:** Core tzfile loader/computation engine for glibc timezone handling (`TZif` parsing, transitions/types/leaps, POSIX tail rules).
- **Important symbols/config:** Global state (`transitions`, `types`, `type_idxs`, `leaps`, `zone_names`, `tzspec`, `__use_tzfile`), parsers (`decode`, `decode64`), entry points (`__tzfile_read`, `__tzfile_default`, `__tzfile_compute`), secure-path checks for setuid mode.
- **Dependencies:** `timezone/tzfile.h`, allocation helpers (`alloc_buffer`), low-level stdio unlocked APIs, tzstring interning from `tzset.c`, globals `__tzname/__timezone/__daylight`.
- **Integration role:** Primary backend used by `tzset.c`/`__tz_convert` when timezone data files are available; drives localtime/gmtime zone semantics and leap-second corrections.
- **Risks:** Complex binary parsing and pointer arithmetic; correctness depends on strict bounds checks and transition search logic. Global mutable state implies synchronization requirements (handled externally by `tzset_lock`).
- **Study notes:** Key algorithm points are versioned TZif re-read (`trans_width` 4→8), transition-type index validation, mixed linear/binary transition search, and fallback to POSIX `tzspec` for times after last transition.

### `sources/base-system/glibc/time/tzset.c`
- **Purpose:** POSIX TZ string parser and central timezone state manager (`tzset`, `__tz_convert`, DST rule computation).
- **Important symbols/config:** Globals `__tzname`, `__daylight`, `__timezone`; `tz_rule` model; parsing functions (`parse_tzname`, `parse_offset`, `parse_rule`, `__tzset_parse_tz`); conversion functions (`compute_change`, `__tz_compute`, `__tz_convert`); lock `tzset_lock`.
- **Dependencies:** `tzfile.c` via `__tzfile_read/__tzfile_compute/__tzfile_default`; internal helpers like `__offtime`, `__isleap`, `__mon_yday`; environment `TZ`.
- **Integration role:** Front-door orchestration for timezone behavior across libc time APIs; decides file-backed vs POSIX-rule-backed path and updates process-global timezone variables.
- **Risks:** Highly stateful global logic; parser edge cases and caching (`old_tz`) can cause subtle behavior changes. Concurrency correctness relies on disciplined lock usage around shared state.
- **Study notes:** Critical flow is `tzset_internal` (resolve TZ, cache check, try tzfile, fallback parser) plus `__tz_convert` (lock, refresh state, compute offset/leap, finalize `struct tm`).

### `sources/base-system/glibc/time/wcsftime.c`
- **Purpose:** Public `wcsftime` wrapper using current locale.
- **Important symbols/config:** Calls `__wcsftime_l(..., _NL_CURRENT_LOCALE)`, exports hidden def.
- **Dependencies:** `wcsftime_l` implementation and locale internals.
- **Integration role:** Thin ABI entry point for wide-char time formatting.
- **Risks:** None significant; behavior delegated.
- **Study notes:** Confirms locale-aware dispatch pattern used by many glibc APIs.

### `sources/base-system/glibc/time/wcsftime_l.c`
- **Purpose:** Locale-explicit wide-char formatter implementation build via shared template.
- **Important symbols/config:** `COMPILE_WIDE`, `USE_IN_EXTENDED_LOCALE_MODEL`, inclusion of `strftime_l.c`, weak alias `wcsftime_l`.
- **Dependencies:** Template-based code sharing with narrow/wide variants.
- **Integration role:** Provides core logic behind `wcsftime`/`wcsftime_l` without duplicating formatter code.
- **Risks:** Macro-driven include pattern can obscure control flow during debugging.
- **Study notes:** Important example of glibc’s compile-time specialization strategy for locale/time formatting engines.

