# Research: sources/virtualization-containers/qemu/tests/functional/generic/test_empty_cpu_model.py

Source group: `group-036832-9b3b821148f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/generic/meson.build`
- **Purpose:** Declares which generic functional tests are part of system/linuxuser/bsduser test sets.
- **Important symbols/config:** `tests_generic_system` includes `empty_cpu_model`, `info_usernet`, `linters`, `version`, `vnc`; `tests_generic_linuxuser` and `tests_generic_bsduser` are empty.
- **Dependencies:** Meson test discovery conventions in QEMU’s functional test harness.
- **Integration role:** Acts as the registration layer; only listed modules are picked up for the corresponding suite.
- **Risks:** `test_vmstate.py` exists in this directory but is not listed here, so it may be intentionally excluded or accidentally not executed in this suite.
- **Study notes:** Verify how QEMU maps list entries to filenames (likely `test_<name>.py`) and whether vmstate is wired elsewhere.

### `sources/virtualization-containers/qemu/tests/functional/generic/test_empty_cpu_model.py`
- **Purpose:** Regression test that `-cpu ''` fails cleanly instead of crashing.
- **Important symbols/config:** `QemuSystemTest`; VM args `-S -display none -machine none -cpu ''`; disables QMP monitor with `set_qmp_monitor(enabled=False)`.
- **Dependencies:** `qemu_test` framework, process log/exit-code capture from VM wrapper.
- **Integration role:** Validates CLI argument validation and error-path stability in system emulation startup.
- **Risks:** Asserts exact error text regex (`-cpu option cannot be empty`), which is brittle to wording changes.
- **Study notes:** Good example of negative-path testing via exit code + stderr/log assertion.

### `sources/virtualization-containers/qemu/tests/functional/generic/test_info_usernet.py`
- **Purpose:** Confirms HMP `info usernet` reflects dynamically assigned hostfwd ports.
- **Important symbols/config:** `require_netdev('user')`; `-netdev user,id=vnet,hostfwd=:127.0.0.1:0-:22`; `get_usernet_hostfwd_port(self.vm)`.
- **Dependencies:** User-mode networking support, helper parser in `qemu_test.utils`.
- **Integration role:** Exercises monitor/networking introspection path and hostfwd parsing behavior.
- **Risks:** Environment dependence on usernet support; parser/helper may break if monitor output format changes.
- **Study notes:** Focus is not socket connectivity, only correctness of reported redirect metadata.

### `sources/virtualization-containers/qemu/tests/functional/generic/test_linters.py`
- **Purpose:** Runs pylint over Python functional tests for the current architecture subtree.
- **Important symbols/config:** `QemuBaseTest`; decorator `@skipIfMissingImports("pylint")`; dynamic `srcdir` from `Path(__file__).parent.parent / self.arch`; shared `pylintrc`.
- **Dependencies:** Optional `pylint`, QEMU test base logging and fail controls.
- **Integration role:** Style/static-quality gate inside functional test infrastructure.
- **Risks:** Non-determinism across pylint versions; emits and fails on any reporter messages, so rule churn can fail CI.
- **Study notes:** It logs categorized messages before failing, making `base.log` the primary debugging artifact.

### `sources/virtualization-containers/qemu/tests/functional/generic/test_version.py`
- **Purpose:** Smoke test for HMP command path via QMP wrapper, validating `info version`.
- **Important symbols/config:** `set_machine('none')`, `-nodefaults`, `vm.cmd('human-monitor-command', command_line='info version')`, regex `^(\d+\.\d+\.\d)`.
- **Dependencies:** QMP availability and human-monitor-command bridge.
- **Integration role:** Minimal functional sanity check of monitor command plumbing and version output format.
- **Risks:** Regex expects `major.minor.patch` at line start; format changes (suffixes/prefixes) may break test.
- **Study notes:** Lightweight baseline test useful for detecting monitor regressions early.

### `sources/virtualization-containers/qemu/tests/functional/generic/test_vmstate.py`
- **Purpose:** Compares current QEMU vmstate dump against historical reference data (7.2 machine types) using `vmstate-static-checker.py`.
- **Important symbols/config:** `@skipFlakyTest`; `target_machine` per arch (`aarch64/m68k/ppc64/s390x/x86_64`); QEMU `-dump-vmstate`; checker args `-s <src_json> -d <dst_json>`.
- **Dependencies:** Host `subprocess`, QEMU binary, archived vmstate JSON fixtures, checker script under `scripts/`.
- **Integration role:** Migration compatibility guardrail; catches vmstate schema/semantic drift.
- **Risks:** Explicitly marked flaky/false positives; arch-key lookup can fail for unsupported arches; compatibility failures may be real migration bugs or checker limitations.
- **Study notes:** Failure message documents triage paths: fix migration bug, extend `changed_names`, or drop problematic field.

### `sources/virtualization-containers/qemu/tests/functional/generic/test_vnc.py`
- **Purpose:** Functional coverage for VNC runtime behavior: availability, password-change semantics, and live listen-address updates.
- **Important symbols/config:** `VMLaunchFailure` handling in `launch_guarded`; QMP commands `query-vnc`, `change-vnc-password`, `display-update`; socket probe helper `check_connect`; dynamic ports via `Ports().find_free_ports(3)`.
- **Dependencies:** VNC build support, crypto backend (DES for some modes), local TCP stack, QEMU QMP/HMP command support.
- **Integration role:** Validates both startup configuration (`-vnc ...`) and runtime reconfiguration contract (`display-update`).
- **Risks:** Network timing/race potential in connect checks; skips on missing VNC/crypto can hide regressions in constrained environments; asserts exact error strings.
- **Study notes:** `launch_guarded` centralizes expected platform/build variability and is key to keeping tests portable across feature matrices.

