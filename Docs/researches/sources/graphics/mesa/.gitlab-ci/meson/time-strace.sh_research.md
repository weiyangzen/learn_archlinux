# Research: sources/graphics/mesa/.gitlab-ci/meson/time-strace.sh

Source group: `group-020565-c3b1992a9a76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/.gitlab-ci/meson/build.sh`

- **Purpose:** Main Mesa GitLab CI build/test/install driver for Meson, including cross-build handling, host-tool bootstrap, test wrappers, and dependency sanity checks.
- **Important symbols/config:**
  - `comma_separated()`: joins subproject names for `--force-fallback-for`.
  - `no_werror()`: emits `-D<subproject>:werror=false` overrides for fallback subprojects.
  - `CROSS_FILE=/cross_file-"$CROSS".txt`: selected cross file for cross jobs.
  - `native.file`: generated native Meson file (notably injects `llvm-config` override when `LLVM_VERSION` is set).
  - Rust toolchain pinning for `build-for-tests` non-Android jobs via `clippy.toml` `msrv`.
  - Cross expected-fail list injection (`.gitlab-ci/cross-xfail-$CROSS` -> Meson external property `xfail`).
  - Optional host prebuild path via `HOST_BUILD_OPTIONS` (builds host tools like `intel-clc` before cross build).
  - Test wrapper selection:
    - ASAN jobs: `time.sh` + `Xvfb`.
    - Others with `strace`: `time-strace.sh`.
  - LTO policy currently resolves to `LTO=false` in all shown branches; `backend_max_links` scales with LTO state.
  - Forced fallback subprojects list (perfetto + many Rust crates) with fallback-local builds and relaxed warnings.
  - Core Meson setup knobs: `buildtype`, test toggle, C/C++ args/link args, driver sets, `b_lto`, `backend_max_links`, `werror=true`.
- **Dependencies:**
  - Shell/runtime tools: `meson`, `ninja`, `sed`, `tr`, `grep`, `ps`, `which`, `python3`, `rustup`, `Xvfb`, `/usr/bin/time`, `/usr/bin/strace`.
  - External CI env vars: `SCRIPTS_DIR`, `CROSS`, `LLVM_VERSION`, `CI_JOB_*`, `HOST_BUILD_OPTIONS`, `FDO_CI_CONCURRENT`, driver/flags vars.
  - Sourced script: `${SCRIPTS_DIR}/setup-test-env.sh` (provides section helpers and environment setup).
- **Integration role:** Central CI orchestration point connecting toolchain selection, Meson configuration, compile/test execution, and post-build checks (`ninja -t missingdeps`) before install.
- **Risks:**
  - Heavy reliance on environment-variable correctness; silent misconfiguration can skew build matrix behavior.
  - `sed` edits into cross/native files are brittle if file format/sections differ.
  - Uses deliberate word-splitting (`SC2086` disabled), increasing quoting fragility risk if values contain spaces/special chars.
  - LTO logic appears effectively disabled; intended nightly coverage may be absent.
  - Missing-deps check filters phony false positives but may still produce CI noise if tool output format changes.
- **Study notes:**
  - Trace variable provenance from CI YAML to understand matrix behavior.
  - Review how Meson consumes `xfail` external property in tests to assess cross-job expectations.
  - Validate whether duplicate `indexmap-2-rs` in subproject list is intentional or incidental.

## `sources/graphics/mesa/.gitlab-ci/meson/time-strace.sh`

- **Purpose:** Meson test wrapper that captures both verbose timing and per-process syscall traces, while preserving timeout/signal behavior.
- **Important symbols/config:**
  - `STRACEDIR`: default log directory under `meson-logs/strace/<derived-name>.$$`.
  - Command: `/usr/bin/time -v strace -ff -tt -T -o $STRACEDIR/log "$@" &`.
  - PID chain discovery via `ps --ppid`: `TIMEPID -> STRACEPID -> TESTPID`.
  - `trap ... TERM`: forwards SIGTERM to test process so timeout still yields `time` output.
  - Removes strace output after completion (`rm -rf $STRACEDIR &`), per comment keeping logs only on timeout paths.
- **Dependencies:** `/usr/bin/time`, `strace`, `ps`, `basename`, `mkdir`, `kill`, shell job control.
- **Integration role:** Used by `build.sh` for non-ASAN jobs when `time` and `strace` are available, giving richer diagnostics for CI tests.
- **Risks:**
  - PID harvesting via `ps --ppid` assumes stable process tree timing; race conditions can miss `TESTPID`.
  - Unquoted path vars (`$STRACEDIR`) can break on unusual characters.
  - Async cleanup (`rm -rf ... &`) may obscure teardown failures.
- **Study notes:**
  - Confirm Meson timeout semantics and whether signal-forwarding covers other signals beyond `TERM`.
  - Check whether “keep logs on timeout” behavior truly holds under all termination paths.

## `sources/graphics/mesa/.gitlab-ci/meson/time.sh`

- **Purpose:** Lightweight Meson test wrapper for verbose timing without `strace`, with timeout-safe signal forwarding.
- **Important symbols/config:**
  - Runs `/usr/bin/time -v "$@" &` then finds child `TESTPID` via `ps --ppid`.
  - On `TERM`, trap kills test process, waits for timing wrapper, and exits with propagated status.
- **Dependencies:** `/usr/bin/time`, `ps`, `kill`, POSIX shell.
- **Integration role:** Selected in `build.sh` for ASAN jobs (where `strace` is avoided due to leak-detection incompatibility).
- **Risks:**
  - Same PID-discovery race/assumption as `time-strace.sh`.
  - Depends on GNU `time -v`; non-GNU environments would be incompatible.
- **Study notes:**
  - Compare exit-code behavior with direct Meson execution to ensure failures/timeouts are attributed correctly in CI logs.

