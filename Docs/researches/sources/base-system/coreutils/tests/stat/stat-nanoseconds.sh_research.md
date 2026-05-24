# Research: sources/base-system/coreutils/tests/stat/stat-nanoseconds.sh

Source group: `group-001224-5e50015bed21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `stat-birthtime.sh`
- **Purpose**: Verifies `stat` reads/report birth time (`%W`) and that birth time remains stable when `atime/mtime/ctime` change.
- **Important symbols/config**: `btime/atime/mtime/ctime` snapshots; `check_timestamps_updated()`; `retry_delay_ ... .07 5` for coarse timestamp filesystems.
- **Dependencies**: `tests/init.sh` (`path_prepend_`, `print_ver_`, `retry_delay_`, `Exit`), `touch`, `stat`.
- **Integration role**: Regression guard for time-field semantics in `stat` formatting and inode timestamp update behavior.
- **Risks**: Time-resolution and filesystem behavior variance; `atime` may be `0`/suppressed, handled explicitly.
- **Study notes**: Good example of resilient timestamp testing via retry loops rather than fixed sleeps.

## `stat-fmt.sh`
- **Purpose**: Exercises `stat --format/-c` parsing and quoting behavior, including `%` edge cases and `%N` with `QUOTING_STYLE`.
- **Important symbols/config**: Loop over trailing-`%` format strings; `QUOTING_STYLE` valid/invalid cases; checks that escaped `%` paths (`%%N`) do not spuriously validate quoting style; `%H/%L` modifier sanity check.
- **Dependencies**: `tests/init.sh` helpers, `seq`, `printf`, `stat`, `compare`, `grep`.
- **Integration role**: Protects CLI/output compatibility and warning behavior across format parsing/quoting code paths.
- **Risks**: Error-message text is asserted exactly (brittle to wording changes); quoting defaults changed historically (v8.25 note).
- **Study notes**: Captures a subtle historical regression: unnecessary `QUOTING_STYLE` validation when `%N` is escaped.

## `stat-hyphen.sh`
- **Purpose**: Confirms `stat -` is treated as filename `-`, while `stat -f -` fails.
- **Important symbols/config**: Expected output file contains literal `-`; `returns_ 1 stat -f - < f`.
- **Dependencies**: `tests/init.sh`, `printf`, `touch`, `stat`, `compare`.
- **Integration role**: Ensures option/operand parsing remains consistent for hyphen edge cases.
- **Risks**: Minimal; mostly parser behavior lock-in.
- **Study notes**: Tiny but high-value compatibility test for command-line conventions.

## `stat-mount.sh`
- **Purpose**: Tests mount-related behavior: `%m` output shape and `stat` operation when `/proc` is hidden/replaced in a new namespace.
- **Important symbols/config**: `stat -c%m .` must be absolute path; `hide_proc()` uses `unshare -rm` and tmpfs mount on `/proc`; special-case `ret=2` fallback.
- **Dependencies**: `tests/init.sh`, `stat`, `unshare`, `mount`, shell namespace support.
- **Integration role**: Hardens `stat` against environment/container namespace oddities and missing `/proc`.
- **Risks**: Highly environment-dependent (permissions/kernel/unshare behavior); Guix-specific segfault avoidance indicates platform fragility.
- **Study notes**: Valuable for containerized/minimal systems where `/proc` assumptions often break tools.

## `stat-nanoseconds.sh`
- **Purpose**: Validates fractional timestamp formatting (`%.Y`, precision/width/flags) for epoch-seconds output.
- **Important symbols/config**: Forces `TZ=UTC0`; sets deterministic timestamp `1970-01-01 18:43:33.023456789`; skips if FS lacks sub-second precision.
- **Dependencies**: `tests/init.sh`, `touch -d`, `ls --full-time`, `grep`, `stat`.
- **Integration role**: Regression suite for numeric formatting engine and nanosecond precision handling.
- **Risks**: Filesystem and toolchain precision differences; relies on exact string formatting.
- **Study notes**: Shows careful test design: early-epoch timestamp reduces leap-second/timezone surprises.

## `stat-printf.pl`
- **Purpose**: Perl-driven table tests for `stat --printf` escape handling, newline semantics, and invalid directive errors.
- **Important symbols/config**: `@ENV{LANGUAGE,LANG,LC_ALL}='C'` for stable diagnostics; `@Tests` matrix with expected `OUT/ERR/EXIT`; compares `--printf` vs `--format` newline behavior.
- **Dependencies**: Perl test harness (`run_tests` from coreutils test infra), `stat`.
- **Integration role**: Centralized spec-like validation of escape parsing and diagnostic paths.
- **Risks**: Exact warning/error-string matching is brittle; Perl note excludes `\v` case.
- **Study notes**: Good reference for expected escape semantics (`\0`, octal, hex, malformed escapes).

## `stat-slash.sh`
- **Purpose**: Verifies trailing slash handling on symlinks and directories.
- **Important symbols/config**: Creates `file`, `dir`, symlinks `link1` (to file) and `link2` (to dir); expects `link1/` failure and specific `%F` type outputs for `link2`, `-L`, and `link2/`.
- **Dependencies**: `tests/init.sh`, `touch`, `mkdir`, `ln -s`, `stat`, `compare`, `returns_`.
- **Integration role**: Prevents pathname-resolution regressions for symlink + trailing slash semantics.
- **Risks**: Some historical platform variance (Solaris 9 comment) around slash/symlink behavior.
- **Study notes**: Encodes POSIX-relevant nuance: trailing slash enforces directory resolution semantics.

