# Research: sources/base-system/coreutils/tests/tail/inotify-rotate-resources.sh

Source group: `group-001227-b763f14de5b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/tail/F-headers.sh`
- Purpose: Regression test that `tail -F` prints per-file headers correctly when files are missing initially and later created.
- Important symbols/configuration: `fastpoll='-s.1 --max-unchanged-stats=1'`, `mode` loop over default and `---disable-inotify`, `tail_re` + `retry_delay_`, `cleanup_`.
- Dependencies: `tests/init.sh` helpers (`retry_delay_`, `fail`, `framework_failure_`), shell tools (`grep`, `sleep`, `kill`).
- Integration role: Guards follow/reopen logic and multi-file header emission across inotify and polling paths.
- Risks: Timing-sensitive; relies on diagnostics text fragments and retry windows.
- Study notes: Good reference for expected header transitions: missing file error, then `==> a <==`, `==> b <==`.

## `sources/base-system/coreutils/tests/tail/F-vs-missing.sh`
- Purpose: Verifies `tail -F missing/file` notices file appearance after missing parent directory is created.
- Important symbols/configuration: `fastpoll`, `mode` dual-path execution, `tail_re='cannot open'` then `tail_re='has appeared'`.
- Dependencies: `mkdir`, subshell write `(cd missing && echo x > file)`, core test harness.
- Integration role: Protects retry/reopen behavior for nested missing paths.
- Risks: Output matching uses broad regex (`cannot open`, `has appeared`) and timing loops.
- Study notes: Historical regression marker: broken before coreutils 8.6.

## `sources/base-system/coreutils/tests/tail/F-vs-rename.sh`
- Purpose: Ensures `tail -F a b` remains correct across `mv a b`, replacement detection, and subsequent writes to both names.
- Important symbols/configuration: `check_tail_output` dual mode (stderr diagnostics vs stdout header+data scan via `tr '\n' @`), checks `inaccessible`, `replaced`, `has appeared`.
- Dependencies: rename semantics (`mv`), harness retry helpers, background process management.
- Integration role: High-value multi-file rename/replacement regression for `-F`.
- Risks: Complex event ordering; brittle if diagnostic strings change.
- Study notes: Encodes several historical bugs (7.5–8.2 and related follow correctness).

## `sources/base-system/coreutils/tests/tail/append-only.sh`
- Purpose: Confirms `tail -f` can follow append-only files.
- Important symbols/configuration: `require_root_`, `chattr +a/-a` probing (`chattr_a_works`), `tail --pid=$pid -f`.
- Dependencies: root privileges, filesystem supporting append-only attrs, `chattr`.
- Integration role: Covers special inode/permission mode handling in follow loops.
- Risks: Environment-heavy; often skipped on unsupported filesystems.
- Study notes: Uses a short-lived `sleep` PID as controlled tail termination.

## `sources/base-system/coreutils/tests/tail/assert-2.sh`
- Purpose: Regression for old uninitialized-memory-read race in `tail -F a foo` when `foo` appears later.
- Important symbols/configuration: `fastpoll`, `tail_re` checks for `x` then `ok ok ok`.
- Dependencies: harness retry infrastructure.
- Integration role: Exercises race-sensitive follow-name creation handling.
- Risks: Historically flaky by platform; still timing-dependent.
- Study notes: Complementary to `assert.sh` with slightly different sequence.

## `sources/base-system/coreutils/tests/tail/assert.sh`
- Purpose: Regression for assertion failure in follow-by-name path when inode/dev pairs are reused.
- Important symbols/configuration: uses `--follow=name`, removes and recreates `foo`, checks `No such file` then recreated content.
- Dependencies: harness + shell filesystem ops.
- Integration role: Protects non-`-F` follow-name state-machine correctness.
- Risks: Diagnostic-based checks and race windows.
- Study notes: Documents very old crash in textutils-2.0.

## `sources/base-system/coreutils/tests/tail/basic-seek.sh`
- Purpose: Validates non-follow seek/read stability (`tail -n200`) on moderately large input.
- Important symbols/configuration: generate 1K lines with `yes|head`; assert line count via `wc -l`.
- Dependencies: `yes`, `head`, `wc`.
- Integration role: Simple crash/regression guard for core seek path (comment cites v9.8 exit 139).
- Risks: Minimal; deterministic.
- Study notes: Fast sanity test for recent seek fix.

