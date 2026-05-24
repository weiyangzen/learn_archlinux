# Research: sources/virtualization-containers/qemu/tests/functional/mips64el/test_loongson3v.py

Source group: `group-036840-20ce35aebebf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/functional/mips64el/meson.build`
- **Purpose**: Defines the mips64el functional test suite composition and per-test timeout overrides for QEMU’s Meson test harness.
- **Important symbols/config**:
  - `test_mips64el_timeouts`: custom timeouts (`malta: 420`, `replay: 180`) indicating these tests are expected to run longer than defaults.
  - `tests_mips64el_system_thorough`: ordered list of “thorough” system tests: `fuloong2e`, `loongson3v`, `malta`, `replay`, `tuxrun`.
- **Dependencies**: Meson build/test machinery consuming these variables from surrounding test definitions.
- **Integration role**: Acts as the scheduler-facing manifest for which mips64el scenarios run in the thorough tier and how long CI should wait.
- **Risks**:
  - Timeout drift can cause flaky CI (too short) or slow feedback (too long).
  - Test list omissions/additions here directly change coverage.
- **Study notes**:
  - Correlate these names with `test_*.py` filenames for suite membership.
  - Compare timeout values to historical runtime in CI before changing.

## `sources/virtualization-containers/qemu/tests/functional/mips64el/test_fuloong2e.py`
- **Purpose**: Boots Linux on `fuloong2e` and validates serial-console boot observability; includes one trusted baseline test and one untrusted/env-gated legacy kernel test.
- **Important symbols/config**:
  - `class MipsFuloong2e(LinuxKernelTest)`, `timeout = 60`.
  - `ASSET_KERNEL`: Debian `linux-image-3.16.0-6-loongson-2e` package with SHA256 pin.
  - `test_linux_kernel_3_16`: extracts `boot/vmlinux-...`, boots with `console=ttyS0`, checks kernel command line echo.
  - `test_linux_kernel_2_6_27_isa_serial`: guarded by `@skipUntrustedTest()` and `RESCUE_YL_PATH`; verifies local file checksum and expected console strings.
- **Dependencies**:
  - `qemu_test` framework (`LinuxKernelTest`, `Asset`, console wait helpers, skip decorators).
  - Host `sha256sum` command and env var `RESCUE_YL_PATH` for the legacy test.
- **Integration role**: Provides board-specific smoke coverage for Lemote/Loongson-2E boot path and ISA/southbridge-related legacy behavior.
- **Risks**:
  - External/archive asset availability and network trust constraints.
  - Legacy rescue kernel path is local/manual and easy to misconfigure.
- **Study notes**:
  - This file validates boot progression via console text, not full userland functionality.
  - The second test is intentionally optional and suited for controlled environments.

## `sources/virtualization-containers/qemu/tests/functional/mips64el/test_loongson3v.py`
- **Purpose**: Minimal firmware boot test for `loongson3-virt` using PMON BIOS, verifying serial output appears.
- **Important symbols/config**:
  - `class MipsLoongson3v(QemuSystemTest)`, `timeout = 60`.
  - `ASSET_PMON`: PMON binary from loongson-community release, checksum pinned.
  - `test_pmon_serial_console` (`@skipUntrustedTest()`): boots with `-bios` and waits for `CPU GODSON3 BogoMIPS:`.
- **Dependencies**:
  - `qemu_test` (`QemuSystemTest`, `Asset`, wait helper, skip decorator).
  - External GitHub-hosted firmware blob.
- **Integration role**: Covers non-kernel firmware/bootloader boot path for Loongson3 virtual platform.
- **Risks**:
  - Untrusted-network gating means this may be skipped in strict CI lanes.
  - Single-string assertion gives shallow validation depth.
- **Study notes**:
  - Useful as an early boot sanity test; pair with richer kernel tests elsewhere for deeper coverage.

