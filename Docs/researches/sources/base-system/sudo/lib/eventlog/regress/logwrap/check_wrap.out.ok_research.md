# Research: sources/base-system/sudo/lib/eventlog/regress/logwrap/check_wrap.out.ok

Source group: `group-008253-a273235eff31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/logwrap/check_wrap.c`

- **Purpose:** Small regression test driver for eventlog line-wrapping behavior. It reads paired lines (log record + wrap-length spec), invokes `eventlog_writeln()`, and prints formatted output for comparison against a golden file.
- **Important symbols/config:**
  - `#define SUDO_ERROR_WRAP 0`: forces a specific compile-time path in included sudo headers for this test binary.
  - `usage()`: enforces `check_wrap [-v] inputfile`.
  - `main()`: parses input, tokenizes wrap specs by `,`, supports single length (`80`) and ranges (`60-80`), then iterates each length.
  - `eventlog_writeln(stdout, lines[0], strlen(lines[0]), len)`: core function under test.
  - `sudo_strtonum(...)` + `errstr`: validated numeric parsing with fatal-on-error behavior.
- **Dependencies:** Standard C I/O/string/unistd + sudo internal APIs: `sudo_eventlog.h`, `sudo_fatal.h`, `sudo_util.h`, compatibility/plugin headers.
- **Integration role:** Test utility in `lib/eventlog/regress/logwrap`; expected to be run by regression harness with `.in` fixture and compared to `.out.ok`.
- **Risks/edge cases:**
  - Fixed buffer `lines[2][2048]`: very long input lines are truncated silently by `fgets`.
  - Odd number of lines in input leaves trailing unpaired record untested.
  - Range loop `while (len <= maxlen)` could be huge for large ranges (runtime blowup).
  - `lineno` increments on second-line parse only; error line references correspond to spec lines, not physical file lines.
- **Study notes:** Good reference for how sudo expects wrap widths, including `len==0` meaning “wrap disabled,” and how breakpoints are intended to move at token/separator boundaries.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/logwrap/check_wrap.in`

- **Purpose:** Regression fixture input consumed by `check_wrap.c`.
- **Important content/config:**
  - Two test records; each record is:
    1. A full sudo-style log message with multiple `;`-delimited fields.
    2. Wrap spec list: `0,60-80,120,140`.
  - `0` explicitly tests no wrapping; `60-80` stress-tests boundary transitions; larger widths test near/unwrapped output.
- **Dependencies:** Parsed by the exact format logic in `check_wrap.c` (alternating lines, comma-separated tokens, optional `-` range).
- **Integration role:** Defines deterministic wrap scenarios that generate the expected output in `check_wrap.out.ok`.
- **Risks:** Format is strict; blank/misaligned lines or malformed ranges will fatal out in parser.
- **Study notes:** Useful template for adding new wrap regression cases; keep pair structure and include both tight and loose wrap widths.

## FILE: `sources/base-system/sudo/lib/eventlog/regress/logwrap/check_wrap.out.ok`

- **Purpose:** Golden expected output for regression comparison.
- **Important content/config:**
  - Includes marker lines (`# word wrap ...`) emitted by the test driver.
  - Shows exact wrapped text for every requested width, including indentation of continuation lines.
  - Demonstrates width-sensitive breakpoint shifts across semicolon-separated fields and command arguments.
- **Dependencies:** Must match byte-for-byte what `check_wrap.c` + `eventlog_writeln()` produce for `check_wrap.in`.
- **Integration role:** Baseline oracle for CI/regression detection of behavior changes in eventlog wrapping logic.
- **Risks:**
  - Highly brittle to intentional formatting changes in `eventlog_writeln()` (indentation, break preference, spacing).
  - Locale/encoding assumptions are implicit (ASCII-like widths); non-ASCII width behavior is not covered.
- **Study notes:** This file effectively documents current wrapping policy; diffing it after changes is the fastest way to detect subtle wrap regressions.

