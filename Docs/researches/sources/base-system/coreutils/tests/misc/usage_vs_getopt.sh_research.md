# Research: sources/base-system/coreutils/tests/misc/usage_vs_getopt.sh

Source group: `group-001200-43715eca1230`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/coreutils/tests/misc/arch.sh`
- **Purpose:** Verifies `arch` output matches `uname -m`, including `arch --`.
- **Important symbols/config:** `path_prepend_ ./src`, `print_ver_ arch`, `compare exp out`, `Exit $fail`.
- **Dependencies:** test harness from `tests/init.sh`; external `uname`.
- **Integration role:** Basic conformance check for architecture-reporting utility behavior.
- **Risks/study notes:** Assumes host `uname -m` is canonical reference; minimal coverage (only normal/`--` invocation).

## FILE: `sources/base-system/coreutils/tests/misc/basename.pl`
- **Purpose:** Regression/behavior matrix for `basename` parsing, suffix stripping, multi-arg mode, `-z`.
- **Important symbols/config:** `@Tests` table; dynamic `//` behavior via `File::stat`; newline post-processing for expected `OUT`.
- **Dependencies:** Perl `run_tests` harness; locale forced to `C`.
- **Integration role:** Encodes edge semantics (root paths, empty strings, suffix rules, NUL-terminated output).
- **Risks/study notes:** Relies on platform-specific `//` inode/device semantics; test matrix is strong but only at CLI-output layer.

## FILE: `sources/base-system/coreutils/tests/misc/close-stdin.sh`
- **Purpose:** Ensures stdin-reading programs fail gracefully when stdin is pre-closed.
- **Important symbols/config:** Reader command manifest, join with `$built_programs`, regex check for `$EBADF`.
- **Dependencies:** `getlimits_`, `join/sort`, harness vars (`$built_programs`, `$EBADF`).
- **Integration role:** Cross-utility robustness test for bad file descriptor handling on input.
- **Risks/study notes:** Diagnosis text pattern-based; platform/libc differences in errno wording can affect brittleness.

## FILE: `sources/base-system/coreutils/tests/misc/close-stdout.sh`
- **Purpose:** Validates behavior when stdout is closed (success for silent commands, failure for output-producing commands).
- **Important symbols/config:** gated checks with `/dev/stdout` writability and `/dev/full`; `returns_ 1`.
- **Dependencies:** coreutils test helpers, `/dev/full`, `/dev/stdout`.
- **Integration role:** Exercises `close_stdout`-related paths across multiple commands.
- **Risks/study notes:** Contains platform caveats (HP-UX note); effectiveness depends on fd semantics and device support.

## FILE: `sources/base-system/coreutils/tests/misc/coreutils.sh`
- **Purpose:** Tests multicall `coreutils` binary dispatch and invalid-program diagnostics.
- **Important symbols/config:** symlink `blah` to `coreutils`, `--coreutils-prog=yes`, `$unset_command`, expected unknown-program error text.
- **Dependencies:** multicall build must exist; harness helpers.
- **Integration role:** Guards argv/program-name routing behavior in multicall mode.
- **Risks/study notes:** Skips cleanly when multicall disabled; strict error-message matching can be localization-sensitive (mitigated by harness defaults).

## FILE: `sources/base-system/coreutils/tests/misc/dircolors.pl`
- **Purpose:** Validates `dircolors` parsing, shell-output modes, TERM/COLORTERM matching, option-conflict errors.
- **Important symbols/config:** `@Tests` with `IN/OUT/ERR/EXIT`; `--print-ls-colors`; conflict cases `-p` vs `--print-ls`.
- **Dependencies:** Perl harness `run_tests`; locale forced `C`.
- **Integration role:** Coverage of config parser + output-format contract.
- **Risks/study notes:** Exact escape/quoting expectations are shell-format specific; comments warn about always using `-b` except targeted exceptions.

## FILE: `sources/base-system/coreutils/tests/misc/dirname.pl`
- **Purpose:** Comprehensive path decomposition checks for `dirname`.
- **Important symbols/config:** `@Tests`; `//` normalization computed via `stat('/')` vs `stat('//')`; output newline normalization.
- **Dependencies:** Perl `File::stat`, `run_tests`.
- **Integration role:** Captures POSIX-ish and GNU edge cases (root, empty, repeated slashes, multi-arg output order).
- **Risks/study notes:** Platform-specific double-slash semantics explicitly handled.