## `sources/virtualization-containers/qemu/tests/functional/mips64el/test_malta.py`
- **Purpose**: Main functional coverage for mips64el `malta`, including kernel boot smoke tests, initrd-based guest command checks, wheezy disk boot, framebuffer logo detection, and reuse of 32-bit YAMON tests.
- **Important symbols/config**:
  - `class MaltaMachineConsole(LinuxKernelTest)`:
    - `test_mips64el_malta`: Debian 2.6.32 kernel package extraction + serial command-line verification.
    - `test_mips64el_malta_5kec_cpio` (`@skipUntrustedTest()`): boots `5KEc` with initrd, checks `Boot successful.`, runs guest commands (`/proc/cpuinfo`, `uname -a`, `reboot`) via `exec_command_and_wait_for_pattern`.
    - `test_wheezy` (`@skipFlakyTest(...)`): boots wheezy qcow2 via shared helper `mips_check_wheezy(...)` with expected hash/download checks.
  - `class MaltaMachineFramebuffer(LinuxKernelTest)` (`@skipIfMissingImports('numpy','cv2')`, `timeout=30`):
    - `do_test_i6400_framebuffer_logo`: boots `I6400` with framebuffer console, takes HMP `screendump`, template-matches Linux Tux logo with OpenCV, asserts logo count `>= cpu_cores_count`.
    - 1-core test active; 7/8-core variants marked flaky.
  - Cross-import: `from mipsel.test_malta import MaltaMachineYAMON` adds 32-bit mipsel tests into this module.
- **Dependencies**:
  - `qemu_test` helpers/decorators, `mips.test_malta` and `mipsel.test_malta` shared test logic.
  - Runtime Python deps: `numpy`, `cv2` for framebuffer tests.
  - Multiple remote assets (Debian snapshot, GitHub blobs, people.debian.org).
- **Integration role**: Highest-coverage mips64el board test file; blends regression smoke, guest interaction, graphics verification, and shared cross-arch test reuse.
- **Risks**:
  - Significant flakiness/network sensitivity due to many external artifacts and heavy boot scenarios.
  - Vision-based assertions depend on screendump/HMP support and image matching threshold (`0.95`), which may vary by rendering changes.
  - Imported external tests can broaden scope unexpectedly when upstream changes.
- **Study notes**:
  - Distinguish “console-only” checks from “in-guest command execution” checks.
  - Framebuffer path is more integration-heavy than typical functional tests and is dependency-gated.

## `sources/virtualization-containers/qemu/tests/functional/mips64el/test_replay.py`
- **Purpose**: Verifies record/replay (`run_rr`) behavior for mips64el `malta` under two boot setups.
- **Important symbols/config**:
  - `class Mips64elReplay(ReplayKernelBase)`.
  - `test_replay_mips64el_malta` (`@skipFlakyTest(issue 2013)`): Debian 2.6.32 kernel extraction, serial command-line pattern check via replay.
  - `test_replay_mips64el_malta_5kec_cpio` (`@skipUntrustedTest()` + same flaky tag): `5KEc` + initrd boot, expects `Boot successful.`, passes `args=('-initrd', initrd_path)`.
  - Both use `shift=5` tuning for replay timing behavior.
- **Dependencies**:
  - `ReplayKernelBase` (from `replay_kernel`) and `qemu_test` assets/decorators.
  - Same external kernel/initrd artifacts used in non-replay Malta tests.
- **Integration role**: Adds deterministic replay regression coverage on top of standard boot flows, targeting QEMU replay subsystem correctness.
- **Risks**:
  - Explicitly known flakiness (linked issue) indicates instability in this lane.
  - Replay timing sensitivity (`shift`) may require adjustment across environments.
- **Study notes**:
  - Good companion to `test_malta.py`: same workloads, different execution mode (RR vs normal run).

## `sources/virtualization-containers/qemu/tests/functional/mips64el/test_tuxrun.py`
- **Purpose**: Boots known-good TuxRun/TuxBoot buildroot assets on mips64el to validate baseline kernel+rootfs boot path close to LKFT-style usage.
- **Important symbols/config**:
  - `class TuxRunMips64ELTest(TuxRunBaselineTest)`.
  - Asset pins:
    - `ASSET_MIPS64EL_KERNEL` (`.../20241119/mips64el/vmlinux`)
    - `ASSET_MIPS64EL_ROOTFS` (`.../20241119/mips64el/rootfs.ext4.zst`)
  - `test_mips64el`: sets `machine='malta'`, `self.root="sda"`, `self.wait_for_shutdown=False`, drive wiring `driver=ide-hd,bus=ide.0,unit=0`, then calls `common_tuxrun(...)`.
- **Dependencies**:
  - `qemu_test.tuxruntest.TuxRunBaselineTest`.
  - Remote tuxboot storage assets.
- **Integration role**: Standardized “known-good image” baseline test, likely used to detect regressions independent of distro-specific old kernels.
- **Risks**:
  - External storage availability and artifact lifecycle risk.
  - `wait_for_shutdown=False` may reduce post-boot lifecycle validation depth.
- **Study notes**:
  - This is a portability/regression baseline, not a deep feature test.
  - Asset date (`20241119`) implies fixed snapshot-style reproducibility via checksum pinning.

