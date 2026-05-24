# Research: sources/virtualization-containers/crun/tests/test_linux_features.py

Source group: `group-029467-cf1a900c8dc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/crun/tests/test_hooks.py`
- Purpose: Validates OCI hook lifecycle behavior (`prestart`, `createRuntime`, `createContainer`, `startContainer`, `poststart`, `poststop`), hook env handling, hook timeout, state JSON delivery, and hook output annotations.
- Important symbols/configuration: `conf['hooks']`, annotation keys `run.oci.hooks.stdout` / `run.oci.hooks.stderr`, helper `_test_failing_poststop_hooks`, `run_and_get_output(... command='run'|'create', detach=True)`.
- Dependencies: `tests_utils` helpers, host binaries (`/bin/true`, `/bin/false`, `/bin/sh`, `/bin/touch`), tempfile/filesystem, root privileges for some lifecycle tests.
- Integration role: Regression coverage for hook execution semantics and container cleanup behavior on hook failure.
- Risks: `test_hook_receives_state` uses `or` for required fields (passes if any one exists); multiple tests rely on timing (`sleep(0.5)`) and host FS behavior, so can be flaky in nested CI.

### FILE: `sources/virtualization-containers/crun/tests/test_hostname.py`
- Purpose: Verifies OCI `hostname` field is applied in container UTS context.
- Important symbols/configuration: `conf['hostname'] = "foomachine"`, `process.args = ['/init', 'gethostname']`.
- Dependencies: `tests_utils` and `/init` test helper command.
- Integration role: Basic hostname plumbing sanity test.
- Risks: Minimal validation (substring check only), no explicit skip logic for environments where hostname setting may be constrained.

### FILE: `sources/virtualization-containers/crun/tests/test_io_priority.py`
- Purpose: Exercises `process.ioPriority` for `IOPRIO_CLASS_BE`, `IOPRIO_CLASS_RT`, and `IOPRIO_CLASS_IDLE`.
- Important symbols/configuration: `conf['process']['ioPriority'] = {'class': ..., 'priority': ...}` with several priority values.
- Dependencies: kernel ioprio support, privileges (`RT` path requires elevated caps), `tests_utils`.
- Integration role: OCI process scheduling/I/O QoS compatibility checks.
- Risks: Mostly “container ran” assertions without reading effective ioprio; may pass even if runtime ignores some settings.

### FILE: `sources/virtualization-containers/crun/tests/test_limits.py`
- Purpose: Validates PID cgroup limits, including edge values `-1`, `0`, and constrained limit under fork pressure.
- Important symbols/configuration: `linux.resources.pids.limit`; uses `/init forkbomb 20` for enforcement signal.
- Dependencies: root privileges, cgroup/pids controller behavior, `/init` helper commands.
- Integration role: Confirms runtime translates OCI pids limits into observable process-creation constraints.
- Risks: Error matching is brittle (`"fork: Resource temporarily unavailable"` exact text).

### FILE: `sources/virtualization-containers/crun/tests/test_linux_features.py`
- Purpose: Broad integration suite for Linux-specific OCI features (sysctl, rootfs propagation, capabilities, labels, personality, mounts, userns mappings, idmapped mounts, masked/readonly paths, keyring, hostname/domainname).
- Important symbols/configuration: Many config keys under `conf['linux']`, `conf['process']`, `conf['root']`, plus targeted regression tests referencing `linux.c` code paths in comments.
- Dependencies: Kernel feature availability (AppArmor, SELinux, idmapped mounts, userns), root/rootless mode, mount namespace support.
- Integration role: High-surface regression net for crun’s Linux backend and mount setup logic.
- Risks: Many tests return success on weak conditions (“command ran”), making false positives likely; heavily environment-sensitive skip heuristics can hide regressions.

### FILE: `sources/virtualization-containers/crun/tests/test_mempolicy.py`
- Purpose: Validates NUMA `linux.memoryPolicy` parsing, rejection paths, and effective mode display via `/proc/self/numa_maps`.
- Important symbols/configuration: prerequisite checks (`/proc/self/numa_maps`, weighted interleave path), modes (`MPOL_*`), flags (`MPOL_F_*`), nodes string parsing.
- Dependencies: NUMA-capable kernel/hardware and feature files, `tests_utils`, `/init cat`.
- Integration role: Ensures OCI memory policy config is validated and applied by runtime.
- Risks: Parsing depends on `out.splitlines()[1]` and exact textual fragments in `numa_maps`, which can vary by kernel/output format.