## `sources/base-system/coreutils/tests/tail/big-4gb.sh`
- Purpose: Regression for `tail -cN` correctness on files at/over 4 GiB boundary.
- Important symbols/configuration: sparse file creation with `dd bs=1 seek=4294967288`, verify `tail -c1` returns last byte.
- Dependencies: large-file support, `dd`, `tr`, `compare`; marked `expensive_`.
- Integration role: Guards 32-bit offset overflow class bugs.
- Risks: May skip on filesystems lacking sparse/large-file support.
- Study notes: Confirms exact edge at `2^32`.

## `sources/base-system/coreutils/tests/tail/debug.sh`
- Purpose: Tests `tail --debug` mode-selection messages (blocking/polling/notification).
- Important symbols/configuration: `grep_timeout_`, `timeout`, `require_strace_`, conditional inotify branch, `---disable-inotify`.
- Dependencies: `strace`, inotify-capable kernel for full coverage.
- Integration role: Verifies user-visible debug diagnostics track actual mode decisions.
- Risks: Environment-dependent; debug message text coupling.
- Study notes: Nice map of mode semantics: `-f /dev/null` vs `-F` vs inotify-enabled regular file.

## `sources/base-system/coreutils/tests/tail/descriptor-vs-rename.sh`
- Purpose: Ensures `tail -f a` (descriptor follow) keeps following file content after rename to `b`.
- Important symbols/configuration: checks initial `x`, rename, then appended `y` in renamed file.
- Dependencies: harness retry loop and rename behavior.
- Integration role: Distinguishes descriptor semantics from name semantics.
- Risks: Timing around startup/read.
- Study notes: Regression window noted for 7.5–8.23.

## `sources/base-system/coreutils/tests/tail/end-of-device.sh`
- Purpose: Confirms `tail -c` seeks relative to end of block device correctly.
- Important symbols/configuration: root/local-dir requirements, device discovery via `df`, size via `blockdev --getsize64`, compare `-c 1024` vs computed `-c +offset`.
- Dependencies: root access, block device visibility, `blockdev`, `cmp`.
- Integration role: Tests non-regular-file seek correctness.
- Risks: Highly environment-specific and privilege-dependent.
- Study notes: Verifies offset math path for raw devices.

## `sources/base-system/coreutils/tests/tail/flush-initial.sh`
- Purpose: Regression that inotify-based `tail -f` flushes initial buffered output before blocking.
- Important symbols/configuration: `tail -f in > out &`, `retry_delay_` polling `test -s out`.
- Dependencies: harness retry helper.
- Integration role: Covers startup flush behavior in follow loop.
- Risks: Timing-sensitive on loaded systems.
- Study notes: Minimal test focused purely on flush visibility.

## `sources/base-system/coreutils/tests/tail/follow-name.sh`
- Purpose: Verifies `--follow=name` does not imply `--retry`, and exits appropriately when file disappears.
- Important symbols/configuration: expected stderr fixture, removal of optional inotify warning line, second loop checking exit status after rename.
- Dependencies: `timeout`, `sed`, harness compares/returns.
- Integration role: Enforces CLI semantic separation (`--follow=name` vs `-F`/`--retry`).
- Risks: Diagnostic text dependence; race around short sleep.
- Study notes: Includes regression for 8.34–9.5 indefinite wait/incorrect success.

## `sources/base-system/coreutils/tests/tail/follow-stdin.sh`
- Purpose: Tests `tail -f -` behavior across normal stdin, closed stdin, and tty-related warning handling.
- Important symbols/configuration: mode loop, checks no stderr for normal case, closed-stdin expects `cannot fstat` + `no files remaining`, tty block for warning behavior.
- Dependencies: terminal availability for last subtest, harness retry/compare.
- Integration role: Ensures stdin follow path is robust and diagnostics are correct.
- Risks: TTY-dependent branch may skip; timing for background tail.
- Study notes: Tracks fixes around UBSAN UMR and spurious warnings.

## `sources/base-system/coreutils/tests/tail/inotify-dir-recreate.sh`
- Purpose: Ensures `tail -F` falls back from inotify to polling when watched directory is removed, then resumes when recreated.
- Important symbols/configuration: `require_inotify_supported_`, `--debug`, expected full transcript in `exp`.
- Dependencies: inotify support, debug output stability.
- Integration role: Validates dynamic mode transition and recovery path.
- Risks: Sensitive to exact diagnostic lines and ordering.
- Study notes: Strong end-to-end state-machine assertion (notification -> inaccessible -> polling -> appeared).

