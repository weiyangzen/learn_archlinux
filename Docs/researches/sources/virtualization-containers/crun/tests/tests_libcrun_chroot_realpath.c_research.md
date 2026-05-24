# Research: sources/virtualization-containers/crun/tests/tests_libcrun_chroot_realpath.c

Source group: `group-029468-cc96d0067d0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/crun/tests/test_terminal.py`
- **Purpose:** End-to-end Python tests for OCI terminal behavior (`process.terminal`, console sizing, console socket FD passing, detach/exec interactions).
- **Important symbols/config:** `add_all_namespaces`, `run_and_get_output`, `run_crun_command`, `console_socket`, `consoleSize`, `terminal-readonly-rootfs-no-dev-tmpfs` regression path.
- **Dependencies:** Host TTY (`os.isatty(1)`), Unix domain sockets/SCM_RIGHTS, test init binary, crun CLI, OCI config from `tests_utils`.
- **Integration role:** Validates CLI/runtime wiring for PTY allocation and terminal lifecycle across run/exec/delete flows.
- **Risks:** Many assertions are permissive (`return 0` even when expected output missing), so false positives are possible; thread/socket timing may be flaky.
- **Study notes:** Distinguish behavior checks vs “command succeeded” checks; readonly-rootfs test explicitly removes `/dev` tmpfs mounts but keeps `/dev/pts`.

### `sources/virtualization-containers/crun/tests/test_time.py`
- **Purpose:** Tests OCI time namespace offsets (`linux.timeOffsets`) by reading `/proc/self/timens_offsets` in-container.
- **Important symbols/config:** `timeOffsets` for `monotonic`/`boottime`, `add_all_namespaces(conf, time=True)`, skip code `77`.
- **Dependencies:** Kernel time namespace support, root privileges (non-rootless), crun run path.
- **Integration role:** Verifies spec-to-kernel propagation for time namespace offset fields.
- **Risks:** Broad `except` and loose parsing can hide exact failure reasons; test can pass if expected lines are absent but no explicit mismatch hit.
- **Study notes:** Useful as a minimal compatibility probe for timens availability and permission gating.

### `sources/virtualization-containers/crun/tests/test_tty.py`
- **Purpose:** Confirms stdin/stdout/stderr are TTYs when terminal is enabled and checks detach+TTY error behavior.
- **Important symbols/config:** `tty_helper(fd)`, `process.terminal=True`, detach path expecting `"use --console-socket"` failure text.
- **Dependencies:** Host TTY, crun CLI error messaging, `isatty` helper in test init.
- **Integration role:** Tests user-facing TTY semantics and CLI guardrails.
- **Risks:** Detach test is brittle to exact error text; no deep validation beyond output substring.
- **Study notes:** Small focused coverage; complements broader terminal suite.

### `sources/virtualization-containers/crun/tests/test_uid_gid.py`
- **Purpose:** Validates UID/GID mapping, supplementary groups, umask propagation, and FD ownership/chown behavior.
- **Important symbols/config:** `uidMappings/gidMappings` full range, `run.oci.keep_original_groups`, `additionalGids`, `process.user.umask`, `stdin_dev_null=True`.
- **Dependencies:** Root privileges for most tests, `/proc/self/status` parsing, host group mutation via `os.setgroups`.
- **Integration role:** Covers identity and permission semantics critical for rootful/container user transitions.
- **Risks:** Environment-sensitive IDs/group setup; `test_umask` doesn’t skip rootless; several tests rely on exact `/proc` formatting.
- **Study notes:** Two targeted regressions: `/dev/null` FDs should not be chowned, regular FDs should be chowned to container user.

### `sources/virtualization-containers/crun/tests/test_update.py`
- **Purpose:** Exercises `crun update` on running containers for memory/CPU/PIDs/blkio/cpuset/unified resource updates.
- **Important symbols/config:** `command='run', detach=True`, `--cpu-share`, `--cpu-quota`, `--memory-swap`, `--resources <json>`, cgroup v1/v2 file checks.
- **Dependencies:** Rootful cgroup write access, controller availability, cgroup v2 for some tests.
- **Integration role:** Validates runtime reconfiguration path after container start.
- **Risks:** Several tests only assert command success (not state), cpuset tests assume `0` is valid CPU/node, fallback-to-skip masks unavailable-controller behavior.
- **Study notes:** Good compatibility matrix across cgroup versions; some checks intentionally tolerant (`max`, page alignment).

### `sources/virtualization-containers/crun/tests/tests_libcrun_cgroup.c`
- **Purpose:** C unit tests for cgroup parsing and share-to-weight conversion internals.
- **Important symbols/config:** `read_proc_cgroup`, `convert_shares_to_weight`, TAP output (`1..8`).
- **Dependencies:** `libcrun/cgroup-internal.h`.
- **Integration role:** Guards low-level helpers used by higher-level cgroup handling.
- **Risks:** Mostly happy-path strings; little malformed-input stress.
- **Study notes:** Includes selective/null output parameter coverage and monotonicity-style checks for conversion.

