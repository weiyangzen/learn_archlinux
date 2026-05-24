# Research: sources/base-system/findutils/tests/xargs/conflicting_opts.sh

Source group: `group-002096-45cd3097ed99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [conflicting_opts.sh](/home/sansha/Github/learn_archlinux/sources/base-system/findutils/tests/xargs/conflicting_opts.sh)
- **Purpose:** Validates `xargs` behavior for mutually exclusive options (`--max-args/-n`, `--max-lines/-l/-L`, `--replace/-I/-i`): last conflicting option should win, with warnings for overridden prior class selections.
- **Important symbols/config:**
  - `WARNFMT`: expected warning template.
  - `str4opt`, `lopt4opt`: map option spellings to canonical groups/long options.
  - `gen_err`: reconstructs expected warning text (mirrors `warn_mutually_exclusive` in `xargs.c`).
  - `test_xargs`: computes expected stdout/stderr, runs actual invocation, compares outputs.
  - Input fixture `in` with 3 lines of tokens.
- **Dependencies:** test harness from `tests/init.sh` (`print_ver_`, `compare`, `framework_failure_`, `Exit`), external `xargs`, `sed`, POSIX shell.
- **Integration role:** Regression coverage for option-precedence and diagnostic stability; ensures behavior matches user-visible warning semantics across short/long aliases and multi-option chains.
- **Risks:** String-coupled to exact warning wording/prefix; locale/output format changes can break test. Relies on `sed` normalization for leading path/prefix differences.
- **Study notes:** The test intentionally distinguishes “same option family repeated” (no warning) vs “family switch” (warning), and includes a historical edge case `-I_ -n1` that must stay warning-free.

### [test-sigusr.c](/home/sansha/Github/learn_archlinux/sources/base-system/findutils/tests/xargs/test-sigusr.c)
- **Purpose:** Verifies `xargs` handling of `SIGUSR1`/`SIGUSR2` under three startup conditions: inherited ignored, inherited caught (no `-P`), and inherited caught with `-P`.
- **Important symbols/config:**
  - `run_xargs(option,opt_arg,send_signal)`: forks/execs `xargs`, waits until spawned command touches a flag file, sends signal, captures exit/signal status.
  - `verify_signal_ignored`, `verify_signal_is_fatal`, `verify_signal_is_nonfatal_with_p`: encode expected outcomes.
  - `set_close_on_exec` + pipe: detects successful `execvp`.
  - `wait_for_flagfile`: synchronization point for “xargs has launched command”.
- **Dependencies:** POSIX process/signal APIs (`fork`, `execvp`, `kill`, `waitpid`, `sigaction`, `mkdtemp`, `stat`), gnulib `error()`, runtime `xargs` in `PATH`.
- **Integration role:** Behavioral contract test for signal disposition semantics, especially `-P` mode where `SIGUSR*` should be nonfatal to control parallelism.
- **Risks:** `wait_for_flagfile` loops indefinitely (no timeout), so hangs are possible if child command never touches file. Timing/synchronization assumptions may be flaky on heavily loaded systems.
- **Study notes:** Test isolates `xargs` startup semantics by controlling parent signal disposition before fork; this is specifically about inherited dispositions, not arbitrary runtime handler changes.

### [verbose-quote.sh](/home/sansha/Github/learn_archlinux/sources/base-system/findutils/tests/xargs/verbose-quote.sh)
- **Purpose:** Checks that `xargs -t` prints a safely quoted command line for problematic arguments (space, double quote, single quote, newline).
- **Important symbols/config:**
  - Creates executable `./my command` (path contains space) to force quoting needs.
  - Uses NUL-separated input with `xargs -0 -I{}`.
  - `experr` captures expected verbose trace quoting form, including newline represented as `'40'$'\n''0'`.
  - `expout` validates actual executed argument values remain correct.
- **Dependencies:** test harness (`tests/init.sh`, `fu_path_prepend_`, `compare`, `Exit`), POSIX shell utilities, `xargs`.
- **Integration role:** Guards UI/debug-output correctness of `-t` and ensures trace output is both shell-safe and faithful to executed argv.
- **Risks:** Sensitive to quoting-style changes in `xargs -t` formatting; even semantically equivalent quoting could fail test if textual form differs.
- **Study notes:** Script explicitly avoids `$'\n'` input construction due to `dash` limitations, but still expects ANSI-C style fragment in `-t` output, reflecting `xargs`’ own quoting renderer rather than shell parsing.