## FILE: `sources/base-system/coreutils/tests/misc/echo.sh`
- **Purpose:** Behavioral tests for GNU `echo` escapes/options, including POSIXLY_CORRECT mode.
- **Important symbols/config:** `prog='env echo'`, escape matrix (`\x`, `\e`, octal), `\c` termination, POSIXLY_CORRECT cases.
- **Dependencies:** `od`, `tr`, test harness.
- **Integration role:** Prevents regressions in historically tricky `echo` parsing differences vs `printf`.
- **Risks/study notes:** `echo` semantics are shell-sensitive; script avoids shell builtin ambiguity via `env echo`.

## FILE: `sources/base-system/coreutils/tests/misc/false-status.sh`
- **Purpose:** Ensures `false` remains nonzero even with `--help/--version`; `true` fails if writing help/version fails.
- **Important symbols/config:** `returns_ 1 env false ...`; `/dev/full` gated checks for `true`.
- **Dependencies:** `/dev/full` for output-failure branch.
- **Integration role:** Exit-status contract and error-propagation validation.
- **Risks/study notes:** Partial coverage without `/dev/full`.

## FILE: `sources/base-system/coreutils/tests/misc/getopt_vs_usage.sh`
- **Purpose:** Verifies options defined in source `long_options` are documented in `--help`.
- **Important symbols/config:** `getopts()/shortopts()/longopts()` parse `src/$prog.c`; built-program filtering; special `ginstall->install`.
- **Dependencies:** GNU `sed/grep/cut`, source tree availability.
- **Integration role:** Static-vs-runtime consistency guard (option parser declarations vs help text).
- **Risks/study notes:** Heuristic source parsing can miss multiline/atypical definitions; deliberately ignores deprecated/obsolescent markers.

## FILE: `sources/base-system/coreutils/tests/misc/invalid-opt.pl`
- **Purpose:** Exercises invalid-option handling for every built utility.
- **Important symbols/config:** per-program `%exit_status`, `%expected_out`, `%expected_err`; normalization `ERR_SUBST`.
- **Dependencies:** `$ENV{built_programs}`, Perl harness `run_tests`.
- **Integration role:** Broad contract test for consistent diagnostics and return codes.
- **Risks/study notes:** Duplicate `test` key in `%exit_status` suggests overwrite behavior; script intentionally tolerates getopt wording differences.

## FILE: `sources/base-system/coreutils/tests/misc/io-errors.sh`
- **Purpose:** Checks many writer commands diagnose write failures (`/dev/full`, closed stdout, closed pipe).
- **Important symbols/config:** curated writer list + `$generic` tag; error regex `$ENOSPC|$EBADF`; musl-specific relaxation; `timeout`.
- **Dependencies:** `/dev/full`, `$SHELL`, `$built_programs`, `getlimits_`.
- **Integration role:** Central cross-program I/O error robustness suite.
- **Risks/study notes:** Timing/timeout and buffering behavior can vary; message matching allows generic fallback to reduce flakiness.

## FILE: `sources/base-system/coreutils/tests/misc/kill.sh`
- **Purpose:** Validates `kill` argument rules, signal-name/number mapping, listing modes, RT signal visibility.
- **Important symbols/config:** combinations `-l/-t/-s`, `-0`, `-n0`, case sensitivity (`-Cont` vs `-cont`), status-to-signal mapping.
- **Dependencies:** `seq`, shell arithmetic/`expr`, env vars `SIGRTMIN/SIGRTMAX` from harness.
- **Integration role:** Regression coverage for GNU+bash compatibility and POSIX signal handling semantics.
- **Risks/study notes:** Signal set and numbering are OS-dependent; script intentionally computes bounds dynamically.

## FILE: `sources/base-system/coreutils/tests/misc/mknod.sh`
- **Purpose:** Ensures `mknod`, `mkfifo`, and `mkdir -m` honor explicit mode under restrictive `umask`.
- **Important symbols/config:** `umask 777`; numeric and symbolic mode checks via `ls -dgo | cut -b-10`.
- **Dependencies:** FIFO support (`mkfifo_or_skip_`), filesystem mode behavior.
- **Integration role:** Permission semantics regression test.
- **Risks/study notes:** Accepts setgid variant for directory mode; parsing `ls` text can be locale/implementation-sensitive.