### FILE: `sources/virtualization-containers/crun/tests/test_mounts.py`
- Purpose: Extensive coverage of mount option handling, bind/tmpfs behavior, idmapped mounts, symlink/no-follow semantics, cgroup/sysfs edge cases, runtime mount add/remove API, and propagation regressions.
- Important symbols/configuration: `helper_mount()` with `libmount.Table`, many `conf['mounts']` variants, annotations (`run.oci.mount_context_type`), CLI `crun mounts add/remove`.
- Dependencies: `libmount` Python module, kernel mount/idmap features, root privileges for many cases, filesystem setup/cleanup.
- Integration role: Primary regression suite for mount parsing/application in crun.
- Risks: Several brittle assertions rely on host-specific strings (`Rome`, `foo/bar`); `test_bind_mount_symlink_nofollow_procfs` references undefined `prepare_rootfs` and effectively treats the exception as pass; large environment matrix increases flakiness.

### FILE: `sources/virtualization-containers/crun/tests/test_namespaces.py`
- Purpose: Tests namespace isolation and config handling for pid/network/mount/uts/ipc/cgroup/user/time plus namespace path-join error paths.
- Important symbols/configuration: `add_all_namespaces(...)`, helper `is_nested_namespace_error()`, UID/GID mappings, hostname/domainname tests.
- Dependencies: namespace support in kernel/CI, root/rootless mode, `/proc/self/ns/*`.
- Integration role: Generic namespace sanity and skip-behavior coverage.
- Risks: Duplicate function definitions (`test_multiple_uid_mappings`, `test_namespace_path_sharing`, `test_hostname_without_uts_namespace`, `test_domainname_with_uts_namespace`) mean earlier definitions are silently overridden; many tests accept success/failure equally, reducing signal.

### FILE: `sources/virtualization-containers/crun/tests/test_net_device.py`
- Purpose: Lightweight net device coverage: loopback state and basic network namespace isolation.
- Important symbols/configuration: `add_all_namespaces(..., netns=True)`, checks `/sys/class/net`.
- Dependencies: root privileges, network namespaces, `/init`.
- Integration role: Simple check for netns setup and loopback presence.
- Risks: Helper functions `create_dummy_interface`/`delete_interface` are unused; assertions allow extra interfaces, so strict isolation regressions may be missed.

### FILE: `sources/virtualization-containers/crun/tests/test_oci_features.py`
- Purpose: Verifies `crun features` JSON output against expected OCI capability metadata.
- Important symbols/configuration: `test_crun_features`, dynamic checks for systemd/seccomp/WASM/CRIU, commit extraction via `crun --version`.
- Dependencies: `run_crun_command(["features"])`, runtime build flags, JSON structure stability.
- Integration role: Contract test for feature-discovery API consumers.
- Risks: Annotation key expectations appear inconsistent (`run.oci.commit` in expected map vs `run.oci.crun.commit` during checks); strict list matching may break on legitimate upstream feature expansion/order changes.

### FILE: `sources/virtualization-containers/crun/tests/test_paths.py`
- Purpose: Focused checks for `readonlyPaths` and `maskedPaths`.
- Important symbols/configuration: `linux.readonlyPaths`, `linux.maskedPaths`, write/read attempts to `/var/file`.
- Dependencies: `tests_utils`, error-message content.
- Integration role: Minimal targeted path restriction verification.
- Risks: Exception-path handling assumes `e.output.decode()` exists; masking test only checks empty output, not explicit access errors.

### FILE: `sources/virtualization-containers/crun/tests/test_pid.py`
- Purpose: Validates PID namespace behavior and PID/PPID expectations.
- Important symbols/configuration: explicit pid namespace insertion vs host namespace, `parse_proc_status`.
- Dependencies: root privileges for host-namespace comparison case, `/proc/self/status`.
- Integration role: Core process isolation sanity checks.
- Risks: Mixed style (`add_all_namespaces` vs manual namespace append) could diverge if helper behavior changes.

### FILE: `sources/virtualization-containers/crun/tests/test_pid_file.py`
- Purpose: Ensures `pid_file` option writes container PID to a host file.
- Important symbols/configuration: `run_and_get_output(... pid_file=...)`, absolute temp-like file path.
- Dependencies: filesystem write/unlink permissions.
- Integration role: CLI/runtime integration check for orchestration tooling that relies on pid files.
- Risks: Cleanup unconditionally unlinks; if creation failed before file exists, could raise.