### `sources/virtualization-containers/crun/tests/tests_libcrun_chroot_realpath.c`
- **Purpose:** Unit tests for `chroot_realpath` normalization and bounds behavior.
- **Important symbols/config:** PATH_MAX boundary (`ENAMETOOLONG`), dot/dotdot cleanup, slash collapsing.
- **Dependencies:** External `chroot_realpath` symbol from `chroot_realpath.c`.
- **Integration role:** Protects path resolution logic used for chrooted path handling.
- **Risks:** Uses `/tmp` assumptions; only string-level assertions, no symlink-heavy realpath cases.
- **Study notes:** Validates “cannot escape chroot root” behavior via repeated `..`.

### `sources/virtualization-containers/crun/tests/tests_libcrun_custom_handler.c`
- **Purpose:** Basic lifecycle tests for custom handler manager and lookup behavior.
- **Important symbols/config:** `libcrun_handler_manager_create`, `handler_manager_free`, `handler_by_name`.
- **Dependencies:** `libcrun/custom-handler.h`, error API.
- **Integration role:** Smoke-tests extension handler registry surface.
- **Risks:** No positive-path test for actual handler registration/loading.
- **Study notes:** Defensive checks for NULL/empty/nonexistent lookups.

### `sources/virtualization-containers/crun/tests/tests_libcrun_errors.c`
- **Purpose:** Validates libcrun error object creation/wrapping/release, verbosity, and log format toggling.
- **Important symbols/config:** `crun_make_error`, `crun_error_wrap`, `crun_error_get_errno`, `libcrun_set_log_format`, `open_memstream`.
- **Dependencies:** `libcrun/error.h`, `libcrun/utils.h`.
- **Integration role:** Ensures stable diagnostics and logging controls across library callers.
- **Risks:** Global verbosity/log-format state may affect parallel tests if shared process.
- **Study notes:** Good NULL-handling coverage in release/wrap/get_errno.

### `sources/virtualization-containers/crun/tests/tests_libcrun_fuzzer.c`
- **Purpose:** Unified fuzz harness hitting container load/run/delete, seccomp generation, eBPF generation, path/file helpers, parsing helpers.
- **Important symbols/config:** `FUZZING_MODE` (`test_mode`), `run_one_test` switch cases `0..9`, `LLVMFuzzerTestOneInput`, subreaper + SIGCHLD reap handler.
- **Dependencies:** Broad libcrun modules (cgroup, seccomp, ebpf, linux, status), optional systemd paths.
- **Integration role:** High-surface robustness testing for parser and runtime code paths under random input.
- **Risks:** Intentionally swallows many errors; “ALL mode” (`-1`) currently iterates `0..8` (skips case 9), reducing one coverage path.
- **Study notes:** Can run as standalone file-input harness or continuous fuzzer loop (`FUZZER` macro).

### `sources/virtualization-containers/crun/tests/tests_libcrun_intelrdt.c`
- **Purpose:** Tests Intel RDT schema comparison/cleanup and generated schemata assembly.
- **Important symbols/config:** `compare_rdt_configurations`, `intelrdt_clean_l3_cache_schema`, `get_rdt_value`.
- **Dependencies:** External symbols from Intel RDT implementation.
- **Integration role:** Protects canonicalization logic for Intel RDT resource config handling.
- **Risks:** String-format-focused; limited invalid-input/error-path assertions.
- **Study notes:** Macro-driven table style makes expected transformations explicit.

### `sources/virtualization-containers/crun/tests/tests_libcrun_linux.c`
- **Purpose:** Unit tests around Linux helper APIs: namespace name mapping, `/dev` path checks, fd reopening, rlimit setup, safe chdir.
- **Important symbols/config:** `libcrun_find_namespace`, `path_is_slash_dev`, `libcrun_reopen_dev_null`, `libcrun_set_rlimits`, `libcrun_safe_chdir`.
- **Dependencies:** Linux clone namespace constants, `ocispec` rlimits type, filesystem access.
- **Integration role:** Validates foundational OS-abstraction helpers used by container setup.
- **Risks:** Environment dependence (`/tmp`, cwd permissions), no NULL test for namespace lookup by design.
- **Study notes:** Includes fallback defines for missing clone constants to keep compile/test portable.

### `sources/virtualization-containers/crun/tests/tests_libcrun_mount_flags.c`
- **Purpose:** Verifies mount option string-to-flag mapping table behavior.
- **Important symbols/config:** `libcrun_str2mount_flags`, `propagation_flags_s` fields (`name`, `clear`, `extra_flags`), `OPTION_TMPCOPYUP/IDMAP/RECURSIVE`.
- **Dependencies:** `libcrun/mount_flags.h`, generated/perf mapping content.
- **Integration role:** Guards parsing correctness for OCI mount options.
- **Risks:** No check of numeric mount flags themselves, only lookup metadata.
- **Study notes:** Confirms case sensitivity (`"BIND"` rejected).