## `sources/base-system/coreutils/tests/tail/inotify-hash-abuse.sh`
- Purpose: Reproduces an old abort in inotify-enabled `tail -F` related to internal hash behavior.
- Important symbols/configuration: magic `n=9`, `tail -qF $(seq $n)`, rename then recreate file `1`, `kill -0` liveness check.
- Dependencies: harness retry loops, multi-file setup.
- Integration role: Guards internal watch-tracking/hash consistency under churn.
- Risks: Implicitly tied to historical internals; still valid as crash/liveness regression.
- Study notes: Comment explicitly calls out `tail.c`/`hash.c` coupling.

## `sources/base-system/coreutils/tests/tail/inotify-hash-abuse2.sh`
- Purpose: Variant crash-resistance test without hardcoded watch count.
- Important symbols/configuration: 200 iterations of `touch g; mv g f` while `tail -F f` runs.
- Dependencies: filesystem rename semantics.
- Integration role: Stress-tests watch replacement path for abort-free operation.
- Risks: Could be flaky on very slow systems if process exits for unrelated reasons.
- Study notes: Pure liveness test (`kill -0`) rather than output-content test.

## `sources/base-system/coreutils/tests/tail/inotify-only-regular.sh`
- Purpose: Verifies inotify is not used for non-regular/non-fifo targets (`/dev/null`).
- Important symbols/configuration: `require_inotify_supported_`, `strace -e inotify_add_watch`, assert no inotify syscall.
- Dependencies: `strace`, inotify-capable build.
- Integration role: Protects mode-selection safety and avoids invalid watch attempts.
- Risks: Depends on syscall tracing availability.
- Study notes: Complements debug-mode tests with syscall-level evidence.

## `sources/base-system/coreutils/tests/tail/inotify-race.sh`
- Purpose: Reproduces race where appended data between initial EOF read and inotify watch setup could be missed indefinitely.
- Important symbols/configuration: gdb breakpoint at `tail_forever_inotify` source line, inject append during stop, consume `tail.out`.
- Dependencies: `gdb`, inotify support, ability to breakpoint compiled `tail`.
- Integration role: Deep race regression at implementation boundary.
- Risks: Very environment-sensitive; numerous skip paths; potential flakiness.
- Study notes: Uses `sleep` PID instead of `timeout` due to SIGCONT/gdb interaction issues.

## `sources/base-system/coreutils/tests/tail/inotify-race2.sh`
- Purpose: Similar to `inotify-race.sh`, but tests file replacement (`-F`) during pre-watch window.
- Important symbols/configuration: gdb breakpoint, `mv file.new file` while paused, then verify output not empty.
- Dependencies: gdb/inotify/source path mapping.
- Integration role: Regression for replacement race (old descriptor incorrectly fstat’d).
- Risks: Same debugger fragility and timing sensitivity as race1.
- Study notes: Comment narrows affected versions (7.5–8.23).

## `sources/base-system/coreutils/tests/tail/inotify-rotate-resources.sh`
- Purpose: Checks `tail -F` does not leak inotify watches across rotations.
- Important symbols/configuration: `strace` captures `inotify_add_watch` and `inotify_rm_watch`, two-iteration loop, rename detection.
- Dependencies: local FS, inotify build, `strace`, long timeout.
- Integration role: Resource-lifecycle regression (watch cleanup correctness).
- Risks: Can skip when inotify unavailable/exhausted; diagnostic-dependent.
- Study notes: Practical example of validating resource hygiene via syscall traces.

## `sources/base-system/coreutils/tests/tail/inotify-rotate.sh`
- Purpose: Stress test that `tail -F` handles rotation reliably under repeated iterations.
- Important symbols/configuration: 50-loop cycle with `mv x k`, wait for rename diagnostic and appended `ok`.
- Dependencies: harness retry logic; inotify optional (`expensive_` fallback when absent).
- Integration role: High-frequency regression for racey rotate path.
- Risks: Timeouts under heavy load; comments acknowledge intermittent rarity.
- Study notes: Good baseline long-loop stability check.

