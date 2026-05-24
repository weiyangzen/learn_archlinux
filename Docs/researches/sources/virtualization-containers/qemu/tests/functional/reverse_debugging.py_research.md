# Research: sources/virtualization-containers/qemu/tests/functional/reverse_debugging.py

Source group: `group-036825-e7ab81c0de36`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/aspeed.py`
- **Purpose**: Shared helper test class for boot/console validation of ASPEED BMC images (OpenBMC, Buildroot, SDK) in functional QEMU tests.
- **Important symbols/config**:
  - `AspeedTest(LinuxKernelTest)`: base with reusable scenario methods.
  - `do_test_arm_aspeed_openbmc(...)`: asserts boot chain and systemd hostname.
  - `do_test_arm_aspeed_buildroot_start(...)`: requires user networking, validates DHCP lease, performs login (`root` / `passw0rd`).
  - `do_test_arm_aspeed_buildroot_poweroff()`: checks graceful halt.
  - `do_test_arm_aspeed_sdk_start(...)`: lighter boot smoke test.
  - `generate_otpmem_image()`: writes patterned OTP memory image in scratch space.
- **Dependencies**: `qemu_test.LinuxKernelTest`, `exec_command_and_wait_for_pattern`, QEMU console output stability, netdev `user` for network cases.
- **Integration role**: Utility layer consumed by architecture-specific test files to avoid duplicated ASPEED boot/login logic.
- **Risks**:
  - Fragile exact-string matching (U-Boot/kernel/systemd text changes break tests).
  - Hardcoded credentials and expected lease IP assume fixed guest config.
  - `machine.removesuffix('-bmc')` and hostname expectations may drift from image behavior.
- **Study notes**: Compare call sites in `arm/` tests to map which image assets feed each helper and where OTP image is attached.

### `sources/virtualization-containers/qemu/tests/functional/meson.build`
- **Purpose**: Registers and parametrizes all functional tests in Meson, including quick/thorough suites and pre-cache targets.
- **Important symbols/config**:
  - Early skip when `tcg_interpreter` or `host_os == 'windows'`.
  - Per-target `subdir(...)` inclusion and loop over `target_dirs`.
  - Suite selection:
    - `quick`: default runtime path (`func-quick`, `func-<target>`).
    - `thorough`: extra suite tags and `pyvenv_functests_group` dep.
  - Environment vars:
    - `QEMU_TEST_QEMU_BINARY`, `QEMU_TEST_QEMU_IMG`, `QEMU_TEST_GDB`, `MESON_BUILD_ROOT`, `PYTHONPATH`.
  - Precache `custom_target('func-precache-*')` with `QEMU_TEST_PRECACHE`.
  - Timeout map via optional `test_<target>_timeouts`.
- **Dependencies**: Meson variables (`target_dirs`, `emulators`, `tests_*`), Python test runner, ROM/keymap targets, emulator/plugin modules.
- **Integration role**: Central orchestration glue between build artifacts and Python functional test execution in CI/local `make check`.
- **Risks**:
  - Dynamic variable naming can silently omit tests if names mismatch.
  - Known Meson pre-cache dependency bug is worked around; future Meson changes may require refactor.
  - Timeout defaults (90s) may under/over-fit per target.
- **Study notes**: Trace where `tests_<target>_<sysmode>_<speed>` are defined to understand exact test inventory and coverage gaps.

### `sources/virtualization-containers/qemu/tests/functional/migration.py`
- **Purpose**: Base class for VM migration functional tests (TCP, UNIX socket, `exec:` with socat).
- **Important symbols/config**:
  - `MigrationTest(QemuSystemTest)`, `timeout = 10`.
  - `migration_finished(vm)`: checks QMP `query-migrate` status.
  - `assert_migration(...)`: validates both sides reach `completed`; status checks `running` on dst and `postmigrate` on src.
  - `migrate_vms(...)` and `migrate(...)`: start incoming dst, launch src, issue QMP migrate commands.
  - URI helpers: `migration_with_tcp_localhost[_vms]`, `migration_with_unix`, `migration_with_exec`.
- **Dependencies**: QMP commands (`migrate`, `migrate-incoming`, `query-migrate`, `query-status`), `Ports` allocator, optional `socat` (`which`).
- **Integration role**: Reusable migration workflow used by target-specific tests to validate transport backends consistently.
- **Risks**:
  - Polling loops with short fixed timeout can flake on slow hosts/CI load.
  - Assumes specific terminal statuses; intermediate or alternate status behavior could fail tests.
  - `exec:` path relies on external `socat`.
- **Study notes**: Review subclasses for transport-specific args/devices to see what migration state (RAM-only vs device state) is actually exercised.

### `sources/virtualization-containers/qemu/tests/functional/multiprocess.py`
- **Purpose**: Validates multiprocess QEMU with PCI proxy/remote device plumbing.
- **Important symbols/config**:
  - `Multiprocess(QemuSystemTest)` with `KERNEL_COMMON_COMMAND_LINE`.
  - `do_test(...)`: requires `kvm` accelerator and device `x-pci-proxy-dev`.
  - Builds UNIX `socketpair`; passes FDs to:
    - remote VM (`-machine x-remote`, `x-remote-object`)
    - proxy/main VM (`x-pci-proxy-dev`)
  - Boots kernel+initrd, mounts sysfs, checks PCI uevent contains `PCI_ID=1000:0012`.
- **Dependencies**: Host KVM, QEMU experimental multiprocess devices/options, kernel/initrd assets, console exec helpers.
- **Integration role**: End-to-end functional check that split-process device model is discoverable by guest PCI subsystem.
- **Risks**:
  - High host/environment coupling (KVM + device availability).
  - FD passing and launch ordering issues can produce hard-to-debug intermittent failures.
  - String-based guest assertion may fail with kernel/userspace output changes.
- **Study notes**: Inspect architecture-specific callers for concrete kernel cmdline/machine types and expected device IDs beyond `lsi53c895a`.

### `sources/virtualization-containers/qemu/tests/functional/pylintrc`
- **Purpose**: Pylint policy tuned for functional test code style/noise level.
- **Important symbols/config**:
  - Design thresholds (`max-args=9`, `max-statements=50`, etc.) relaxed for test helpers.
  - Confidence filter limited to `HIGH`, `CONTROL_FLOW`, `INFERENCE`, `INFERENCE_FAILURE`.
  - Broad disable list (docstring checks, logging format checks, several style preferences).
  - Similarity detection threshold `min-similarity-lines=20`.
- **Dependencies**: Pylint tooling in lint/test pipeline.
- **Integration role**: Keeps lint useful while tolerating repetitive, scenario-driven test patterns.
- **Risks**:
  - Disabled checks may hide maintainability issues (e.g., complexity/local var growth).
  - Future lint version changes may introduce new warnings not covered here.
- **Study notes**: Compare with repo-wide pylint config to identify functional-test-specific policy deviations.

### `sources/virtualization-containers/qemu/tests/functional/replay_kernel.py`
- **Purpose**: Base for record/replay kernel boot tests, including replay log validation tooling.
- **Important symbols/config**:
  - `ReplayKernelBase(LinuxKernelTest)`, `timeout=180`.
  - `REPLAY_KERNEL_COMMAND_LINE = 'printk.time=1 panic=-1 '`.
  - `run_vm(...)`: runs QEMU with `-icount shift=...,rr={record|replay},rrfile=...`, boots kernel, validates console, handles shutdown/wait.
  - `run_replay_dump(...)`: executes `./scripts/replay-dump.py -f <rrfile>`, fails test on non-zero.
  - `run_rr(...)`: record pass then replay pass, logs overhead ratio.
- **Dependencies**: TCG requirement, Linux kernel asset, replay-dump script, subprocess execution.
- **Integration role**: Common harness for architecture-specific deterministic replay validation.
- **Risks**:
  - Timing/perf sensitivity (record vs replay elapsed ratio can vary heavily by host load).
  - External script path assumption (`./scripts/replay-dump.py`) tied to repo execution context.
  - Console pattern strictness can cause false negatives.
- **Study notes**: Check subclasses for chosen console patterns/args; that defines practical replay coverage depth.

### `sources/virtualization-containers/qemu/tests/functional/reverse_debugging.py`
- **Purpose**: Tests GDB reverse-debug support over QEMU replay (`reverse-stepi`, `reverse-continue`).
- **Important symbols/config**:
  - `ReverseDebugging(LinuxKernelTest)`, `STEPS = 10`.
  - `run_vm(...)`: launches record/replay with `-icount ... rrsnapshot=init`; replay adds `-gdb tcp::<port> -S`.
  - `reverse_debugging(...)`:
    - gated by `skipIfMissingImports("pygdbmi")` and `skipIfMissingEnv("QEMU_TEST_GDB")`
    - requires TCG
    - creates qcow2 via `qemu-img create -f qcow2 ... 128M`
    - records until `icount > STEPS`, then replays under GDB.
  - `reverse_debugging_run(...)`: verifies arch support, feature negotiation (`ReverseStep+`, `ReverseContinue+`), forward/backward stepping consistency, breakpoint setup, replay-break, reverse-continue target PC.
- **Dependencies**: QEMU gdbstub, external GDB binary (`QEMU_TEST_GDB`), `pygdbmi`, `qemu-img`, `Ports`, QMP replay APIs.
- **Integration role**: High-value correctness test bridging replay engine, debug stub protocol, and instruction-order determinism.
- **Risks**:
  - Busy-wait loop (`while vm_get_icount <= STEPS: pass`) may consume CPU and be timing-sensitive.
  - Depends on GDB output text/protocol features that may differ by version.
  - Assumptions about instruction re-execution order near breakpoints may be architecture/workload sensitive.
- **Study notes**: Good candidate for robustness improvements (bounded waits/sleeps, richer diagnostics on PC mismatches, explicit gdb version logging).

