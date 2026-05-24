# Research: sources/virtualization-containers/conmon/test/06-priority-parsing.bats

Source group: `group-028275-5961cc839023`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/conmon/test/01-basic.bats`
- **Purpose**: CLI smoke/validation suite for `conmon` startup requirements and log-driver argument parsing.
- **Important symbols/config**: `run_conmon`, `assert_success/assert_failure`, `assert_output_contains`; env from helper (`CTR_ID`, `VALID_PATH`, `LOG_PATH`, `INVALID_PATH`).
- **Dependencies**: BATS + `test_helper`; executable `conmon`.
- **Integration role**: Fast guardrail for argument contract (`--cid`, `--cuuid`, `--runtime`, `--log-path`) and supported log-driver forms (`k8s-file`, `journald`, `none/off/null`, multi-driver).
- **Risks**: Strong coupling to exact error strings; may fail on message text drift. Some “pass” checks only validate file presence, not content semantics.
- **Study notes**: Establishes canonical expected UX for log-path grammar (`driver:path`, `:path`, `journald:`) and short-CID rejection for journald.

## FILE: `sources/virtualization-containers/conmon/test/02-ctr-logs.bats`
- **Purpose**: Container-log behavior tests with real runtime setup, including journald labels/tags and partial-message handling.
- **Important symbols/config**: `run_conmon_with_log_opts`, `start_conmon_with_default_args`, `run_conmon_with_default_args`; `--no-container-partial-message`, `--log-label`, `--log-tag`.
- **Dependencies**: `conmon`, runtime binary, `journalctl`, container/rootfs setup from helper.
- **Integration role**: Validates driver combinations and journald-specific metadata propagation/queryability.
- **Risks**: Journald assertions are environment-sensitive (user journal availability, retention/timing). Partial-message checks are pattern-based, not strict structural validation.
- **Study notes**: Confirms strict label format policy (`LABEL=VALUE`, uppercase/underscore rules) and driver capability boundaries (`k8s-file` rejects label/tag).

## FILE: `sources/virtualization-containers/conmon/test/03-k8s-log-rotation.bats`
- **Purpose**: Targeted regression tests around k8s-file rotation/truncation behavior tied to prior buffer-handling fix.
- **Important symbols/config**: `run_conmon_k8s_file`, `--log-size-max`.
- **Dependencies**: `conmon` + temp test env only (no full container execution path).
- **Integration role**: Lightweight check that k8s-file logging options are accepted and log file operations behave minimally correctly.
- **Risks**: Does not actually exercise real rotation under sustained writes/container runtime; mostly option/file smoke checks.
- **Study notes**: Good as non-invasive regression sentinel, but insufficient alone for writev/FD-switch corruption scenarios.

## FILE: `sources/virtualization-containers/conmon/test/04-runtime.bats`
- **Purpose**: Runtime integration tests (container lifecycle, logging, log-size limits, syncpipe interactions, runtime failure path).
- **Important symbols/config**: `run_conmon_with_default_args`, `start_oci_sync_pipe_reader`, `_OCI_SYNCPIPE`; checks `PID_FILE`, `CONMON_PID_FILE`.
- **Dependencies**: `conmon`, runtime (`runc`-specific branch), journald, helper’s OCI bundle/rootfs.
- **Integration role**: Verifies conmon-runtime handshake and observable outputs in logs/journal and sync pipe.
- **Risks**: Timing/flakiness (`sleep 1`, status polling); one call uses `wait $CONMON_PID_FILE` (looks like waiting on filename, likely fragile).
- **Study notes**: Captures both success and explicit runtime-failure signaling over syncpipe (`pid:-1`, failure message).

## FILE: `sources/virtualization-containers/conmon/test/05-oom-detection.bats`
- **Purpose**: Tests around OOM-detection-related assumptions via mocked `memory.events` content and environment checks.
- **Important symbols/config**: `create_mock_memory_events`, `MOCK_CGROUP_PATH`, cgroup v2 gate (`/sys/fs/cgroup/cgroup.controllers`).
- **Dependencies**: `conmon` binary (for `strings`), shell filesystem ops.
- **Integration role**: Mostly validates test fixtures and expected data shapes for OOM counters; limited direct behavioral verification of conmon runtime path.
- **Risks**: Many assertions do not invoke conmon logic; can pass even if runtime OOM parsing regresses. Permission test is platform/filesystem dependent.
- **Study notes**: Better characterized as regression-support scaffolding than end-to-end OOM behavior test.

## FILE: `sources/virtualization-containers/conmon/test/06-exec-exit-status.bats`
- **Purpose**: Ensure exec feature is exposed, argument validation works, and integration path preserves non-zero exec exit codes.
- **Important symbols/config**: `--exec`, `--exec-process-spec`; integration uses `podman --conmon`.
- **Dependencies**: `conmon`, optional `podman`, network/image pull availability.
- **Integration role**: Protects against known regression where exec returned `0` unconditionally.
- **Risks**: CI/environment variance due podman/image/runtime setup; test emits manual-style `echo` failures and cleanup paths that may be brittle.
- **Study notes**: High-value regression test despite optional execution.

## FILE: `sources/virtualization-containers/conmon/test/06-log-management.bats`
- **Purpose**: Consolidated suite for log truncation/rotation options, bounds, permissions, allowlist paths, and error handling.
- **Important symbols/config**: `run_conmon_k8s_log`; `--log-rotate`, `--log-max-files`, `--log-size-max`, `--log-allowlist-dir`.
- **Dependencies**: `conmon`, filesystem features (`stat`, symlink, chmod semantics).
- **Integration role**: Broad behavioral contract for log-management CLI and side effects.
- **Risks**: Several tests accept either success/failure (`status 0 or 1`), weakening signal; symlink/read-only behavior can differ by FS/container privileges.
- **Study notes**: Useful compatibility and security-leaning coverage, but some assertions are intentionally loose.

## FILE: `sources/virtualization-containers/conmon/test/06-priority-parsing.bats`
- **Purpose**: Validate journald priority-prefix parsing (`<0>`..`<7>`), invalid-prefix handling, and mixed logging behavior.
- **Important symbols/config**: helpers `run_conmon_journald`, `create_test_script`, `update_container_args`; `skip_if_no_journald`.
- **Dependencies**: `conmon`, runtime, journald; optional `jq` for robust config edits.
- **Integration role**: Tests parsing behavior at container output boundary and compatibility with simultaneous drivers.
- **Risks**: Many tests only assert command success (limited log-content verification); fallback `sed` JSON edit is fragile.
- **Study notes**: Covers broad input edge cases, but stronger priority-level assertions against journal fields would improve rigor.

## FILE: `sources/virtualization-containers/conmon/test/07-attach.bats`
- **Purpose**: Validate attach socket stdin behavior, including `--leave-stdin-open`.
- **Important symbols/config**: `ATTACH_PATH`, `--stdin`, `--leave-stdin-open`, `wait_for_runtime_status`; uses `socat`.
- **Dependencies**: `conmon`, runtime, `socat`, container env.
- **Integration role**: Verifies interactive I/O lifecycle and attach socket cleanup/persistence rules.
- **Risks**: Runtime/timing sensitivity around container state transitions and socket availability.
- **Study notes**: Clear behavioral distinction between normal stdin closure and persistent attach channel.

## FILE: `sources/virtualization-containers/conmon/test/08-exec.bats`
- **Purpose**: Exec-session lifecycle tests including attach/sync pipes, API-version gating, and startpipe sequencing.
- **Important symbols/config**: `generate_process_spec`, `--exec`, `--exec-attach`, `--api-version 1`, `_OCI_ATTACHPIPE`, `_OCI_SYNCPIPE`, `_OCI_STARTPIPE`.
- **Dependencies**: `conmon`, runtime, FIFO handling (`mkfifo`), helper pipe readers.
- **Integration role**: Deep protocol-level coverage for conmon exec IPC contracts and sequencing.
- **Risks**: Concurrency/timing complexity (`sleep`, background writer sync files) may cause flakes.
- **Study notes**: High diagnostic value for legacy vs non-legacy exec mode differences and pipe payload expectations.

## FILE: `sources/virtualization-containers/conmon/test/10-ctrl.bats`
- **Purpose**: Control-channel (`CTL_PATH`) command parsing tests, primarily TTY resize and log rotation command handling.
- **Important symbols/config**: `test_ctl_command`, resize command format (`1 w h`), rotate command (`2 1 1`), `-t` terminal mode.
- **Dependencies**: `conmon`, runtime, control FIFO/path from helper.
- **Integration role**: Validates external control protocol robustness and backward compatibility quirks.
- **Risks**: Some expectations encode current permissive behavior (“too many variables” accepted). TTY size assertions depend on runtime/terminal emulation.
- **Study notes**: Explicitly checks overflow/upper-bound protections, useful for hardening parser logic.

## FILE: `sources/virtualization-containers/conmon/test/Makefile`
- **Purpose**: Cleanup helper for leftover temporary test directories/files.
- **Important symbols/config**: `clean` target; attempts `chmod -R 700 /tmp/conmon-test-*` before removal.
- **Dependencies**: POSIX `chmod`, `rm`.
- **Integration role**: Manual hygiene utility outside BATS flow.
- **Risks**: Broad `/tmp` glob can affect unrelated similarly-named dirs.
- **Study notes**: Pragmatic cleanup for permission issues from failed runs.

## FILE: `sources/virtualization-containers/conmon/test/run-tests.sh`
- **Purpose**: Standalone BATS test runner with dependency checks, CLI flags, test discovery, and environment export.
- **Important symbols/config**: `CONMON_BINARY`, `RUNTIME_BINARY`, `BATS_OPTIONS`; flags `--filter`, `--jobs`, `--tap`, `--verbose`.
- **Dependencies**: `bats`, `socat`, `conmon` binary, runtime binary, `find/sort`.
- **Integration role**: Primary orchestration entrypoint for local/CI execution of all `.bats`.
- **Risks**: Dependency check requires `socat` globally, even for tests that may not need it; argument parsing assumes option values are present.
- **Study notes**: Clear operational wrapper; good place to add per-suite dependency gating if needed.

## FILE: `sources/virtualization-containers/conmon/test/test_helper.bash`
- **Purpose**: Core shared test framework: assertions, environment setup/teardown, OCI bundle/rootfs generation, conmon/runtime wrappers, pipe helpers.
- **Important symbols/config**: `setup_test_env`, `setup_container_env`, `start_conmon_with_default_args`, `run_conmon_with_default_args`, `wait_for_runtime_status`, custom `assert`/`assert_json`.
- **Dependencies**: `podman`, `runc` (or runtime), `jq` (for JSON assertion), `timeout`, `tar`, `journalctl`, `mkfifo`.
- **Integration role**: Central abstraction layer all suites rely on; defines canonical invocation pattern and temp artifact layout.
- **Risks**: Heavy environment assumptions (podman pull/export, user namespaces, journald); some helper internals (`expr` parsing, polling windows) are brittle/flaky points.
- **Study notes**: Most behavioral coupling lives here; changes in helper semantics can silently alter many tests’ meaning.