## FILE: `sources/base-system/coreutils/tests/misc/nohup.sh`
- **Purpose:** Extensive `nohup` behavior validation across tty/non-tty, redirection combinations, failure paths, and exit codes.
- **Important symbols/config:** conditional expectations based on `test -t`; `/dev/full` fatal advisory test; POSIXLY_CORRECT status difference.
- **Dependencies:** controlling tty availability, `/dev/full`, harness errno vars.
- **Integration role:** High-value regression suite for historically subtle nohup UX and error semantics.
- **Risks/study notes:** Many branches are environment-dependent; some diagnostic comparisons intentionally disabled due to platform variation.

## FILE: `sources/base-system/coreutils/tests/misc/option-aliases.sh`
- **Purpose:** Validates aliased long options (same val/behavior group) all function.
- **Important symbols/config:** parse each `src/*.c` `long_options[]`; group repeated definitions (`uniq --all-repeated=separate -f3`); execute `$cmd $opts --version`.
- **Dependencies:** GNU `sed`, `uniq` features, source layout.
- **Integration role:** Prevents stale/broken long-option aliases.
- **Risks/study notes:** Parser is heuristic and format-dependent; currently restricted to GNU `sed`.

## FILE: `sources/base-system/coreutils/tests/misc/pathchk.sh`
- **Purpose:** Regression tests for `pathchk` failure statuses and `-P/-p` handling.
- **Important symbols/config:** `skip_if_root_`; expected nonzero for invalid/inaccessible paths and empty args.
- **Dependencies:** permission model (non-root), harness helpers.
- **Integration role:** Guards correctness of path portability/validation error behavior.
- **Risks/study notes:** Simple targeted cases; limited positive-path coverage.

## FILE: `sources/base-system/coreutils/tests/misc/printenv.sh`
- **Purpose:** Validates `printenv` equivalence to `env`, variable lookup semantics, ordering, exit status, and non-standard names.
- **Important symbols/config:** filters `_`/`LD_PRELOAD`; ENV_TEST interference skip; `env -- -a=b printenv -- -a`.
- **Dependencies:** shell/env behavior, harness compare utilities.
- **Integration role:** Ensures predictable environment querying semantics.
- **Risks/study notes:** Environment contamination can force skip; explicitly documents newline-in-value observability limitation.

## FILE: `sources/base-system/coreutils/tests/misc/read-errors.sh`
- **Purpose:** Ensures reader commands detect read failures and report errno; also verifies read syscall participation via `strace` fault injection.
- **Important symbols/config:** command manifest with `$count`/`$FIXME_count` tags; count-of-errors verification; `strace -e fault=all:error=EIO`.
- **Dependencies:** `uses_strace_`, unreadable dir behavior, `$built_programs`.
- **Integration role:** Broad negative-path read robustness and layering test.
- **Risks/study notes:** Heavy environment dependence (strace support, kernel/libc behavior); some known FIXME-count exceptions.

## FILE: `sources/base-system/coreutils/tests/misc/realpath.sh`
- **Purpose:** Comprehensive `realpath` option/semantics validation (`-P/-L/-s/-m/-e/-E`, relative modes, `//` handling).
- **Important symbols/config:** directory/symlink fixture setup; `double_slash` determined from stat identity; many exact-string assertions.
- **Dependencies:** `stat`, `ln`, `/dev` presence.
- **Integration role:** Core semantic contract for canonicalization and relative path emission.
- **Risks/study notes:** Strongly platform-sensitive around `//` and filesystem semantics; deliberately branches on observed behavior.

## FILE: `sources/base-system/coreutils/tests/misc/responsive.sh`
- **Purpose:** Confirms selected stdin-processing utilities emit output promptly (line responsiveness), not only at EOF.
- **Important symbols/config:** `stdbuf -oL` wrapping, FIFOs `in/hold`, `retry_delay_ nonempty`.
- **Dependencies:** functional `stdbuf`, safe build-dir pathname, FIFO support.
- **Integration role:** Detects buffering regressions that harm interactive/streaming UX.
- **Risks/study notes:** Timing-sensitive; uses retries to reduce flakiness.

