# Research: sources/base-system/coreutils/tests/date/date-locale-hour.sh

Source group: `group-001182-d478e8cab200`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/date/date-debug.sh`
- **Purpose:** Golden-output regression suite for `date --debug`; validates parser diagnostics, timezone handling, DST/month-shift warnings, and error messaging.
- **Important symbols/configuration:** `LC_ALL=C` for stable English diagnostics; timezone DB precheck via `TZ=America/Belize`; captures locale default format into `d_t_fmt`; test vectors `in1..in7`/`exp1..exp10`; normalizes system-specific lines in invalid-date case with `sed`.
- **Dependencies:** `tests/init.sh` helpers (`compare`, `returns_`, `skip_`, `framework_failure_`), `date`, `sed`, working tzdata, locale support.
- **Integration role:** Anchors behavior of gnulib getdate parser/debug output across historical bug fixes (explicit commit references), preventing silent parser or diagnostic drift.
- **Risks:** Very brittle to wording/order changes in debug text; libc/tz implementation differences require filtering; runtime/environment sensitive (TZ DB presence, locale format).
- **Study notes:** This file documents expected parse pipeline states (parsed parts, normalization, epoch conversion) and is effectively executable parser-spec prose.

### `sources/base-system/coreutils/tests/date/date-ethiopia.sh`
- **Purpose:** Verifies Ethiopian locale (`am_ET.UTF-8`) uses Ethiopian calendar year behavior while ISO/RFC output stays Gregorian.
- **Important symbols/configuration:** `current_year` from `LC_ALL=C`; switches to `LC_ALL=am_ET.UTF-8`; checks Sept 10 vs Sept 12 year rollover and expected `-8/-7` year offsets.
- **Dependencies:** `date`, `locale`, UTF-8 Ethiopian locale availability.
- **Integration role:** Locale-calendar conformance test for non-Gregorian display semantics in default formatting.
- **Risks:** Fails/skips on systems lacking locale data; assumes locale definitions align with glibc-style calendar rules.
- **Study notes:** Also verifies explicit standards outputs (`--iso-8601`, `--rfc-3339`) remain Gregorian regardless of locale calendar.

### `sources/base-system/coreutils/tests/date/date-iran.sh`
- **Purpose:** Confirms `fa_IR.UTF-8` uses Solar Hijri year transitions and expected Gregorian offset.
- **Important symbols/configuration:** March 19 vs March 22 split-year check; expected offsets `-622/-621`; `LC_ALL=fa_IR.UTF-8`.
- **Dependencies:** `date`, `locale`, installed Iranian UTF-8 locale.
- **Integration role:** Guards locale-specific calendar conversion for Persian locale while preserving Gregorian ISO/RFC modes.
- **Risks:** Locale package variability across distros/libcs.
- **Study notes:** Complements Ethiopia/Thailand tests as a calendar-family regression cluster.

### `sources/base-system/coreutils/tests/date/date-locale-hour.sh`
- **Purpose:** Validates `date` default output hour style (12h vs 24h) follows locale `date_fmt` semantics.
- **Important symbols/configuration:** Uses `locale date_fmt`, `t_fmt_ampm`, `t_fmt`; probes fixed timestamps `13:00` and `01:00`; loops sample locales via `locale -a | shuf -n 10`; preserves multiline formats with sentinel `printf x`.
- **Dependencies:** `locale` tool with `date_fmt` support, `date`, `shuf`, test locale variables (`LOCALE_FR_UTF8`, etc.).
- **Integration role:** Ensures `date` default formatting path is actually driven by locale-provided format strings.
- **Risks:** Random locale sampling can create nondeterministic failures; format-token heuristics may miss unusual locale patterns.
- **Study notes:** Good example of balancing strict checks with skip logic for unknown format signatures.

### `sources/base-system/coreutils/tests/date/date-next-dow.pl`
- **Purpose:** Tests day-of-week parsing semantics for current day and `next <dow>`.
- **Important symbols/configuration:** Forces `LC_ALL=C`, `TZ=UTC0`; computes expected values from Perl `localtime`/`strftime`; tests `-d $wday_str`, `-d 'next $wday_str'`.
- **Dependencies:** Perl harness functions (`run_tests`, `CuSkip`), `POSIX::strftime`, `date`.
- **Integration role:** Runtime-relative parser check that avoids hardcoded weekday expectations.
- **Risks:** Time-of-day boundary race; mitigated by post-check that day-of-year did not change during execution.
- **Study notes:** Demonstrates safe pattern for “now-relative” tests in time-sensitive code.

### `sources/base-system/coreutils/tests/date/date-sec.sh`
- **Purpose:** Regression for historical bug where missing seconds inherited current seconds instead of defaulting to `00`.
- **Important symbols/configuration:** Conditional short sleep near minute boundary (`58/59/00`) before asserting `date --date="21:04 +0100" +%S` equals `00`.
- **Dependencies:** `date`, `sleep`, test harness.
- **Integration role:** Protects parser default-time component initialization.
- **Risks:** Timing-sensitive; still probabilistically dependent on system clock behavior/scheduling.
- **Study notes:** Minimizes test suite latency by avoiding unconditional sleep.

### `sources/base-system/coreutils/tests/date/date-thailand.sh`
- **Purpose:** Checks Thai locale uses Thai solar calendar year and expected month-name morphology.
- **Important symbols/configuration:** `LC_ALL=th_TH.UTF-8`; validates `+543` year rule; Unicode suffix `คม` for 31-day months (`\u0E04\u0E21`) and byte-length sanity check.
- **Dependencies:** `date`, `locale`, `printf`, UTF-8 Thai locale, grep/wc.
- **Integration role:** Tests both calendar arithmetic and localized month lexeme behavior; also rechecks Gregorian ISO/RFC output.
- **Risks:** Encoding/locale data differences; byte-count assumption tied to UTF-8.
- **Study notes:** Stronger than pure numeric-year tests because it verifies localized month naming conventions.

### `sources/base-system/coreutils/tests/date/date-tz.sh`
- **Purpose:** Verifies robustness of `TZ="..."` parsing with very long timezone strings (heap-overwrite regression).
- **Important symbols/configuration:** Builds ~2000-char `tz_long`; runs `date -d "TZ=\"${tz_long}0\" 2017"`; accepts either success or controlled “invalid date” failure.
- **Dependencies:** `printf`, `tr`, `grep`, `date`; platform timezone allocator behavior.
- **Integration role:** Hardening test for memory safety and graceful error handling in timezone parsing path.
- **Risks:** Platform-specific behavior (gnulib vs system `tzalloc`) means permissive pass criteria.
- **Study notes:** Security-stability style test rather than strict functional equivalence.

### `sources/base-system/coreutils/tests/date/date.pl`
- **Purpose:** Main comprehensive `date` conformance/regression suite across formatting, parsing, relative arithmetic, TZ math, edge cases, and option interactions.
- **Important symbols/configuration:** Huge `@Tests` matrix with per-test `OUT/ERR/EXIT/ENV/ENV_DEL/AUX/OUT_SUBST/ERR_SUBST`; `TZ=UTC0`, `LC_ALL=C`; dynamic limit handling via `getlimits`; auto-generates `--debug` variants for passing tests; expands 364 cross-DST day tests.
- **Dependencies:** Perl harness (`run_tests`, `getlimits`), `date`, POSIX time behavior, locale/TZ environment.
- **Integration role:** Canonical behavioral spec for `date`; catches regressions across parser grammar, format modifiers, and CLI option precedence.
- **Risks:** Large and environment-coupled; some tests intentionally skip/normalize host differences; debug-duplication can mask issues if filtering becomes too broad.
- **Study notes:** Best entry point for understanding supported grammar/features; test names encode historical bug narratives.

### `sources/base-system/coreutils/tests/date/percent-percent.sh`
- **Purpose:** Ensures escaped percent handling (`%%`) in format strings does not mis-expand.
- **Important symbols/configuration:** Builds specifier lists, transforms via `sed` to expected literals, runs under several locales (`C`, `LOCALE_FR`, `LOCALE_FR_UTF8`).
- **Dependencies:** `date`, `sed`, locale availability, harness compare.
- **Integration role:** Focused formatter-lexer regression check spanning time and date specifier sets.
- **Risks:** Depends on locale vars being set; shell `echo` portability quirks are minor but present.
- **Study notes:** Compact property-style test: “double-percent yields literal percent-prefixed specifier token”.

### `sources/base-system/coreutils/tests/date/reference.sh`
- **Purpose:** Tests `date --reference`/`-r` uses file modification time and validates failure modes.
- **Important symbols/configuration:** `TZ=UTC0` to avoid DST ambiguity; creates files with controlled `touch -m -d` timestamps; symlink comparison (`t1` vs `t1s`); argument error checks with `returns_ 1`.
- **Dependencies:** `touch`, `ln`, `test`, `date`, harness helpers.
- **Integration role:** Verifies file-timestamp integration path and CLI validation for `--reference`.
- **Risks:** Symlink `-ot/-nt` behavior can vary, hence guarded conditional before equality assertion.
- **Study notes:** Clarifies that `date(1)` reference mode keys off mtime only.

### `sources/base-system/coreutils/tests/date/resolution.sh`
- **Purpose:** Validates `date --resolution` and concise nanoseconds `%-N` consistency.
- **Important symbols/configuration:** Captures `res=$(date --resolution)`; computes fractional precision length after trimming trailing zeros; compares with width of `date +%-N`.
- **Dependencies:** `date`, `sed`, `wc`, harness.
- **Integration role:** Tests new-ish resolution-reporting interface and formatter agreement on effective subsecond precision.
- **Risks:** `wc -c` newline counting assumptions can be fragile; relies on consistent formatting of `--resolution`.
- **Study notes:** Useful probe for clock granularity exposure and formatting contract alignment.