## `sources/base-system/coreutils/tests/tail/overlay-headers.sh`
- Purpose: Ensures no redundant headers when multiple inotify events accumulate while `tail` is stopped.
- Important symbols/configuration: `setsid`, `SIGSTOP/SIGCONT`, line-count based assertions (`countlines_`, `wait4lines_`), expected total 13 lines.
- Dependencies: process-group control (`setsid`, `ps`), signal semantics.
- Integration role: Validates deduplication/coalescing behavior of event handling.
- Risks: Signal/process-state timing, environmental noise from inotify fallback messages.
- Study notes: Clever controlled suspension to force overlapping event batch.

## `sources/base-system/coreutils/tests/tail/pid-pipe.sh`
- Purpose: Verifies `tail -f --pid=PID fifo` exits promptly even with no writer or silent writer.
- Important symbols/configuration: FIFO setup, `silent_writer` holding pipe open, timeout-based responsiveness checks.
- Dependencies: `mkfifo`, process control, harness `returns_`.
- Integration role: Guards responsiveness of PID death checks in blocking pipe scenarios.
- Risks: FIFO open synchronization needs retries (`writer-ready` marker).
- Study notes: Distinguishes absent-writer vs idle-writer cases.

## `sources/base-system/coreutils/tests/tail/pid.sh`
- Purpose: Comprehensive tests for `--pid` semantics (alive/dead PID, multiple PIDs, fast exit).
- Important symbols/configuration: `getlimits_` gives `PID_T_MAX`; mode loop default/disable-inotify; timeout assertions.
- Dependencies: harness limit helpers and process creation.
- Integration role: Core lifecycle behavior for follow termination conditions.
- Risks: Potential false skip if `PID_T_MAX` unexpectedly live.
- Study notes: Also checks `--pid` is polled even with large `-s10`.

## `sources/base-system/coreutils/tests/tail/pipe-f.sh`
- Purpose: Ensures `tail -f` does not hang in several pipe/closed-output/SIGPIPE cases.
- Important symbols/configuration: POSIX `echo | tail -f` cases, downstream `head` EPIPE scenarios, SIGPIPE disposition variants.
- Dependencies: `head`, `test`, SIGPIPE behavior (`trap_sigpipe_or_skip_`), host OS branch for AIX.
- Integration role: Robustness for pipe-mode exit conditions and broken pipe handling.
- Risks: Platform-specific signal/write semantics.
- Study notes: Documents multiple historical hangs fixed by v8.28.

## `sources/base-system/coreutils/tests/tail/pipe-f2.sh`
- Purpose: Confirms `tail -f fifo` continues tailing (does not exit after first read).
- Important symbols/configuration: FIFO, initial write/read check, `kill -0` to assert tail still running.
- Dependencies: FIFO support and harness retry.
- Integration role: Baseline FIFO-follow indefinite behavior.
- Risks: Minor timing race on first output.
- Study notes: Complements `pipe-f.sh` which focuses on non-hang/termination cases.

## `sources/base-system/coreutils/tests/tail/proc-ksyms.sh`
- Purpose: Regression for historical segfault when tailing `/proc/ksyms`.
- Important symbols/configuration: conditional `test -r /proc/ksyms` then `tail > /dev/null`.
- Dependencies: Linux proc entry availability.
- Integration role: Legacy procfs safety smoke test.
- Risks: Often no-op on systems without readable `/proc/ksyms`.
- Study notes: Very small crash guard, still useful for virtual-file handling.

## `sources/base-system/coreutils/tests/tail/retry.sh`
- Purpose: Large matrix testing `--retry` interactions with follow modes, missing files, untailable replacements, and non-retry behavior.
- Important symbols/configuration: `countlines_`/`wait4lines_`, mode loop, many expected diagnostics (`cannot open`, `has appeared`, `retry only effective...`, `no files remaining`, `file truncated`).
- Dependencies: harness retry helpers, timeout/process cleanup.
- Integration role: Central semantic coverage for missing-file and reopen policy.
- Risks: Heavy reliance on diagnostic text and line counts; many timing windows.
- Study notes: Important reference for intended CLI contract of `--retry`, `--follow=name|descriptor`, and `-F`.

## `sources/base-system/coreutils/tests/tail/start-middle.sh`
- Purpose: Verifies tail works when stdin file descriptor is already advanced (not at BOF).
- Important symbols/configuration: `sh -c 'read x; tail' < k` expects only second line.
- Dependencies: shell read redirection behavior.
- Integration role: Covers relative-position read logic on pre-consumed stream.
- Risks: Minimal.
- Study notes: Good tiny test for inherited FD offset handling.