### `sources/virtualization-containers/crun/tests/tests_libcrun_ring_buffer.c`
- **Purpose:** Stress and regression tests for nonblocking ring buffer read/write, wraparound, reserved-byte safety.
- **Important symbols/config:** `ring_buffer_make/read/write/get_*`, pipe2 with `O_NONBLOCK`, repeated randomized payload loops.
- **Dependencies:** `libcrun/ring_buffer.h`, utility cleanup macros, Linux pipe sizing (`F_SETPIPE_SZ`).
- **Integration role:** Protects I/O buffering primitives likely used in stream forwarding paths.
- **Risks:** In `test_ring_buffer_read_write`, caller checks `ret < 0` even though helper returns `1` on failure, so failures may be missed (false pass risk).
- **Study notes:** Includes targeted tests documenting prior reserved-byte/wraparound corruption class.

### `sources/virtualization-containers/crun/tests/tests_libcrun_seccomp_notify.c`
- **Purpose:** Tests seccomp notify plugin API error handling and unsupported-build behavior.
- **Important symbols/config:** `libcrun_load_seccomp_notify_plugins`, `libcrun_free_seccomp_notify_plugins`, `libcrun_seccomp_notify_plugins`, compile-time feature macros.
- **Dependencies:** Seccomp/dlopen feature flags and plugin loader paths.
- **Integration role:** Ensures predictable failure modes when plugins or seccomp support are absent/misused.
- **Risks:** Mostly negative tests; no success path with real plugin.
- **Study notes:** Explicitly allows either `EINVAL` or `ENOTSUP` depending on build capabilities.

### `sources/virtualization-containers/crun/tests/tests_libcrun_signals.c`
- **Purpose:** Extensive coverage of `str2sig` parsing for names, `SIG` prefixes, realtime forms, numeric inputs, and invalid cases.
- **Important symbols/config:** `str2sig`, `errno == EINVAL` expectations, RTMIN/RTMAX arithmetic forms.
- **Dependencies:** Linux signal numbering conventions.
- **Integration role:** Validates signal parsing used by kill/stop APIs and CLI input handling.
- **Risks:** Hardcoded signal numbers are platform/libc-specific; portability outside expected Linux baseline is limited.
- **Study notes:** Includes nuanced numeric behavior (`"1ABC"` parses as `1` via `strtol` semantics).

### `sources/virtualization-containers/crun/tests/tests_libcrun_terminal.c`
- **Purpose:** Unit tests for terminal helper APIs: PTY creation, terminal size setup, raw mode setup/cleanup.
- **Important symbols/config:** `create_test_pty`, `libcrun_terminal_setup_size`, `libcrun_set_raw`, `cleanup_terminalp`, `libcrun_new_terminal`.
- **Dependencies:** POSIX PTY APIs (`posix_openpt/grantpt/unlockpt/ptsname`), ioctl `TIOCGWINSZ`.
- **Integration role:** Covers low-level terminal primitives used by higher-level OCI terminal support.
- **Risks:** Skips on PTY-unavailable environments; limited verification of restored termios state.
- **Study notes:** Cleanly separates invalid-fd negative tests from real-PTY positive tests.

### `sources/virtualization-containers/crun/tests/tests_libcrun_utils.c`
- **Purpose:** Broad utility test suite (socket pair + FD passing, process exec helper, path/file helpers, string helpers, cgroup/systemd parsers, epoll-channel behavior).
- **Important symbols/config:** `create_socket_pair`, `send_fd_to_socket/receive_fd_from_socket`, `append_paths`, `format_default_id_mapping`, `channel_fd_pair_process`, optional systemd tests.
- **Dependencies:** `libcrun/utils.h` plus cgroup/systemd helpers; filesystem/network primitives.
- **Integration role:** Regression net for shared utility layer used across runtime and library code.
- **Risks:** Environment assumptions (`/usr`, `/proc/sysrq-trigger`, subordinate ID mappings) can cause skips/failures; `fork` path in FD test has process complexity.
- **Study notes:** Contains explicit regression checks for busy-loop prevention and default ID mapping line-overwrite bug.

### `sources/virtualization-containers/crun/tests/tests_utils.py`
- **Purpose:** Core Python test harness and environment factory for integration tests.
- **Important symbols/config:** `base_conf` OCI JSON template, `run_and_get_output`, `run_crun_command(_raw)`, `add_all_namespaces`, `is_rootless`, `is_cgroup_v2_unified`, TAP output in `run_all_tests`.
- **Dependencies:** Host filesystem/tempdirs, `crun` binary path (`OCI_RUNTIME`), test `init` binary (`INIT`), subprocess + logging.
- **Integration role:** Standardizes container rootfs scaffolding, command invocation, skip logic, timing diagnostics, and test isolation (`.testsuite-run-<pid>`).
- **Risks:** Heavy reliance on host layout/permissions; broad exception handling can mask root causes unless logs are inspected; mutable global environment/state (e.g., `LANG`, temp roots).
- **Study notes:** Key behavior knobs are env-driven (`CGROUP_MANAGER`, `RUN_TESTS`, `OCI_RUNTIME`, `INIT`); many higher-level tests inherit robustness/limitations from this file.

