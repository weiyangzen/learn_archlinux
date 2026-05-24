# Research: sources/base-system/util-linux/tests/Makemodule.am

Source group: `group-009298-f5a6044dc52d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/Makemodule.am`

- **Purpose**
  - Automake glue for util-linux test execution and cleanup.
  - Registers test assets (`expected`, `functions.sh`, `commands.sh`, `run.sh`, `ts/`) for distribution.

- **Important symbols/config**
  - `TESTS_OPTIONS=--nonroot --show-diff`
  - `TESTS_PARALLEL=--parallel`
  - `TESTS_COMMAND=$(top_srcdir)/tests/run.sh ...`
  - `check-local-tests` target runs the suite; `clean-local-tests` removes `tests/output` and `tests/diff`.

- **Dependencies**
  - Includes `tests/helpers/Makemodule.am`.
  - Requires `tests/run.sh` entrypoint and Automake vars (`top_srcdir`, `top_builddir`, `AM_V_GEN`, `check_PROGRAMS`).

- **Integration role**
  - Build-system bridge from `make check`-style workflows to shell-based test harness.

- **Risks**
  - Hardcoded `--nonroot` means suite silently skips when run as root.
  - Default parallel mode may expose flaky tests if locking/isolation is incomplete.

- **Study notes**
  - This file defines policy; behavior details live in `run.sh` and `functions.sh`.

---

### FILE: `sources/base-system/util-linux/tests/commands.sh`

- **Purpose**
  - Central registry of helper binaries/scripts (`TS_HELPER_*`) and tested commands (`TS_CMD_*`) used by test cases.

- **Important symbols/config**
  - `TS_TESTUSER` defaults to `nobody`.
  - Helper paths derive from `ts_helpersdir`; command paths derive from `ts_commandsdir`.
  - Most vars allow env override (`${VAR:-default}` or `${VAR-default}`), enabling per-test/per-env substitution.

- **Dependencies**
  - Assumes `ts_helpersdir`, `ts_commandsdir`, `top_srcdir` are set by `ts_init_env` in `functions.sh`.
  - Referenced by individual test scripts through sourced environment.

- **Integration role**
  - Decouples test logic from concrete binary locations (build-tree vs system PATH).

- **Risks**
  - Large manual mapping is typo-prone.
  - Notable suspicious line: `TS_CMD_BLKDISCARD=${TS_CMD_BLKID-"${ts_commandsdir}blkdiscard"}` references `TS_CMD_BLKID` in the default expression (likely unintended coupling).
  - Mixed `:-` vs `-` semantics can change behavior for empty-but-set env vars.

- **Study notes**
  - Good place to audit when a specific command test unexpectedly uses system binary or wrong path.

---

### FILE: `sources/base-system/util-linux/tests/functions.sh`

- **Purpose**
  - Core reusable test framework: init, option parsing helpers, skip/fail/reporting, diffing expected output, resource setup/teardown, locking, device helpers.

- **Important symbols/config**
  - Lifecycle: `ts_init` → test actions (`ts_run`, helpers) → `ts_finalize` (or subtest variants).
  - Output namespace variables: `TS_OUTPUT`, `TS_ERRLOG`, `TS_EXPECTED`, `TS_DIFF`, `TS_EXIT_CODE`.
  - Option gates via `ts_has_option` (`--parallel`, `--show-diff`, `--memcheck-*`, `--use-system-commands`, etc.).
  - Cleanup safety: `ts_cleanup_on_exit`, loop device tracking (`TS_LOOP_DEVS`), SUID restoration arrays.
  - Locking: `ts_lock`/`ts_unlock` with fd bookkeeping in `TS_LOCKFILE_FD`.
  - Environment normalization: `LANG/LC_ALL=POSIX`, sanitizer options, kernel version split vars.

- **Dependencies**
  - External tools: `readlink`, `diff`, `sed`, `flock`, `losetup`, `udevadm`, `modprobe`, `lsmod`, `findmnt`, `lsblk`, `ldd`, network tools (`dig/nslookup/host/getent`), `socat`, etc.
  - Depends on `commands.sh` for `TS_CMD_*` and helper locations.
  - Reads build metadata (`Makefile`, `meson.conf`, `config.h`).

- **Integration role**
  - Shared runtime contract for all scripts under `tests/ts/*`; enforces consistent result format and skip/fail semantics.

- **Risks**
  - Heavy global mutable state; ordering bugs can leak across subtests if finalize paths are skipped.
  - Concurrency hazards if tests bypass provided locks when parallel mode is on.
  - Host/environment sensitivity (kernel features, modules, containers, qemu, tool availability) can cause non-deterministic skips/failures.
  - Some shell conditionals and string checks are subtle; behavior may differ across shells if not run in bash-compatible mode.

- **Study notes**
  - For debugging failures, first inspect `TS_OUTPUT`, `TS_ERRLOG`, `TS_DIFF`, and skip path (`ts_skip*` calls).
  - Device and `scsi_debug` helpers are high-risk areas for flaky infra-dependent tests.

---

### FILE: `sources/base-system/util-linux/tests/run.sh`

- **Purpose**
  - Top-level test runner: parses CLI options, discovers test scripts, configures source/build dirs, runs tests (optionally parallel), aggregates failures.

- **Important symbols/config**
  - Options forwarding via `OPTS` to each test script.
  - Directory resolution: `--srcdir`, `--builddir`, plus Meson/autotools fallback logic.
  - Parallel control: `--parallel[=N]`, `xargs -P`.
  - Selection/exclusion: positional components and `--exclude=<list>`.
  - Auto sanitizer enabling from build metadata (`ASAN_LDFLAGS`, `UBSAN_LDFLAGS`).
  - Failure tracking file: `$top_builddir/tests/failures`.

- **Dependencies**
  - Shell tools: `find`, `sort`, `xargs`, `awk`, `grep`, `nproc/sysctl`.
  - Requires executable test scripts under `tests/ts`.
  - Expects compiled helpers/binaries in build tree unless `--use-system-commands`.

- **Integration role**
  - Orchestrator between build targets (`Makemodule.am`) and per-test framework (`functions.sh`).

- **Risks**
  - `--exclude` uses substring match (`[[ ... == *${tsname}* ]]`), which can over-match unintended tests.
  - Parallel execution writes shared artifacts if tests are not properly isolated/locked.
  - Variable name typo `paraller_jobs` is internally consistent, but increases maintenance/error risk.
  - `xargs`/shell quoting pattern is complex; unusual paths with spaces may be fragile.

- **Study notes**
  - If suite says “Tests not compiled,” check build artifacts like `test_ttyutils` and builddir detection.
  - For reproducibility, rerun with `--verbose --show-diff --parallel=1` before parallel stress runs.