## `sources/base-system/coreutils/tests/tail/symlink.sh`
- Purpose: Ensures `tail -F` handles symlink target appearance and symlink retargeting changes.
- Important symbols/configuration: two scenarios with `ln -nsf`, expected diagnostics (`cannot open`, `has appeared`, `become inaccessible`) and outputs.
- Dependencies: symlink support, harness line-count waits.
- Integration role: Validates name-follow semantics through symlink layers.
- Risks: Diagnostic and timing sensitivity; inotify fallback messages filtered by count helper.
- Study notes: Explicitly documents some symlink edge cases still only diagnosed.

## `sources/base-system/coreutils/tests/tail/tail-c.sh`
- Purpose: Exercises `tail -c` on proc/sys files, pipes, `/dev/zero`, `/dev/urandom`, and error/timeout portability cases.
- Important symbols/configuration: copy-and-compare for weird files, timeout guarded urandom behavior with OS-specific allowances.
- Dependencies: `/proc`, `/sys`, device files, `uname`, `timeout`.
- Integration role: Broad byte-oriented read-path compatibility coverage across file types.
- Risks: Platform-conditional outcomes; several tolerated variants.
- Study notes: Useful map of acceptable behavior differences by kernel/OS.

## `sources/base-system/coreutils/tests/tail/tail-n0f.sh`
- Purpose: Checks `tail -n0 -f` / `-c0 -f` sleep instead of busy-waiting; also verifies `-0` semantics without follow.
- Important symbols/configuration: `require_proc_pid_status_`, process state polling (`get_process_status_` expects `S*`), nested loops over mode/file/`c|n`.
- Dependencies: `/proc/$pid/status` support.
- Integration role: Performance/cpu-behavior and zero-count semantic regression.
- Risks: Process-state interpretation can vary by platform.
- Study notes: Historical fix tagged to 5.0.91.

## `sources/base-system/coreutils/tests/tail/tail-sysfs.sh`
- Purpose: Validates `tail -n1` and `tail -c2` on sysfs file with unusual read properties.
- Important symbols/configuration: target `/sys/kernel/profiling`, compare against copied file.
- Dependencies: readable sysfs entry.
- Integration role: Protects sysfs-specific short-read/seek oddities.
- Risks: skipped when file absent/unreadable.
- Study notes: Compact complement to broader `tail-c.sh`.

## `sources/base-system/coreutils/tests/tail/tail.pl`
- Purpose: Data-driven Perl test suite for option parsing and output semantics (`-n`, `-c`, obsolete forms, errors, zero-terminated mode).
- Important symbols/configuration: `@tv` test vectors, env overrides (`_POSIX2_VERSION`, `POSIXLY_CORRECT`), `triple_test`, filtering unsafe variants, `run_tests`.
- Dependencies: Perl harness functions (`triple_test`, `run_tests`) and environment control.
- Integration role: Main combinatorial parser/behavior regression layer for non-follow functionality.
- Risks: Depends on stable diagnostics strings and harness conventions.
- Study notes: Especially valuable for legacy/obsolete syntax compatibility expectations.

## `sources/base-system/coreutils/tests/tail/truncate.sh`
- Purpose: Ensures `tail -f` and `tail -F` emit new content correctly after truncation/overwrite.
- Important symbols/configuration: loops over follow mode and inotify mode; checks for `10` then post-truncate `15`.
- Dependencies: retry helper and background process cleanup.
- Integration role: Guards truncation detection and resumed output path.
- Risks: Timing-sensitive around update detection.
- Study notes: Simple regression for “lost logs after truncate” class issues.

## `sources/base-system/coreutils/tests/tail/wait.sh`
- Purpose: Verifies wait/exit behavior differences between `-f` and `-F` for missing/unreadable files, plus inotify rename-follow safety.
- Important symbols/configuration: mode loop, timeout-based expectations, inotify-warning filtering, extra `tail_F` function for descriptor-vs-name follow checks after rename.
- Dependencies: config header inotify macro, local-dir checks, file permission behavior.
- Integration role: Consolidated policy test for when tail should wait, exit, or avoid stale-descriptor following.
- Risks: Branches vary with root/non-root and inotify availability; relies on no unexpected stderr.
- Study notes: Important semantic anchor for user-visible behavior of `-f` vs `-F` under failure and rename.

