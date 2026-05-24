# Research: sources/base-system/glibc/time/tst-clock_nanosleep-time64.c

Source group: `group-003270-c559f07be93a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/time/Depend`
- **Purpose:** Declares build-time dependency on `timezone`.
- **Important symbols/config:** Single token `timezone`.
- **Integration role:** Ensures time subdir build tracks timezone data/tooling changes.
- **Risks/study notes:** Dependency granularity is coarse; changes in timezone internals can trigger rebuilds.

### `sources/base-system/glibc/time/Makefile`
- **Purpose:** Build/test manifest for glibc `time` subdir.
- **Important symbols/config:** `headers`, `routines`, `aux`, `tests`, `tests-time64`; TZ compile flags (`TZDIR`, `TZDEFAULT`, `TZDEFRULES`); locale-driven test wiring.
- **Dependencies/integration:** Includes `../Makeconfig`, `../Rules`, optional `../gen-locales.mk`; links some tests with `$(librt)`.
- **Risks/study notes:** Many tests are env/locale/timezone sensitive; time64 coverage is explicit and should stay in sync with non-time64 tests.

### `sources/base-system/glibc/time/Versions`
- **Purpose:** Symbol version map for libc time API ABI.
- **Important symbols/config:** Version blocks `GLIBC_2.0`…`GLIBC_2.34`, `GLIBC_PRIVATE`; migration of `clock_*` from librt to libc.
- **Dependencies/integration:** Drives linker symbol exports/compat, including weak/compat symbol behavior in C files.
- **Risks/study notes:** ABI stability critical; accidental version changes can break old binaries.

### `sources/base-system/glibc/time/adjtime.c`
- **Purpose:** Generic stub for `adjtime`.
- **Important symbols/config:** `__adjtime`, `weak_alias(adjtime)`, `stub_warning`.
- **Dependencies/integration:** Uses `errno`/`ENOSYS`; platform backends are expected to override.
- **Risks/study notes:** Returns unsupported by default; callers must handle `ENOSYS`.

### `sources/base-system/glibc/time/alt_digit.c`
- **Purpose:** Locale helper cache for alternate digits in `strftime/strptime`.
- **Important symbols/config:** `_nl_init_alt_digit`, `_nl_get_alt_digit`, `_nl_get_walt_digit`, `_nl_parse_alt_digit`; `__libc_setlocale_lock`.
- **Dependencies/integration:** Uses `localeinfo` private `lc_time_data`; shared by `strptime_l.c` and `strftime_l.c`.
- **Risks/study notes:** Uses write lock for lazy init/parsing; must remain safe against concurrent `setlocale`.

### `sources/base-system/glibc/time/asctime.c`
- **Purpose:** Implements `asctime`/`asctime_r` formatting.
- **Important symbols/config:** `asctime_internal`, static format string, overflow guard on `tm_year + 1900`.
- **Dependencies/integration:** Uses C locale day/month names from `_nl_C_LC_TIME`.
- **Risks/study notes:** Legacy 26-byte `asctime_r` contract; overflow returns `EOVERFLOW`.

### `sources/base-system/glibc/time/bug-asctime.c`
- **Purpose:** Regression test for `asctime` overflow behavior.
- **Important symbols/config:** Sets `tm_year=INT_MAX`, expects `NULL` + `EOVERFLOW`.
- **Dependencies/integration:** Exercises both `asctime` and `asctime_r`.
- **Risks/study notes:** Guards overflow-path contract.

### `sources/base-system/glibc/time/bug-asctime_r.c`
- **Purpose:** Regression test for `asctime_r` buffer boundary/overflow.
- **Important symbols/config:** Year `10000`, sentinel at `buf[26]`.
- **Dependencies/integration:** Validates no 27th-byte overwrite.
- **Risks/study notes:** Confirms strict 26-byte semantics and failure behavior.

