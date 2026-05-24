# Research: sources/base-system/sudo/lib/iolog/regress/iolog_timing/check_iolog_timing.c

Source group: `group-008270-2b1dfaafb4c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/lib/iolog/regress/iolog_timing/check_iolog_timing.c`

**Purpose**
- Regression test binary for sudo iolog timing helpers.
- Verifies two behaviors:
  - Parsing delay strings into `struct timespec` (`iolog_parse_delay`).
  - Scaling/clamping delays (`iolog_adjust_delay`).

**Important Symbols / Configuration**
- `parse_delay_tests[]`: table-driven cases for fractional-second parsing, including:
  - nanosecond clamping (`10.99999999999` -> `999999999` nsec),
  - microsecond-to-nanosecond expansion,
  - simple decimal forms (`10.9`, `10.0`).
- `test_parse_delay(...)`:
  - Calls `iolog_parse_delay(input, &delay, ".")`.
  - Checks returned pointer equals expected next field (`"X"`), then validates `tv_sec`/`tv_nsec`.
- `adjust_delay_tests[]`: table-driven cases for scaling (`2.0`, `3`, `0.5`) and optional max cap.
- `test_adjust_delay(...)`:
  - Calls `iolog_adjust_delay(&in_delay, max_or_NULL, scale_factor)`.
  - Uses `sudo_timespecisset` and `sudo_timespeccmp` for cap/comparison logic.
- `main(...)`:
  - Handles only `-v` (ignored), runs both test groups, prints summary, exits with error count.

**Dependencies**
- Sudo internal headers/utilities:
  - `sudo_iolog.h` (timing APIs under test),
  - `sudo_util.h` / `sudo_fatal.h` / `sudo_compat.h`,
  - helpers/macros like `nitems`, `sudo_warnx`, `sudo_timespeccmp`, `sudo_timespecisset`, `initprogname`, `getprogname`.
- Standard C/POSIX:
  - `stdio.h`, `stdlib.h`, `string.h`, `time.h`, `unistd.h`.

**Integration Role**
- Part of `lib/iolog/regress` test coverage.
- Acts as a focused guard against timing-format and replay-speed regressions in sudo I/O logging/replay logic.

**Risks / Gaps**
- Positive-path heavy: no explicit malformed-input tests for `iolog_parse_delay`.
- Uses exact expected rounding/truncation outcomes; if implementation semantics intentionally evolve, tests may become brittle.
- `-v` accepted but unused, so no per-test diagnostics mode.
- Returns raw error count as process exit code; large counts could truncate in some shells/CI conventions (minor here due to small suite).

**Study Notes**
- The parser contract includes returning a pointer to the next field after delay parsing, not just filling `timespec`.
- Delay scaling tests illustrate normalization across sec/nsec boundaries and max-delay clamping behavior.
- Useful anchor when tracing replay timing behavior from iolog file format into runtime scheduling.