### FILE: `sources/virtualization-containers/crun/tests/test_preserve_fds.py`
- Purpose: Tests `preserve_fds` behavior for keeping only stdio (`0`) vs preserving many descriptors (`100`).
- Important symbols/configuration: inspects `/proc/1/fd`, manipulates inheritable flags.
- Dependencies: `/proc` visibility, host fd behavior, Python `os.set_inheritable`.
- Integration role: Validates fd-passing contract relevant to advanced launchers/supervisors.
- Risks: Heuristic checks (`any fd > 3`) are coarse and can pass for unrelated descriptor leakage.

### FILE: `sources/virtualization-containers/crun/tests/test_resources.py`
- Purpose: Covers cgroup resource handling: pid limits, v2 unified keys, invalid controller/key errors, cpu weight, swap max, exec into sub-cgroup, and systemd cgroup-manager path.
- Important symbols/configuration: `linux.resources` (`unified`, `memory.swap`, `cpu.weight`, `pids.limit`), `update --cpu-share`, systemd scope introspection.
- Dependencies: cgroup v1/v2 mode, root, systemd availability, runtime feature flags.
- Integration role: Main resource-controls regression suite across cgroup backends.
- Risks: Highly environment-dependent; some exception handling assumes fields like `e.stdout` exist; duplicate `import json`.

### FILE: `sources/virtualization-containers/crun/tests/test_rlimits.py`
- Purpose: Verifies OCI `process.rlimits` materialize in `/proc/self/limits`.
- Important symbols/configuration: `parse_proc_limits`, tests RLIMIT_SIGPENDING/NPROC/NOFILE/CPU.
- Dependencies: root privileges, `/proc/self/limits` format.
- Integration role: Confirms rlimit translation into runtime process attributes.
- Risks: Failure logging path references undefined variables (`key`, `soft_limit`, `hard_limit`), which can mask real assertion failures with `NameError`.

### FILE: `sources/virtualization-containers/crun/tests/test_scheduler.py`
- Purpose: Exercises scheduler config support for FIFO/RR/BATCH/IDLE/OTHER and detailed SCHED_DEADLINE validation.
- Important symbols/configuration: `process.scheduler` fields (`policy`, `priority`, `nice`, `runtime`, `deadline`, `period`, `flags`), helper `is_sched_deadline_available()`.
- Dependencies: kernel scheduler support, capabilities (`CAP_SYS_NICE`/root), error-message text.
- Integration role: Validates both success paths and validation error messages for scheduler attributes.
- Risks: Many positive tests only check container start; no direct verification of applied scheduler class except by success/failure.

### FILE: `sources/virtualization-containers/crun/tests/test_seccomp.py`
- Purpose: Seccomp coverage including listener FD handoff, syscall blocking/logging, architecture sets, argument filters, flags, and unknown-syscall annotation behavior.
- Important symbols/configuration: `linux.seccomp` with `defaultAction`, `syscalls`, `listenerPath`, `listenerMetadata`, `flags`; `recv_fds` ancillary-data parsing.
- Dependencies: seccomp/libseccomp/kernel support, unix sockets, `/init check-feature open_tree`.
- Integration role: Security policy regression coverage, especially listener integration contract.
- Risks: Some tests are permissive (“failure is acceptable”), and large allowlists for `SCMP_ACT_ERRNO` default can drift with libc/kernel syscall needs.

### FILE: `sources/virtualization-containers/crun/tests/test_start.py`
- Purpose: End-to-end lifecycle tests (`create/start/run/delete`), sysctl gating rules, systemd notify behaviors, container ID validation, `--keep`, ioprio, cgroup path defaults.
- Important symbols/configuration: `run_and_get_output` modes (`create`, `run`, `detach`, `keep`), env vars (`NOTIFY_SOCKET`, `LISTEN_FDS`), state file checks, id validation cases.
- Dependencies: broad: systemd, cgroup manager, dbus socket, namespace support, helper `/init` subcommands, root/rootless context.
- Integration role: High-level startup and runtime UX regression coverage.
- Risks: Several tests use broad `except` and early returns, which may hide root causes; some loops/branches return prematurely (e.g., `test_unknown_sysctl`) and don’t fully iterate intended cases.