## FILE: `sources/base-system/coreutils/tests/misc/selinux.sh`
- **Purpose:** Tests SELinux context options/behavior in `chcon`, `cp`, `mv`, `ls`, `stat`.
- **Important symbols/config:** `require_root_`, `require_selinux_`, `ctx` with optional MLS suffix; enforcing-mode invalid-context check.
- **Dependencies:** SELinux-enabled system, root, `mcstransd` state.
- **Integration role:** Security-context preservation and inspection contract test.
- **Risks/study notes:** Highly environment-specific; skip logic prevents false failures where SELinux features unavailable.

## FILE: `sources/base-system/coreutils/tests/misc/sleep.sh`
- **Purpose:** Validates `sleep` argument parsing (invalid/valid), large durations, timeout interaction, locale decimal handling.
- **Important symbols/config:** `returns_` for invalid tokens; hex float inputs; FR locale branch with `LOCALE_FR_UTF8`.
- **Dependencies:** `timeout`, locale availability, `LDBL_MAX`.
- **Integration role:** Numeric parser robustness and standards/locale correctness.
- **Risks/study notes:** Small-timeout tests inherently timing-sensitive; script minimizes false positives with conservative patterns.

## FILE: `sources/base-system/coreutils/tests/misc/stdbuf.sh`
- **Purpose:** Exercises `stdbuf` parameter validation and practical buffering effects (`-oL`, `-o0`).
- **Important symbols/config:** unsafe-path skip; FIFO-based producer/consumer timing; `returns_ 125` for internal-usage errors.
- **Dependencies:** preload/stdlib support for `stdbuf`, FIFO, `dd`.
- **Integration role:** Validates one of the central buffering-control tools and its error codes.
- **Risks/study notes:** Some stdin/block-buffer tests intentionally commented as racy/non-portable.

## FILE: `sources/base-system/coreutils/tests/misc/sync.sh`
- **Purpose:** Tests `sync` option constraints and file/fifo operand behavior.
- **Important symbols/config:** invalid combo `--data --file-system`; multi-operand error aggregation; inaccessible-dir errno normalization.
- **Dependencies:** filesystem permissions, FIFO support, optional expensive mode for `-f`.
- **Integration role:** Regression guard for argument-processing and non-blocking behavior on special files.
- **Risks/study notes:** Error text normalization (`EISDIR`→`EACCES`) highlights OS variance.

## FILE: `sources/base-system/coreutils/tests/misc/time-style.sh`
- **Purpose:** Verifies `--time-style` rendering in `du`, `ls`, and `pr` across time zones and format styles.
- **Important symbols/config:** fixed old timestamp (`1970-07-08` UTC), style loop (`full-iso`, `locale`, custom `+...`), expected-output fixtures.
- **Dependencies:** timezone parsing, `touch -d`, stable locale `C`.
- **Integration role:** Cross-command consistency check for time-formatting engine.
- **Risks/study notes:** Very strict golden outputs; sensitive to locale/time formatting differences outside expected environment.

## FILE: `sources/base-system/coreutils/tests/misc/tsort.pl`
- **Purpose:** Validates topological sort output, loop diagnostics, odd-token errors, and argument count checks.
- **Important symbols/config:** `@Tests` include cycle cases (with/without `-w`), POSIX examples, odd-token regression.
- **Dependencies:** Perl harness `run_tests`.
- **Integration role:** Functional correctness for graph ordering and error reporting.
- **Risks/study notes:** Output order in DAGs can vary; tests encode specific expected order for given inputs.

## FILE: `sources/base-system/coreutils/tests/misc/tty-eof.pl`
- **Purpose:** Ensures many stdin-reading commands exit cleanly after a single tty EOF (`^D`) with/without prior input.
- **Important symbols/config:** `Expect` automation, optional `set_tty_eof_char`, `normalize_tty_output`, per-command stderr/exit checks.
- **Dependencies:** Perl `POSIX`, `Expect >=1.11`, pseudo-tty support.
- **Integration role:** Interactive terminal-behavior regression coverage.
- **Risks/study notes:** Fragile across Expect/IO-Tty versions (known comment); environment/tooling prerequisites are significant.

## FILE: `sources/base-system/coreutils/tests/misc/usage_vs_getopt.sh`
- **Purpose:** Ensures options shown in `--help` are actually recognized by parser/getopt.
- **Important symbols/config:** derives unknown-option stderr pattern (`pat`), extracts options from help via `sed`, probes each option with appended `--help`.
- **Dependencies:** consistent error message shape, harness `returns_`.
- **Integration role:** Reverse consistency check of `getopt_vs_usage.sh` (docs/help → parser).
- **Risks/study notes:** Heuristic parsing and pattern matching; includes explicit false-positive exception (`pr/-COLS`).

