# Research: sources/base-system/shadow/tests/bug334803-test.exp

Source group: `group-004549-528994c7563a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/README`
- **Purpose:** Safety notice and minimal host/chroot prep guide for running Shadow’s test suite.
- **Important config:** Explicitly warns tests are insecure and will replace password DB entries with known values.
- **Dependencies:** `debootstrap`, `aptitude`, `expect`, working `/proc`, `/dev/pts`, `/dev/ptmx`, DNS config in chroot.
- **Integration role:** Operational runbook for setting up an isolated Debian test environment before invoking test drivers.
- **Risks:** Running on a real host can corrupt authentication state; manual device-node and mount steps are error-prone.
- **Study notes:** This file defines environmental assumptions for all other scripts; isolation is not optional in practice.

## `sources/base-system/shadow/tests/bug334803-test.exp`
- **Purpose:** Reproduces/checks a `su` + `suspend -f` shell-control bug by switching user, suspending, and resuming.
- **Important symbols/config:** `opts` (`-s` switch command, `-u` user), `EXPECT_PROMPT` override, `timeout=2`, exit codes `1/2/3` for timeout/eof/buggy-hang path.
- **Dependencies:** Tcl Expect (`cmdline` package), interactive TTY behavior, `bash`, `sudo/su`, job control (`fg`), `kill -CONT`.
- **Integration role:** Focused regression probe likely used for a historical Debian/Shadow issue (bug 334803).
- **Risks:** Prompt regex and PID-capture regex are brittle across shells/locales; interactive password capture can block in non-tty CI.
- **Study notes:** Key logic branch is whether `suspend -f` returns prompt or hangs, with fallback resume via parent shell `SIGCONT`.

## `sources/base-system/shadow/tests/cleanup.sh`
- **Purpose:** Cleans redundant/unused fixture files from test directories.
- **Important symbols/config:** Two passes: remove `data/{passwd,group,shadow,gshadow}` identical to `config/etc/*`, then remove `data/*` not referenced in `*.test`.
- **Dependencies:** `cmp`, `grep`, `svn rm`, POSIX shell loops over per-test dirs.
- **Integration role:** Repository hygiene utility to shrink stale fixtures and keep tests declarative.
- **Risks:** Uses `svn rm` (VCS-specific, destructive); unquoted expansions and substring `grep` matching can misclassify usage.
- **Study notes:** Designed for SVN-era workflow; should be reviewed before use in Git-based automation.

## `sources/base-system/shadow/tests/coverage.sh`
- **Purpose:** One-shot coverage report generation from compiled artifacts.
- **Important symbols/config:** Hardcoded build dir `../build/shadow-4.1.3.1/`; outputs `lcov.data` and HTML in `../coverage/`.
- **Dependencies:** Build compiled with `-fprofile-arcs -ftest-coverage`, plus `lcov`/`genhtml`.
- **Integration role:** Post-test reporting helper, separate from test execution orchestration.
- **Risks:** Hardcoded versioned path is fragile; `rm -rf ../coverage` is destructive if path assumptions drift.
- **Study notes:** Simpler than `run_all.coverage`; captures aggregate coverage only, not per-test attribution.

## `sources/base-system/shadow/tests/run_all`
- **Purpose:** Primary full-suite driver for Shadow tests across `su`, account tools, chroot modes, failure-injection, subids, etc.
- **Important symbols/config:** `set -e`, locale normalization (`LC_ALL=C`), `. common/config.sh`, toggles `USE_PAM=yes`, `FAILURE_TESTS=yes`, `run_test()` pass/fail accounting and logging.
- **Dependencies:** Huge external surface: root privileges, many test executables, writable system account DB/locks, `find/stat/chgrp/rmdir`.
- **Integration role:** Canonical regression gate; explicit ordered `run_test` list acts as suite manifest.
- **Risks:** Intentionally touches host-like state (`/etc/*`, lockfiles, `/nonexistent`), very long serial runtime, brittle manual list maintenance, and possible path typos in entries.
- **Study notes:** The script is both runner and incident triage aid (`testsuite.log`, failed list, lockfile diagnostics).

## `sources/base-system/shadow/tests/run_all.coverage`
- **Purpose:** Full-suite runner with per-test LCOV aggregation.
- **Important symbols/config:** Before each test: reset `.gcda`, pre-create writable `.gcda` for all `.gcno`; after each test: merge into `app_total.info`, sanitize `TESTNAME`, skip paths matching `debian`.
- **Dependencies:** Same as `run_all` plus heavy `lcov/genhtml` usage and gcov artifacts in `$build_path`.
- **Integration role:** Produces detailed HTML coverage (`coverage.test`) tied to the same regression inventory.
- **Risks:** Very expensive (coverage capture per test), non-parallel-safe temp files (`app_test.info`), same host-state mutation risk as `run_all`.
- **Study notes:** Uses baseline capture (`-i`) then incremental merges; better attribution quality than simple aggregate capture.

## `sources/base-system/shadow/tests/run_some`
- **Purpose:** Smaller/smoke-oriented subset runner (not full matrix), focused on `su`, `libsubid`, `newuidmap/newgidmap`, and one `usermod` scenario.
- **Important symbols/config:** `fixup_home_perms()` adds `ugo+x` on each `build_path` component for `unshare -Ur`; `run_test` supports optional ignored failures via second arg; first `su_user` run intentionally ignored.
- **Dependencies:** Same shell/test infra as full runner, plus assumptions around user-namespace execution and `/tmp/test-uidmap`.
- **Integration role:** Faster sanity pass for iterative development or namespace-sensitive tests.
- **Risks:** Permission broadening on path components can weaken local filesystem privacy; still mutates global paths and removes `/tmp/test-uidmap`.
- **Study notes:** Behavior differs from `run_all` (captures stderr, has ignore-failure semantics, stricter nonzero exit on any counted failure).