### `sources/base-system/glibc/time/bug-getdate1.c`
- **Purpose:** Reproduces historical `getdate` parsing bugs (BZ #5451).
- **Important symbols/config:** Dynamically rewrites `DATEMSK` template file and checks multiple format cases.
- **Dependencies/integration:** Uses `getdate`, `getdate_err`, temp-file support.
- **Risks/study notes:** Behavioral test is verbose/fragile but documents tricky partial-template rules.

### `sources/base-system/glibc/time/bug-mktime1.c`
- **Purpose:** Checks overflow behavior for `mktime` on 32-bit `time_t`.
- **Important symbols/config:** Date in year 2050; expects `-1` when `time_t` is 32-bit.
- **Dependencies/integration:** Minimal sanity test.
- **Risks/study notes:** Conditional expectation by `sizeof(time_t)`.

### `sources/base-system/glibc/time/bug-mktime4.c`
- **Purpose:** Robust test of `mktime` failure/success invariants near minimum representable time.
- **Important symbols/config:** Computes `time_t_min`, checks errno, struct preservation on failure, roundtrip with `localtime`.
- **Dependencies/integration:** Exercises edge-case normalization and range logic.
- **Risks/study notes:** Good reference for expected `mktime` failure contract.

### `sources/base-system/glibc/time/clock.c`
- **Purpose:** Generic stub for `clock()`.
- **Important symbols/config:** Returns `-1`, sets `ENOSYS`, `stub_warning`.
- **Dependencies/integration:** Placeholder for arch/sysdep implementation.
- **Risks/study notes:** Fails hard on unsupported targets.

### `sources/base-system/glibc/time/clock_getcpuclockid.c`
- **Purpose:** Generic implementation of process CPU clock ID lookup.
- **Important symbols/config:** `__clock_getcpuclockid`; only allows own PID; returns `EPERM`/`ENOENT` as needed.
- **Dependencies/integration:** Versioned/compat symbols (`GLIBC_2_17`, compat `GLIBC_2_2`).
- **Risks/study notes:** Non-self PID restriction may differ from kernels with broader support.

### `sources/base-system/glibc/time/clock_getres.c`
- **Purpose:** Stub for `clock_getres`.
- **Important symbols/config:** `__clock_getres`, versioned/compat symbols, `stub_warning`.
- **Dependencies/integration:** ABI exported in libc with old-librt compatibility.
- **Risks/study notes:** Default `ENOSYS`; backend override required.

### `sources/base-system/glibc/time/clock_gettime.c`
- **Purpose:** Stub for `clock_gettime`.
- **Important symbols/config:** `__clock_gettime`, versioned/compat symbols, hidden def.
- **Dependencies/integration:** Core dependency for many wrappers (`time`, `gettimeofday`, `timespec_get`).
- **Risks/study notes:** If unoverridden, many time APIs degrade/fail.

### `sources/base-system/glibc/time/clock_nanosleep.c`
- **Purpose:** Stub for `clock_nanosleep` with argument validation.
- **Important symbols/config:** Checks `valid_nanoseconds` and flags (`0` or `TIMER_ABSTIME`), then `ENOSYS`.
- **Dependencies/integration:** Versioned/compat symbols.
- **Risks/study notes:** Returns error code directly (not `-1`/errno), per POSIX style.

### `sources/base-system/glibc/time/clock_settime.c`
- **Purpose:** Stub for `clock_settime`.
- **Important symbols/config:** `__clock_settime`, versioned/compat symbols.
- **Dependencies/integration:** Used by `settimeofday`, `stime` compatibility.
- **Risks/study notes:** Default unsupported.

### `sources/base-system/glibc/time/clocktest.c`
- **Purpose:** Manual-style test printing `clock()` behavior.
- **Important symbols/config:** SIGALRM busy-wait loop, prints delta ticks and `CLOCKS_PER_SEC`.
- **Dependencies/integration:** Diagnostic utility more than strict assertion test.
- **Risks/study notes:** Busy-wait and signal timing make it noisy.

### `sources/base-system/glibc/time/ctime.c`
- **Purpose:** Implements `ctime` via `asctime(localtime())`.
- **Important symbols/config:** `__ctime64`, optional 32-bit wrapper.
- **Dependencies/integration:** Preserves C standard pointer-sharing semantics with `asctime`.
- **Risks/study notes:** Uses shared static buffers indirectly; non-reentrant.

### `sources/base-system/glibc/time/ctime_r.c`
- **Purpose:** Reentrant `ctime_r` implementation.
- **Important symbols/config:** `__ctime64_r`, stack `struct tm`, `__asctime_r`.
- **Dependencies/integration:** Depends on `__localtime64_r`.
- **Risks/study notes:** Safer than `ctime`, but still inherits `asctime_r` format limitations.

### `sources/base-system/glibc/time/difftime.c`
- **Purpose:** Numerically robust `difftime` implementation for wide/range-extreme timestamps.
- **Important symbols/config:** `subtract`, `__difftime64`, type-metadata macros, overflow-conscious arithmetic.
- **Dependencies/integration:** Provides alias `difftime`.
- **Risks/study notes:** Complex portability logic (padding bits, rounding) is subtle and high-risk for regressions.

### `sources/base-system/glibc/time/dysize.c`
- **Purpose:** Compatibility API returning days in year.
- **Important symbols/config:** `dysize`, uses `__isleap`.
- **Dependencies/integration:** Legacy API exposed under misc features.
- **Risks/study notes:** Straightforward; low risk.

### `sources/base-system/glibc/time/era.c`
- **Purpose:** Parses/caches locale era metadata for `%E*` formatting/parsing.
- **Important symbols/config:** `_nl_init_era_entries`, `_nl_get_era_entry`, `_nl_select_era_entry`; `era_initialized` atomic.
- **Dependencies/integration:** Shared by `strftime_l` and `strptime_l`; uses locale private storage.
- **Risks/study notes:** Binary parsing of packed locale blobs is intricate; lock/atomic correctness is critical.

### `sources/base-system/glibc/time/ftime.c`
- **Purpose:** Deprecated `ftime` implementation.
- **Important symbols/config:** Calls `__clock_gettime(CLOCK_REALTIME)` and converts to `timeb`.
- **Dependencies/integration:** Backward-compat wrapper.
- **Risks/study notes:** Ignores timezone/dst fields (sets zero); depends on `clock_gettime` availability.

### `sources/base-system/glibc/time/getdate.c`
- **Purpose:** Implements `getdate`/`getdate_r` template-based date parsing.
- **Important symbols/config:** global `getdate_err`; error-code contract 1..8; fillers/defaulting rules; `__mktime64` validation.
- **Dependencies/integration:** Reads `DATEMSK` file, calls `strptime`, `time64_now`, `__localtime64_r`, `__stat64_time64`.
- **Risks/study notes:** Many edge rules and env/file dependencies; cancellation/I/O/error handling complexity is high.

### `sources/base-system/glibc/time/getitimer.c`
- **Purpose:** Stub for `getitimer` with null-check.
- **Important symbols/config:** `__getitimer`, `weak_alias(getitimer)`, `stub_warning`.
- **Dependencies/integration:** Returns `EINVAL` for null out pointer, else `ENOSYS`.
- **Risks/study notes:** Unsupported by default.

### `sources/base-system/glibc/time/gettimeofday.c`
- **Purpose:** Implements `gettimeofday` via `clock_gettime`.
- **Important symbols/config:** `___gettimeofday`, clears obsolete `tz` argument if non-null.
- **Dependencies/integration:** Converts `timespec` to `timeval`; aliased as `__gettimeofday`/`gettimeofday`.
- **Risks/study notes:** Inherits clock backend behavior; obsolete tz support intentionally minimal.

### `sources/base-system/glibc/time/gmtime.c`
- **Purpose:** UTC conversion (`gmtime`, `gmtime_r`) with 64-bit core.
- **Important symbols/config:** `__gmtime64_r`, `__gmtime_r`, `__gmtime64`.
- **Dependencies/integration:** Uses shared `__tz_convert`; supports 32-bit wrappers when needed.
- **Risks/study notes:** Static-buffer variant is non-reentrant.

### `sources/base-system/glibc/time/lc-time-cleanup.c`
- **Purpose:** Frees locale time private caches.
- **Important symbols/config:** `_nl_cleanup_time`, frees eras/alt-digits/walt-digits buffers.
- **Dependencies/integration:** Complements lazy caches from `era.c`/`alt_digit.c`.
- **Risks/study notes:** Must stay consistent with allocations to avoid leaks/UAF.

### `sources/base-system/glibc/time/localtime.c`
- **Purpose:** Local timezone conversion (`localtime`, `localtime_r`) with shared static buffer `_tmbuf`.
- **Important symbols/config:** `__localtime64_r`, `__localtime64`.
- **Dependencies/integration:** Uses `__tz_convert`; intentionally preserves C89 same-pointer behavior with `gmtime`.
- **Risks/study notes:** Shared static pointer behavior can surprise applications.

### `sources/base-system/glibc/time/mktime-internal.h`
- **Purpose:** Internal ABI/macros for `mktime`/`timegm` core.
- **Important symbols/config:** `mktime_offset_t`, remapping of `__time64_t` and helper names, prototype for `__mktime_internal`.
- **Dependencies/integration:** Shared between glibc and gnulib builds.
- **Risks/study notes:** Macro remapping is easy to misuse when porting.

### `sources/base-system/glibc/time/mktime.c`
- **Purpose:** Core `mktime` algorithm (range-safe inversion of `localtime`), plus gnulib portability paths.
- **Important symbols/config:** `__mktime_internal`, DST probing logic, leap-second handling, overflow bounds, probe limits.
- **Dependencies/integration:** Uses `__localtime64_r`, `__tzset`, `mktime-internal.h`, `intprops`.
- **Risks/study notes:** Highly complex and correctness-critical (DST gaps, era ranges, overflow paths).

### `sources/base-system/glibc/time/offtime.c`
- **Purpose:** Converts epoch+offset seconds into broken-down time fields.
- **Important symbols/config:** `__offtime`, leap/day arithmetic, `__mon_yday` table usage.
- **Dependencies/integration:** Utility used by timezone conversion machinery.
- **Risks/study notes:** Year overflow explicitly checked (`EOVERFLOW`).

### `sources/base-system/glibc/time/setitimer.c`
- **Purpose:** Stub for `setitimer` with null-check.
- **Important symbols/config:** `__setitimer`, `weak_alias`.
- **Dependencies/integration:** `EINVAL` if `new==NULL`; else `ENOSYS`.
- **Risks/study notes:** Unsupported by default.

### `sources/base-system/glibc/time/settimeofday.c`
- **Purpose:** Implements `settimeofday` wrapper semantics.
- **Important symbols/config:** Handles `tz`-only calls via `__settimezone`; otherwise converts timeval->timespec and calls `__clock_settime`.
- **Dependencies/integration:** Symbol-version conditional aliasing.
- **Risks/study notes:** Validates `tv`/`tz` combination; depends on backend `clock_settime`.

### `sources/base-system/glibc/time/settimezone.c`
- **Purpose:** Stub for system-wide timezone setter.
- **Important symbols/config:** `__settimezone` returns `ENOSYS`.
- **Dependencies/integration:** Called from `settimeofday` in `tz`-only mode.
- **Risks/study notes:** Generally unsupported.

### `sources/base-system/glibc/time/stime.c`
- **Purpose:** Backward-compatible `stime` symbol for old ABI ranges.
- **Important symbols/config:** Compiled only under `SHLIB_COMPAT(libc, GLIBC_2_0, GLIBC_2_31)`, wraps `__clock_settime`.
- **Dependencies/integration:** Exported as compat symbol `GLIBC_2_0`.
- **Risks/study notes:** Legacy interface retained only for old binaries.

### `sources/base-system/glibc/time/strftime.c`
- **Purpose:** Thin wrapper to locale-aware formatter.
- **Important symbols/config:** `strftime` calls `__strftime_l(..., _NL_CURRENT_LOCALE)`.
- **Dependencies/integration:** Front-door API layer over `strftime_l.c`.
- **Risks/study notes:** Behavior mainly defined in `strftime_l.c`.

### `sources/base-system/glibc/time/strftime_l.c`
- **Purpose:** Full formatting engine for `strftime`/`strftime_l` and wide variant.
- **Important symbols/config:** Huge format parser, flags/modifiers, locale tables, era/alt-digit hooks, `%z/%Z` logic.
- **Dependencies/integration:** Uses locale internals, `mktime`, `gmtime/localtime`, helper caches (`era.c`, `alt_digit.c`).
- **Risks/study notes:** Very high complexity; sensitive to locale data, multibyte parsing, and edge-case formatting widths.

### `sources/base-system/glibc/time/strptime.c`
- **Purpose:** Thin wrapper invoking internal parser with current locale.
- **Important symbols/config:** `strptime -> __strptime_internal`.
- **Dependencies/integration:** Delegates to `strptime_l.c`.
- **Risks/study notes:** Real logic elsewhere.

### `sources/base-system/glibc/time/strptime_l.c`
- **Purpose:** Full parser for date/time strings with locale/era/alt-digit support.
- **Important symbols/config:** `__strptime_internal`, parser state struct, recursive format parsing, `%E/%O` handling.
- **Dependencies/integration:** Uses locale tables, `era.c`, `alt_digit.c`, `localtime_r` for `%s`.
- **Risks/study notes:** Many partial-information rules; state interactions are subtle and regression-prone.

### `sources/base-system/glibc/time/test_time.c`
- **Purpose:** Legacy demo/regression program for `mktime/localtime/strftime/asctime` behavior.
- **Important symbols/config:** Iterates TZ inputs and prints formatted output.
- **Dependencies/integration:** Uses environment `TZ` and `tzset`.
- **Risks/study notes:** Output-based/manual checks; not strict assertions everywhere.

### `sources/base-system/glibc/time/time.c`
- **Purpose:** Implements `time()` using `clock_gettime`.
- **Important symbols/config:** `TIME_CLOCK_GETTIME_CLOCKID` abstraction.
- **Dependencies/integration:** Core API wrapper feeding many tests.
- **Risks/study notes:** Ignores error path from `__clock_gettime`; assumes backend success.

### `sources/base-system/glibc/time/time.h`
- **Purpose:** Public `<time.h>` API declarations/macros/feature gating.
- **Important symbols/config:** C23 constants (`TIME_MONOTONIC`, etc.), time64 redirects, POSIX/GNU/XOPEN APIs, extern timezone globals.
- **Dependencies/integration:** Central ABI contract tying symbols to redirect/compat layers.
- **Risks/study notes:** Redirect logic is intricate; mistakes here impact ABI and source compatibility widely.

### `sources/base-system/glibc/time/timegm.c`
- **Purpose:** UTC inverse conversion (`timegm`) using `__mktime_internal`.
- **Important symbols/config:** `__timegm64`, static `gmtime_offset` heuristic cache.
- **Dependencies/integration:** Shares mktime core; sets `tm_isdst=0`.
- **Risks/study notes:** Range handling mirrors mktime and inherits its complexity.

### `sources/base-system/glibc/time/timespec_get.c`
- **Purpose:** Implements C11 `timespec_get`.
- **Important symbols/config:** maps `base` via `clock_from_timebase`, returns `base` on success else `0`.
- **Dependencies/integration:** Delegates to `__clock_gettime`.
- **Risks/study notes:** Supported bases depend on `clock_from_timebase`.

### `sources/base-system/glibc/time/timespec_getres.c`
- **Purpose:** Implements C23 `timespec_getres`.
- **Important symbols/config:** same pattern as `timespec_get` but via `__clock_getres`.
- **Dependencies/integration:** Uses time-base mapping helper.
- **Risks/study notes:** Behavior depends on underlying clock support.

### `sources/base-system/glibc/time/tst-adjtime-time64.c`
- **Purpose:** time64 build variant wrapper.
- **Important symbols/config:** `#include <tst-adjtime.c>`.
- **Dependencies/integration:** Reuses same test body under time64 configuration.
- **Risks/study notes:** Ensures parity between ABI variants.

### `sources/base-system/glibc/time/tst-adjtime.c`
- **Purpose:** Basic adjtime availability behavior.
- **Important symbols/config:** Calls `adjtime(NULL,&tv)`; treats `ENOSYS` as unsupported.
- **Dependencies/integration:** Uses `support/check.h`.
- **Risks/study notes:** Verifies non-privileged query path.

### `sources/base-system/glibc/time/tst-clock-time64.c`
- **Purpose:** time64 wrapper around `tst-clock.c`.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** Coverage duplication.
- **Risks/study notes:** None beyond wrapper indirection.

### `sources/base-system/glibc/time/tst-clock.c`
- **Purpose:** Functional test for `clock_getres/gettime`, and optionally CPU clocks.
- **Important symbols/config:** monotonicity checks, nanosleep pacing, value-range checks.
- **Dependencies/integration:** Uses `clock_getcpuclockid`, `nanosleep`.
- **Risks/study notes:** Timing-sensitive; can fail on unstable/virtualized clocks.

### `sources/base-system/glibc/time/tst-clock2-time64.c`
- **Purpose:** time64 wrapper for monotonic clock set test.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** same test path.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-clock2.c`
- **Purpose:** Ensures setting `CLOCK_MONOTONIC` fails as expected.
- **Important symbols/config:** expects `clock_settime(CLOCK_MONOTONIC)` failure with `EINVAL` or `EPERM`.
- **Dependencies/integration:** gated by monotonic support macros/sysconf.
- **Risks/study notes:** Permission/platform behavior differences handled.

### `sources/base-system/glibc/time/tst-clock_gettime-time64.c`
- **Purpose:** time64 wrapper for comprehensive clock_gettime test.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** shared body.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-clock_gettime.c`
- **Purpose:** Broad correctness checks across many clock IDs.
- **Important symbols/config:** `compare_timespec`, clock table (`fail_ok` flags), truncation checks against `time()`.
- **Dependencies/integration:** uses `timer_create/settime` for CPU-clock progression tests.
- **Risks/study notes:** Environment-dependent clocks may legitimately fail (handled by `fail_ok`).

### `sources/base-system/glibc/time/tst-clock_nanosleep-time64.c`
- **Purpose:** time64 wrapper.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** same test core.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-clock_nanosleep.c`
- **Purpose:** Verifies `clock_nanosleep` actually sleeps and handles huge timeout.
- **Important symbols/config:** elapsed-time check via `gettimeofday`; large timeout expects `EINTR` or `EOVERFLOW`.
- **Dependencies/integration:** support timer helpers.
- **Risks/study notes:** Real-time scheduling jitter could affect strict timing assumptions.

### `sources/base-system/glibc/time/tst-clock_settime-time64.c`
- **Purpose:** time64 wrapper for `clock_settime` test.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** same core test.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-clock_settime.c`
- **Purpose:** Validates setting realtime clock and restoring original value.
- **Important symbols/config:** near-Y2038 target constant; `xclock_now/xclock_settime`.
- **Dependencies/integration:** privileged operation via support helpers.
- **Risks/study notes:** Alters system time; hazardous outside controlled environments.

### `sources/base-system/glibc/time/tst-cpuclock1-time64.c`
- **Purpose:** time64 wrapper.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** same core.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-cpuclock1.c`
- **Purpose:** End-to-end test of process CPU clocks for live/dead/reaped children.
- **Important symbols/config:** `clock_getcpuclockid`, `clock_gettime/getres`, optional `clock_nanosleep` on process clock.
- **Dependencies/integration:** forks child CPU burner; uses signals/wait/kill.
- **Risks/study notes:** Timing and kernel behavior can vary; handles several errno variants.

### `sources/base-system/glibc/time/tst-ctime-time64.c`
- **Purpose:** time64 wrapper.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** same assertions.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-ctime.c`
- **Purpose:** Regression test for `ctime/ctime_r` around epoch and Y2038 boundary.
- **Important symbols/config:** forces `TZ=":"` (UTC no leap seconds), exact string comparisons.
- **Dependencies/integration:** tests overflow step if time_t wider than 32-bit.
- **Risks/study notes:** Very strict string expectations; locale/TZ assumptions controlled.

### `sources/base-system/glibc/time/tst-difftime-time64.c`
- **Purpose:** time64 wrapper.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** same body.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-difftime.c`
- **Purpose:** Checks `difftime` arithmetic around normal and boundary values.
- **Important symbols/config:** helper asserts exact ±3600.0.
- **Dependencies/integration:** includes post-32-bit-overflow case where applicable.
- **Risks/study notes:** Floating exact-equality assumed for selected test values.

### `sources/base-system/glibc/time/tst-ftime.c`
- **Purpose:** Sanity test for deprecated `ftime`.
- **Important symbols/config:** checks monotonic non-decreasing `time/millitm`.
- **Dependencies/integration:** uses diagnostic pragmas to silence deprecation warning.
- **Risks/study notes:** Deprecation preserved for compatibility only.

### `sources/base-system/glibc/time/tst-ftime_l.c`
- **Purpose:** Tests locale-dependent formatting with `strftime_l/wcsftime_l` and `uselocale`.
- **Important symbols/config:** German locale expectations (`MÄRZ`) in narrow/wide output.
- **Dependencies/integration:** exercises global vs per-thread locale behavior.
- **Risks/study notes:** Requires specific locale availability/encoding; fragile on missing locales.

### `sources/base-system/glibc/time/tst-getdate.c`
- **Purpose:** Broad `getdate/getdate_r` correctness suite.
- **Important symbols/config:** temp `DATEMSK` templates, expected parsed `tm` values, error-code mapping text.
- **Dependencies/integration:** uses multiple timezones and some 64-bit-specific dates.
- **Risks/study notes:** TZ/locale/environment sensitive; good canonical reference for parser behavior.

### `sources/base-system/glibc/time/tst-gettimeofday-time64.c`
- **Purpose:** time64 wrapper.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** same test body.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-gettimeofday.c`
- **Purpose:** Verifies `gettimeofday` monotonicity/ranges and compatibility `tz` arg.
- **Important symbols/config:** `compare_timeval`, looped nanosleep increments.
- **Dependencies/integration:** cross-checks against `time()`.
- **Risks/study notes:** timing jitter tolerated by only checking non-decrease/increase.

### `sources/base-system/glibc/time/tst-gmtime-time64.c`
- **Purpose:** time64 wrapper.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** same tests.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-gmtime.c`
- **Purpose:** Basic and boundary `gmtime/gmtime_r` conversion checks.
- **Important symbols/config:** epoch, `0x7fffffff`, and `0x80000000` cases with field-by-field assertions.
- **Dependencies/integration:** conditionally tests 64-bit time_t.
- **Risks/study notes:** Good quick oracle for UTC conversion correctness.

### `sources/base-system/glibc/time/tst-itimer-time64.c`
- **Purpose:** time64 wrapper.
- **Important symbols/config:** include from `time/tst-itimer.c`.
- **Dependencies/integration:** shared core.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-itimer.c`
- **Purpose:** Functional tests for `getitimer/setitimer`, including periodic signal delivery and time64 limits.
- **Important symbols/config:** iterates `ITIMER_REAL/VIRTUAL/PROF`, validates returned old values, 64-bit overflow behavior.
- **Dependencies/integration:** uses support helpers and SIGALRM handler.
- **Risks/study notes:** Platform-dependent precision/semantics handled partly; still timing-sensitive.

### `sources/base-system/glibc/time/tst-mktime.c`
- **Purpose:** Regression checks for `mktime` day-of-week and timezone reinterpretation.
- **Important symbols/config:** tests known Wednesday date and `TZ` shifts (`EST+5`, `CET-1`).
- **Dependencies/integration:** uses `localtime` roundtrip.
- **Risks/study notes:** Relies on POSIX TZ string semantics.

### `sources/base-system/glibc/time/tst-mktime2.c`
- **Purpose:** Stress/edge suite for `mktime` across large ranges and TZ variants.
- **Important symbols/config:** `TIME_T_MIN/MAX`, `spring_forward_gap`, `bigtime_test`, roundtrip localtime/mktime.
- **Dependencies/integration:** heavily probes normalization/overflow behavior.
- **Risks/study notes:** Expensive test; sensitive to timezone DB and platform limits.

### `sources/base-system/glibc/time/tst-mktime3.c`
- **Purpose:** Regression for out-of-range `tm_sec` normalization.
- **Important symbols/config:** two crafted cases (`-1`, `65`) with exact expected normalized fields.
- **Dependencies/integration:** forces `TZ=UTC`.
- **Risks/study notes:** Good compact guard for carry/borrow logic.

### `sources/base-system/glibc/time/tst-mktime4-time64.c`
- **Purpose:** time64 wrapper.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** shared assertions.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-mktime4.c`
- **Purpose:** Deterministic epoch/Y2038/32-bit-overflow numeric mapping checks for `mktime`.
- **Important symbols/config:** fixed `tm` fixtures (`tm0`, `tmY2038`, `tm32bitmax`), expected integer results.
- **Dependencies/integration:** uses `TZ=":"` for UTC no-leap-second behavior.
- **Risks/study notes:** Strict numeric oracle; great for regression detection.

### `sources/base-system/glibc/time/tst-posixtz.c`
- **Purpose:** Validates POSIX TZ string parsing and resulting localtime/daylight/tzname behavior.
- **Important symbols/config:** table of `when/tz/expected`; tests bracketed zone names (`<AB1>`).
- **Dependencies/integration:** uses `localtime`, `tzset`, globals `daylight`, `tzname`.
- **Risks/study notes:** Sensitive to timezone rule parser behavior.

### `sources/base-system/glibc/time/tst-settimeofday-time64.c`
- **Purpose:** time64 wrapper.
- **Important symbols/config:** include-only.
- **Dependencies/integration:** same core.
- **Risks/study notes:** none.

### `sources/base-system/glibc/time/tst-settimeofday.c`
- **Purpose:** Controlled test of `settimeofday` and restore.
- **Important symbols/config:** gated by `SETTIME_ENV_NAME`; sets near-Y2038 future time.
- **Dependencies/integration:** uses `xclock_now`/`xclock_settime`.
- **Risks/study notes:** Intentionally modifies system clock; must run only in isolated env.

### `sources/base-system/glibc/time/tst-strftime.c`
- **Purpose:** Regression tests for `strftime` width flags/extensions and malformed `tm` robustness (BZ18985).
- **Important symbols/config:** wide-width `%2000Y` tests; `%-e/%-k/%-l`; crafted `tm` with null `tm_zone`.
- **Dependencies/integration:** checks both return lengths and output strings.
- **Risks/study notes:** Edge-case behavior and GNU extensions; strict output may vary if implementation changes.

### `sources/base-system/glibc/time/tst-strftime2.c`
- **Purpose:** Locale-era formatting regression test for `%EY` variants across multiple locales.
- **Important symbols/config:** generated reference table for Japanese eras, Buddhist years, ROC years; formats `%EY/%_EY/%-EY`.
- **Dependencies/integration:** relies on locale availability and correct era metadata.
- **Risks/study notes:** High dependency on locale data correctness; useful for era-related regressions.

