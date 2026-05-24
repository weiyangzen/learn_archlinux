# Research: sources/desktop/bubblewrap/tests/test-specifying-userns.sh

Source group: `group-009644-9a9561c5c256`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/bubblewrap/tests/libtest-core.sh`
- **Purpose:** Shared shell-test primitives (assertions, failure reporting, locale setup, skip handling) reused by bubblewrap test scripts.
- **Important symbols/configuration:** `fatal`, `assert_*` family, `_fatal_print_file(s)`, `skip`, `report_err` trap on `ERR`; sets `LC_ALL` to UTF-8 locale, unsets `LANGUAGE`, sets `G_DEBUG=fatal-warnings`.
- **Dependencies:** POSIX/GNU userland tools (`locale`, `grep`, `sed`, `stat`, `cmp`, `readlink`, etc.); assumes Bash-like shell behavior.
- **Integration role:** Foundation layer sourced by `libtest.sh`, which all shell TAP tests consume.
- **Risks:** Heavy reliance on external command semantics (`stat -c`, locale naming, grep regex behavior) can vary across distros; strict `ERR` trap may surface false positives if scripts aren’t careful with expected failures.
- **Study notes:** Understand its assertion conventions first; most shell test diagnostics and failure modes originate here.

## `sources/desktop/bubblewrap/tests/libtest.sh`
- **Purpose:** Bubblewrap-specific test harness setup on top of `libtest-core.sh`.
- **Important symbols/configuration:** `test_srcdir`/`test_builddir` from `G_TEST_SRCDIR`/`G_TEST_BUILDDIR`; tempdir lifecycle with cleanup trap; `BWRAP` binary selection; `RUN` default command (`--bind / / --tmpfs /tmp`); flags like `bwrap_is_suid`, `is_uidzero`, `UNREADABLE`, `BWRAP_RO_HOST_ARGS`; helper `extract_child_pid`.
- **Dependencies:** `mktemp`, `/proc/self/mounts`, `id`, filesystem layout (`/lib` vs `/usr/lib`), sourced core library.
- **Integration role:** Central environment bootstrap for all shell tests (`test-run.sh`, namespace tests), normalizing execution and skip behavior.
- **Risks:** Assumes Linux/procfs details and mount topology; use of `/var/tmp` and root-path probes can be fragile in constrained CI/container environments.
- **Study notes:** `RUN` and `BWRAP_RO_HOST_ARGS` explain most test command shapes; review these before reading individual test scripts.

## `sources/desktop/bubblewrap/tests/meson.build`
- **Purpose:** Declares and registers test binaries/scripts with Meson.
- **Important symbols/configuration:** `test_programs` (`test-utils`), standalone `try-syscall` build (sanitizers disabled), `test_scripts` list, `test_env` (`BWRAP`, `G_TEST_BUILDDIR`, `G_TEST_SRCDIR`), TAP protocol gating for Meson `>=0.50.0`.
- **Dependencies:** Meson, Bash, Python interpreter object `python`, compiled `bwrap`, optional `selinux_dep` for `test-utils`.
- **Integration role:** Build-system glue connecting harness env vars to both C and script tests.
- **Risks:** Version-conditional protocol handling; missing interpreter/dependency resolution can silently reduce coverage if tests are skipped externally.
- **Study notes:** This file is the authoritative list of test entrypoints and environment injection strategy.

## `sources/desktop/bubblewrap/tests/test-run.sh`
- **Purpose:** Main comprehensive shell TAP regression suite for bubblewrap CLI/runtime behavior.
- **Important symbols/configuration:** TAP helpers (`ok`, `ok_skip`, `done_testing`); extensive matrix over namespace options (`--unshare-user-try`, `--unshare-pid`); validation of seccomp/status FDs, symlink semantics, capabilities, overlays, tmpfs options (`--size`, `--perms`), env manipulation, `--die-with-parent`, `--args`, mount permissions.
- **Dependencies:** `libtest.sh`, core Unix tools (`capsh`, `findmnt`, `df`, `strace`, `unshare`, `realpath`, etc.), kernel features (userns, pidns, overlayfs, seccomp), root/non-root behavior.
- **Integration role:** Highest-value end-to-end behavioral contract test for bubblewrap’s command-line options and safety properties.
- **Risks:** Highly environment-sensitive (kernel config, distro tooling versions, setuid mode); many conditional skips and branches can hide regressions in limited CI.
- **Study notes:** Read in thematic blocks (namespaces, mounts, caps, overlays, env). `ok` messages serve as a compact feature checklist.

## `sources/desktop/bubblewrap/tests/test-seccomp.py`
- **Purpose:** Python `unittest` suite for seccomp allowlist/denylist/stacking behavior via bubblewrap.
- **Important symbols/configuration:** syscall sets `DEFAULT_SET`, `BASIC_IO_SET`, `FILESYSTEM_SET`, `ALLOWED`; probe list `TRY_SYSCALLS`; tests for no seccomp, allowlist, denylist, stacked filters (order-sensitive), and invalid fd/option combinations.
- **Dependencies:** Python `seccomp` module, `tap.runner` optional, `try-syscall` helper binary, bubblewrap executable from env, Linux errno and termios constants.
- **Integration role:** Validates nuanced seccomp semantics not practical to assert purely in shell.
- **Risks:** Architecture-dependent branches (`x86_64`, `__LP64__`-related behavior in helper), kernel support variability (`clone3`), and dependency on Python seccomp bindings may cause skips/variance.
- **Study notes:** The stacked-filter test encodes precedence rules and is key for understanding expected filter-composition behavior.

## `sources/desktop/bubblewrap/tests/test-specifying-pidns.sh`
- **Purpose:** Verifies `--pidns` can join a specified PID namespace FD (with corresponding userns FD).
- **Important symbols/configuration:** creates first sandbox with `--unshare-user --unshare-pid`, extracts child PID from `--info-fd` JSON, passes `/proc/$pid/ns/user` and `/proc/$pid/ns/pid` via FDs 11/12 into second run; compares namespace symlink targets.
- **Dependencies:** `libtest.sh`, FIFOs, `/proc/*/ns/*`, user namespace support; disables ASAN/LSAN leak checks for this path.
- **Integration role:** Focused regression for explicit namespace-fd wiring behavior.
- **Risks:** Timing/synchronization via FIFO and polling; skipped entirely in setuid mode.
- **Study notes:** Compact example of namespace handoff protocol expected by bubblewrap CLI.

## `sources/desktop/bubblewrap/tests/test-specifying-userns.sh`
- **Purpose:** Verifies `--userns` can join a provided user namespace FD.
- **Important symbols/configuration:** first sandbox unshares userns and blocks on FIFO; second run passes `/proc/$pid/ns/user` on FD 11; compares resulting namespace identity via `readlink`.
- **Dependencies:** `libtest.sh`, `/proc` namespace handles, userns capability.
- **Integration role:** Minimal targeted check complementing PID namespace test.
- **Risks:** Same synchronization and setuid-skip caveats as pidns test.
- **Study notes:** Good starting point to understand simple namespace-fd option usage before the pidns variant.

## `sources/desktop/bubblewrap/tests/test-utils.c`
- **Purpose:** C TAP-style unit tests for reusable utility functions/macros from `utils.c`/`utils.h`.
- **Important symbols/configuration:** local TAP emitter (`ok`, `test_number`), GLib-like assert macros, `strcmp0`, tests for `N_ELEMENTS`, `strconcat`, `strconcat3`, `has_prefix`, `has_path_prefix`, and `StringBuilder`/escaping behavior.
- **Dependencies:** `../utils.c`/`../utils.h`, standard C library; optional SELinux dependency comes from build definition.
- **Integration role:** Fast unit-level validation of helper routines used by bubblewrap internals, separate from integration-heavy shell tests.
- **Risks:** Assertion macros call `die()` (from utils) and abort immediately, so one failure truncates subsequent coverage.
- **Study notes:** Path-prefix and mount-option escaping checks are especially relevant to filesystem/mount argument correctness elsewhere.

## `sources/desktop/bubblewrap/tests/try-syscall.c`
- **Purpose:** Helper executable to invoke selected syscalls with intentionally invalid arguments, returning observed `errno` for seccomp-focused tests.
- **Important symbols/configuration:** ABI-specific `MISSING_SYSCALL_BASE` logic; fallback `__NR_clone3`; `WRONG_POINTER`; command dispatch for syscall probes (`chmod`, `chroot`, `clone3`, `ioctl` variants, `listen`, `prctl`, `print-errno-values`).
- **Dependencies:** Linux syscall headers/APIs, architecture macros, runtime kernel syscall availability.
- **Integration role:** Ground-truth probe tool consumed by `test-seccomp.py` (and noted as shared with Flatpak) to differentiate “blocked by filter” vs “executed then failed normally.”
- **Risks:** Arch/word-size conditionals can alter available cases; return-code interpretation depends on kernel support (notably `clone3`).
- **Study notes:** Core pattern is “fail safely without side effects, then inspect errno”; this design keeps seccomp assertions deterministic.

