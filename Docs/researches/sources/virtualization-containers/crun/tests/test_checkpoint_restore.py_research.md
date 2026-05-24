# Research: sources/virtualization-containers/crun/tests/test_checkpoint_restore.py

Source group: `group-029466-d04ec43a1a0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/crun/tests/init.c`
- Purpose: Test helper binary executed inside containers; provides many tiny subcommands to validate runtime behavior (namespaces, mounts, cgroups, caps, network, seccomp, idmapped mounts, etc.).
- Important symbols/configuration: `main()` command dispatcher; syscall wrappers (`syscall_clone`, `syscall_open_tree`, `syscall_mount_setattr`, `syscall_seccomp`, optional `syscall_ioprio_get`); feature probe path via `check-feature`; helpers like `dump_net_interface`, `create-sub-cgroup-and-wait`, `memhog`, `sd_notify`.
- Dependencies: Linux syscalls/features (`clone`, `open_tree`, `mount_setattr`, seccomp, netlink), libc, optional seccomp/libseccomp headers, optional ioprio headers.
- Integration role: Central fixture for Python tests; many test scripts call `/init <cmd>` to inspect kernel/runtime effects from inside container context.
- Risks: Argument validation bugs (`write` checks `argc < 3` but uses `argv[3]`); `printenv` can pass `NULL` to `fputs`; `ip` branch checks `argc < 2` but uses `argv[2]`; compile fallback in `syscall_ioprio_get` references `ioprio` symbol that is not defined in that branch.
- Study notes: This file effectively defines the test “ABI”; when adding tests, prefer extending `/init` with deterministic small commands rather than complex shell logic.

### `sources/virtualization-containers/crun/tests/run_all_tests.sh`
- Purpose: Simple test runner wrapper for all `test_*.py` files using TAP driver output.
- Important symbols/configuration: `INIT` and `OCI_RUNTIME` env exports; color auto-detection with `-t 1`; per-test `.log` and `.trs` artifacts; final `grep FAIL -- *.trs` gate.
- Dependencies: POSIX shell, `/usr/bin/python`, `tap-driver.sh`.
- Integration role: Local/CI entrypoint for running full Python test suite in this directory.
- Risks: Hardcoded `/usr/bin/python`; assumes `.trs` files always generated.
- Study notes: Useful baseline runner; coverage/multi-env logic is in separate Python script.

### `sources/virtualization-containers/crun/tests/run_coverage_multi_env.py`
- Purpose: Run test suite in multiple environments to accumulate broader gcov/lcov coverage.
- Important symbols/configuration: `COVERAGE_OUT`; `run_environment`; environments for root+cgroupfs, root+systemd (if present), and unshare-based rootless simulation; `get_make_jobs()` parsing `MAKEFLAGS`.
- Dependencies: root privileges, `make`, `unshare`, optional `lcov`/`genhtml` or `gcovr`, writable repo tree.
- Integration role: Orchestrates repeated `make check-TESTS` runs and postprocesses merged coverage data.
- Risks: `run_command` ignores failures unless explicit exits are done; recursive `chown` across repo can be invasive; user-namespace mapping options may not work on all distros/kernels.
- Study notes: Strongly environment-sensitive; failure triage should separate test failures from tooling/host capability issues.

### `sources/virtualization-containers/crun/tests/test_annotations.py`
- Purpose: Validate `run.oci.pidfd_receiver` annotation behavior (pidfd sent over UNIX socket).
- Important symbols/configuration: `recv_fds()` SCM_RIGHTS parsing; socket setup at tests root; detached run with `/init pause`; annotation insertion in `conf['annotations']`.
- Dependencies: root privileges, kernel pidfd support, Python `socket` ancillary data APIs, `tests_utils`.
- Integration role: Verifies annotation-driven out-of-band runtime integration path.
- Risks: Tight socket timeouts can cause flakes; feature probe calls `/init check-feature pidfd`, but support depends on `init.c` command coverage.
- Study notes: Good reference for testing FD-passing semantics from runtime to external observer.

### `sources/virtualization-containers/crun/tests/test_bpf_devices.py`
- Purpose: Test systemd-managed eBPF device filter integration and cleanup.
- Important symbols/configuration: prerequisite gate `check_bpf_prerequisites`; checks `BPFProgram` systemd property; tests deny-all + allow rules, wildcard major, block-device policy.
- Dependencies: root, cgroup v2, systemd manager enabled in crun features, running systemd host, mounted `/sys/fs/bpf`, systemd version >= 249.
- Integration role: Covers crun ↔ systemd ↔ cgroup2 eBPF device policy path.
- Risks: Highly host-dependent and skip-heavy; string-based stderr matching for “BPF” can misclassify errors.
- Study notes: Confirms both enforcement and lifecycle cleanup (BPF file deletion on container delete).

