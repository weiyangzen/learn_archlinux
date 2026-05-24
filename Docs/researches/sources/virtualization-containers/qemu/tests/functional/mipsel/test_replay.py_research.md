# Research: sources/virtualization-containers/qemu/tests/functional/mipsel/test_replay.py

Source group: `group-036841-0a306404f772`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/functional/mipsel/meson.build`

- **Purpose**: Declares the MIPSEL functional test suite composition and per-suite timeout overrides for Meson-driven test orchestration.
- **Important symbols/configuration**:
  - `test_mipsel_timeouts`: custom timeouts (`malta: 420`, `replay: 480`), indicating these suites are expected to run longer than defaults.
  - `tests_mipsel_system_thorough`: enabled thorough suites in order: `malta`, `replay`, `tuxrun`.
- **Dependencies**: Consumed by QEMU’s Meson test infrastructure; names must match underlying test suite registrations.
- **Integration role**: Acts as the entrypoint metadata tying Python test files into the broader `system_thorough` matrix for MIPSEL.
- **Risks**:
  - Timeout drift can cause flaky CI (too short) or slow feedback (too long).
  - Name mismatch between this list and actual test modules can silently skip intended coverage.
- **Study notes**:
  - Treat this file as scheduling/control-plane config, not test logic.
  - Useful first stop when debugging “suite not running” or timeout failures.

## `sources/virtualization-containers/qemu/tests/functional/mipsel/test_malta.py`

- **Purpose**: Functional boot/console tests for MIPS little-endian Malta machine, covering nanoMIPS kernels, Debian Wheezy guest boot, and YAMON ROM monitor interaction.
- **Important symbols/configuration**:
  - `MaltaMachineConsole(LinuxKernelTest)`: kernel boot tests using `-machine malta`, CPU `I7200`, serial console, and `mem=256m@@0x0`.
  - Kernel assets: `ASSET_KERNEL_4K/16K/64K` (compressed nanoMIPS kernel variants).
  - `do_test_mips_malta32el_nanomips()`: shared boot path; validates `Kernel command line: ...` appears.
  - Wheezy assets: `ASSET_WHEEZY_KERNEL`, `ASSET_WHEEZY_DISK`.
  - `test_wheezy()`: marked `@skipFlakyTest(...)`; delegates to `mips_check_wheezy(...)` with initrd hash verification inputs.
  - `MaltaMachineYAMON(QemuSystemTest)`: boots `-bios` from extracted `yamon-02.22.bin`, waits for `YAMON>` prompt via interactive console helpers.
- **Dependencies**:
  - `qemu_test` framework primitives (`QemuSystemTest`, `LinuxKernelTest`, `Asset`, console wait/interrupt helpers, flaky-skip decorator).
  - Cross-module helper: `mips.test_malta.mips_check_wheezy`.
  - External artifact hosting (HTTP/HTTPS URLs) and checksum validation.
- **Integration role**:
  - Provides core non-replay MIPSEL Malta runtime validation in thorough suite.
  - Extends coverage beyond Linux kernel boot to firmware monitor behavior.
- **Risks**:
  - External asset availability/network instability can fail tests despite valid code.
  - `test_wheezy` already known flaky (tracked issue), reducing deterministic CI signal.
  - Hardcoded CPU/memory/kernel args may age poorly as machine defaults evolve.
- **Study notes**:
  - Focus on the shared boot helper plus console pattern checks; they define pass criteria.
  - Compare with replay test file for parity of command line and kernel assets.
  - YAMON test is firmware-path coverage, not guest OS-path coverage.

## `sources/virtualization-containers/qemu/tests/functional/mipsel/test_replay.py`

- **Purpose**: Record/replay validation for MIPSEL Malta nanoMIPS boots, ensuring deterministic replay behavior.
- **Important symbols/configuration**:
  - `MipselReplay(ReplayKernelBase)` uses same kernel asset trio (`4K/16K/64K`) as functional Malta tests.
  - `do_test_replay_mips_malta32el_nanomips()`:
    - machine: `malta`
    - CPU: `I7200`
    - command line: common args + `mem=256m@@0x0 console=ttyS0`
    - success pattern: `Kernel command line: ...`
    - replay execution via `run_rr(..., shift=5)`.
  - Each concrete test is `@skipSlowTest()` to gate runtime-heavy replay jobs.
- **Dependencies**:
  - `ReplayKernelBase` and its `run_rr` mechanism.
  - `qemu_test.Asset` for fetch/uncompress with hashes.
- **Integration role**:
  - Complements `test_malta.py` by validating time-travel/replay subsystem under equivalent boot conditions.
- **Risks**:
  - Slow tests may be frequently skipped in some pipelines, lowering replay regression detection.
  - Replay sensitivity to timing/environment could still produce intermittent failures.
- **Study notes**:
  - Asset/command-line parity with `test_malta.py` is intentional; differences isolate replay layer behavior.
  - Investigate `shift=5` semantics in `ReplayKernelBase` when tuning stability/performance.

## `sources/virtualization-containers/qemu/tests/functional/mipsel/test_tuxrun.py`

- **Purpose**: Boots known-good tuxboot/tuxrun-style MIPSEL artifacts to validate a realistic baseline execution path similar to LKFT workflows.
- **Important symbols/configuration**:
  - `TuxRunMipsELTest(TuxRunBaselineTest)` with pinned assets:
    - kernel: `buildroot/20241119/mips32el/vmlinux`
    - rootfs: `buildroot/20241119/mips32el/rootfs.ext4.zst`
  - `test_mips32el()` sets:
    - machine: `malta`
    - CPU: `mips32r6-generic`
    - root device: `sda`
    - `wait_for_shutdown=False`
    - drive config: `driver=ide-hd,bus=ide.0,unit=0`
    - boot flow via `common_tuxrun(...)`.
- **Dependencies**:
  - `qemu_test.tuxruntest.TuxRunBaselineTest` abstraction.
  - Remote tuxboot storage and checksum verification.
- **Integration role**:
  - Adds distro-like, end-to-end guest boot coverage distinct from handcrafted kernel-only tests.
  - Broadens confidence for CI environments modeling tuxrun/LKFT execution.
- **Risks**:
  - Asset URL freshness/version pin (`20241119`) can become stale or removed.
  - `wait_for_shutdown=False` means pass criteria likely depend on baseline hooks rather than full poweroff path.
  - CPU differs from other MIPSEL tests (`mips32r6-generic` vs `I7200`), which is good for coverage but can complicate failure triage.
- **Study notes**:
  - Review `TuxRunBaselineTest.common_tuxrun()` to understand exact success checkpoints.
  - Cross-check root/drive mapping assumptions against Malta IDE topology when debugging boot failures.