## FILE: `sources/base-system/coreutils/tests/misc/usage_vs_refs.sh`
- **Purpose:** Verifies options in `--help` have matching references in `doc/coreutils.texi`.
- **Important symbols/config:** `getopts` extractor from help text; command-to-doc alias mapping (`dir/vdir->ls`, hash tools->`cksum`).
- **Dependencies:** built docs source (`doc/coreutils.texi`), help output format.
- **Integration role:** CLI/documentation synchronization test.
- **Risks/study notes:** Regex-based texi lookup may miss unusual macro patterns; `--help/--version` intentionally excluded.

## FILE: `sources/base-system/coreutils/tests/misc/user.sh`
- **Purpose:** Tests user identity commands in user namespace context (`whoami`, `logname`).
- **Important symbols/config:** `unshare -U`; `/proc/sys/kernel/overflowuid`; expected `logname: no login name`.
- **Dependencies:** non-root, user namespaces enabled, procfs overflow uid.
- **Integration role:** Guards namespace-related identity resolution behavior.
- **Risks/study notes:** Kernel/container policy may disable `unshare -U`; glibc behavior differences acknowledged in comment.

## FILE: `sources/base-system/coreutils/tests/misc/warning-errors.sh`
- **Purpose:** Ensures failures while writing warnings to stderr are handled with expected exit behavior.
- **Important symbols/config:** writer manifest of warning-producing commands; rerun with `2>/dev/full`; per-command expected status overrides.
- **Dependencies:** `/dev/full`, sanitizer detection (`sanitizer_build_`), `$built_programs`.
- **Integration role:** Negative-path resilience for non-fatal warning code paths.
- **Risks/study notes:** Distinguishes warning-stream failure from normal operation; env-specific skips for sanitizer builds.

## FILE: `sources/base-system/coreutils/tests/misc/write-errors.sh`
- **Purpose:** Validates prompt diagnosis of write failures for potentially unbounded-output commands.
- **Important symbols/config:** writer manifest; memory guard via `get_min_ulimit_v_`; three failure channels (`/dev/full`, closed stdout, closed pipe).
- **Dependencies:** `/dev/full`, `timeout`, shell, resource limit support.
- **Integration role:** Stress-oriented I/O robustness test complementing `io-errors.sh`.
- **Risks/study notes:** Performance/timing sensitive; relies on error regex and timeout semantics; special-case KSH pipe issue.

## FILE: `sources/base-system/coreutils/tests/misc/xattr.sh`
- **Purpose:** Tests extended-attribute preservation behavior for `cp`, `mv`, `install`.
- **Important symbols/config:** initial probe for xattr-enabled build; `setfattr/getfattr`; same-fs rename vs cross-fs move via `other-fs-tmpdir`.
- **Dependencies:** xattr tools, filesystem xattr support, helper `tests/other-fs-tmpdir`.
- **Integration role:** Filesystem metadata preservation contract testing.
- **Risks/study notes:** Emits warnings instead of hard fail for platform limitations in some branches; cross-filesystem behavior depends on environment support.

## FILE: `sources/base-system/coreutils/tests/misc/xstrtol.pl`
- **Purpose:** Exercises numeric parsing diagnostics (`xstrtol`) through `pr --pages`.
- **Important symbols/config:** oversized integer string (`'9' x 81`), invalid suffix/range cases, exact error strings.
- **Dependencies:** Perl `run_tests`.
- **Integration role:** Focused parser error-message regression coverage.
- **Risks/study notes:** Very strict diagnostic text assertions; locale pinned to `C`.

## FILE: `sources/base-system/coreutils/tests/misc/yes.sh`
- **Purpose:** Validates `yes` correctness across buffer sizes, many-arg mode, write-error diagnostics, and syscall fallbacks.
- **Important symbols/config:** size loop around BUFSIZ-like boundaries; `/dev/full` expected single diagnostic; `strace` ENOSYS/EMFILE injections.
- **Dependencies:** `head`, `paste`, `/dev/full`, `timeout`, `strace`.
- **Integration role:** High-throughput output-path robustness and fallback behavior test.
- **Risks/study notes:** Strace-based syscall injection is environment-dependent; timeouts and kernel features can affect fallback-path observability.