### `sources/virtualization-containers/crun/tests/test_capabilities.py`
- Purpose: Validate capability set behavior and `noNewPrivileges` handling.
- Important symbols/configuration: `parse_proc_status` checks for `CapInh/Prm/Eff/Bnd/Amb`; helper `helper_test_some_caps`; root/non-root variants.
- Dependencies: `tests_utils`, `/proc/self/status`, capability support.
- Integration role: Ensures OCI capability config is translated correctly into process status fields.
- Risks: `test_some_caps` appears duplicated from `test_no_caps` (likely coverage gap); expected hex masks assume kernel capability bit layout stability.
- Study notes: Good map from OCI capability arrays to `/proc` observable fields.

### `sources/virtualization-containers/crun/tests/test_cgroup_resources.py`
- Purpose: Exercise cgroup resource limit wiring (memory/cpu/cpuset/pids/io/unified/etc.).
- Important symbols/configuration: per-resource tests with cgroup v1/v2 path switching; many `77` skips on missing controllers/features.
- Dependencies: mostly root, cgroup mounts/controllers, kernel feature support (e.g., `cpu.idle`, `cpu.max.burst`).
- Integration role: Direct coverage of cgroup resource translation paths (including v1/v2 differences).
- Risks: Some validations are weak (“non-empty output” accepted); cgroup v2 `cpu.shares` test only checks broad range; potential false positives.
- Study notes: Useful matrix of OCI resource keys vs expected cgroup files.

### `sources/virtualization-containers/crun/tests/test_cgroup_setup.py`
- Purpose: Broad cgroup lifecycle and configuration tests, including annotations and regressions.
- Important symbols/configuration: tests for creation/cleanup/freezer/namespaces/custom paths/controllers/update/exec reentry; annotation tests (`run.oci.systemd.subgroup`, `run.oci.delegate-cgroup`, `run.oci.systemd.force_cgroup_v1`); regression for `--cgroup-manager=disabled` and subcgroup cleanup bug.
- Dependencies: heavy reliance on host cgroup mode, root vs rootless, systemd vs cgroupfs, `tests_utils`.
- Integration role: Main integration suite for cgroup behavior across managers and modes.
- Risks: Many tests treat uncertain outcomes as success, reducing strictness; some checks parse generic error text and may skip real regressions.
- Study notes: This file captures important historical bugs (issue links/regression comments) and is key for behavioral compatibility.

### `sources/virtualization-containers/crun/tests/test_checkpoint_restore.py`
- Purpose: Validate CRIU checkpoint/restore flows, including pre-dump and CRIU config source precedence.
- Important symbols/configuration: `_get_criu_version`; `run_cr_test`; `_run_cr_test_with_config`; annotation `org.criu.config`; checks cmdline consistency before/after restore.
- Dependencies: root, crun built with CRIU support, external `criu`, writable `/etc/criu`.
- Integration role: End-to-end CRIU integration coverage for crun CLI and config handling.
- Risks: Writes global `/etc/criu/*.conf` and may interfere with host state if cleanup fails; timing-based polling for container state.
- Study notes: Good source for CRIU config precedence rules (`runc.conf` vs `crun.conf` vs annotation config).

### `sources/virtualization-containers/crun/tests/test_commands.py`
- Purpose: Smoke/integration tests for core CLI commands (`pause/resume`, `kill`, `list`, `ps`, `state`, `spec`, `features`, `start`, help/version).
- Important symbols/configuration: JSON parsing for `state/list/ps`; created/stopped state paths; detached container lifecycle patterns.
- Dependencies: `tests_utils`, crun CLI availability, sometimes root for cgroup-backed process listing.
- Integration role: Command-surface regression guard.
- Risks: Some checks are shallow (e.g., `kill-sigterm` doesn’t assert final state), but broad command coverage is still valuable.
- Study notes: Useful examples of expected CLI state transitions and output formats.

### `sources/virtualization-containers/crun/tests/test_create.py`
- Purpose: Validate `create` workflow separate from `run`, including delete-before-start and annotation propagation.
- Important symbols/configuration: uses `use_popen=True` because `create` waits for `start`; polling `state` for `created`.
- Dependencies: `tests_utils`, crun create/start/delete semantics.
- Integration role: Focused coverage for OCI lifecycle split (`create` then `start`).
- Risks: Broad exception catches hide precise failure causes.
- Study notes: Demonstrates correct harness pattern for testing blocking `create`.

### `sources/virtualization-containers/crun/tests/test_custom_handler.py`
- Purpose: Exercise handler-related annotations/flags and conflict scenarios.
- Important symbols/configuration: `run.oci.handler`, Kubernetes sandbox annotation, `--handler` CLI option, conflict test between annotation and CLI.
- Dependencies: `tests_utils`, subprocess direct calls to crun.
- Integration role: Coverage for custom handler selection paths and tolerant failure behavior.
- Risks: Many tests accept both success and failure as pass, so signal is weak; can miss real regressions.
- Study notes: Primarily behavioral smoke tests rather than strict conformance checks.

### `sources/virtualization-containers/crun/tests/test_cwd.py`
- Purpose: Validate process working-directory handling and relative path execution.
- Important symbols/configuration: sets `process.cwd` with absolute and relative command paths.
- Dependencies: `tests_utils`, rootfs layout assumptions (`/sbin/init`, `/init`).
- Integration role: Covers OCI `process.cwd` path resolution behavior.
- Risks: `test_cwd_not_exist` logic seems inverted (returns failure on expected exception), suggesting potential test bug.
- Study notes: Quick path-resolution checks; worth tightening failure expectations.

### `sources/virtualization-containers/crun/tests/test_delete.py`
- Purpose: Validate delete behavior, including forced deletion and regex deletion.
- Important symbols/configuration: `delete -f`; `delete --regex`; cgroup v1 freezer setup to emulate stuck delete edge case.
- Dependencies: `tests_utils`, cgroupfs writability for freezer path manipulation.
- Integration role: Ensures cleanup and delete command robustness under adverse cgroup conditions.
- Risks: Host-side freezer manipulation is invasive and environment-sensitive.
- Study notes: Contains nuanced handling for expected noisy outputs (busy/profiling).

### `sources/virtualization-containers/crun/tests/test_detach.py`
- Purpose: Minimal check for detached `run` behavior.
- Important symbols/configuration: detached run of `/init pause`, then `state` validation.
- Dependencies: `tests_utils`.
- Integration role: Basic sanity guard for detach mode.
- Risks: Narrow scope only; doesn’t test advanced detach edge cases.
- Study notes: Small, stable smoke test.

### `sources/virtualization-containers/crun/tests/test_devices.py`
- Purpose: Device-related coverage: mknod, ownership/mode, device cgroup allow/deny, bind-mounted `/dev`, network devices, FIFO/char/block handling.
- Important symbols/configuration: `linux.devices`, `linux.resources.devices`, `linux.netDevices`; `/init` commands (`mode`, `owner`, `open`, `access`, `ip`, `isfifo`, `ischar`).
- Dependencies: mostly root, `/dev/fuse`/`/dev/nullb0`, `ip` tool, netns operations (`unshare`, `setns`), kernel modules (`null_blk` optional).
- Integration role: Maps OCI device spec to actual device nodes and cgroup permissions.
- Risks: Very host-dependent; network test mutates real netns state and relies on cleanup; some exception paths broadly swallow details.
- Study notes: Best reference for practical device-policy test patterns with explicit expected permissions.

### `sources/virtualization-containers/crun/tests/test_domainname.py`
- Purpose: Validate OCI `domainname` handling and interaction with `kernel.domainname` sysctl.
- Important symbols/configuration: tests direct field setting, conflict scenario, and same-value sysctl+field scenario.
- Dependencies: `tests_utils`, UTS namespace behavior, root for sysctl-heavy paths.
- Integration role: Covers hostname/domainname config conflict policy.
- Risks: `cid` may be referenced in `finally` without guaranteed initialization; tests sometimes accept broad outcomes.
- Study notes: Encodes intended policy: conflicting `domainname` sources should fail.

### `sources/virtualization-containers/crun/tests/test_error_handling.py`
- Purpose: Broad negative/edge-case suite for invalid configs, missing resources, bad CLI options, invalid runtime settings.
- Important symbols/configuration: temporary bundles for malformed JSON/missing rootfs; invalid mappings/signals/rlimits/log formats; masked/readonly paths; rootless/userns oddities.
- Dependencies: `tests_utils`, crun CLI, filesystem temp dirs.
- Integration role: Defensive behavior and error-surface regression coverage.
- Risks: Many tests treat both success and failure as pass (“acceptable either way”), reducing strict detection power.
- Study notes: Good inventory of edge cases; could be tightened by asserting expected error classes/messages per case.

### `sources/virtualization-containers/crun/tests/test_exec.py`
- Purpose: Extensive `exec` command coverage (args/env/caps/user/cwd/process.json/tty/detach/exit code/affinity/pid-file/error propagation).
- Important symbols/configuration: dynamic `process.json` generation; `/init` helper inspection; checks around `--cap`, `--env`, `--user`, `--no-new-privs`, `--cwd`, `--process`, `--pid-file`.
- Dependencies: `tests_utils`, root for some cases, tty availability for tty test, cgroup v2 for specific paths.
- Integration role: Primary regression suite for exec path and exec-time process customization.
- Risks: At least one bug in test code (`error_output` referenced but undefined in `test_exec_error_propagation`); many broad catches; some retries/polling loops may flake under load.
- Study notes: Most complete example set for validating exec semantics and override precedence.

