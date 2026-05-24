# Research: sources/virtualization-containers/qemu/tests/functional/microblaze/test_s3adsp1800.py

Source group: `group-036837-8444017659dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/microblaze/meson.build`
- **Purpose:** Defines the MicroBlaze functional test set marked as “thorough.”
- **Important symbols/config:**
  - `tests_microblaze_system_thorough = ['replay', 's3adsp1800']`
- **Dependencies:** Meson test-discovery conventions in QEMU’s test harness (this list is consumed by higher-level Meson logic).
- **Integration role:** Acts as the selector/gate for which MicroBlaze system tests run in the thorough tier.
- **Risks:**
  - If file/module names diverge from list entries (`replay`, `s3adsp1800`), tests may be skipped or mis-grouped.
- **Study notes:** Confirm where `tests_microblaze_system_thorough` is aggregated to understand CI coverage and default vs thorough execution.

### `sources/virtualization-containers/qemu/tests/functional/microblaze/test_replay.py`
- **Purpose:** Replay/record-replay validation for booting a MicroBlaze kernel on `petalogix-s3adsp1800` and checking console output.
- **Important symbols/config:**
  - `MicroblazeReplay(ReplayKernelBase)`
  - `ASSET_DAY17` (remote tarball + SHA-256)
  - `test_microblaze_s3adsp1800()`
  - `self.set_machine('petalogix-s3adsp1800')`
  - `self.run_rr(..., self.REPLAY_KERNEL_COMMAND_LINE, 'QEMU advent calendar')`
- **Dependencies:**
  - `qemu_test.Asset`
  - `replay_kernel.ReplayKernelBase` (provides `run_rr`, command line constants, test runner glue)
  - External artifact host: `qemu-advcal.gitlab.io`
- **Integration role:** Covers deterministic replay behavior for a known boot artifact, complementing plain boot tests.
- **Risks:**
  - External download availability/integrity is a hard dependency.
  - Expected output string matching (`'QEMU advent calendar'`) can be brittle if guest output changes.
- **Study notes:** Compare with non-replay `s3adsp1800` tests to see what replay-specific guarantees (record/replay determinism) are asserted beyond boot success.

### `sources/virtualization-containers/qemu/tests/functional/microblaze/test_s3adsp1800.py`
- **Purpose:** Functional boot tests for MicroBlaze `petalogix-s3adsp1800` in both big-endian and little-endian modes, including guest interaction.
- **Important symbols/config:**
  - `MicroblazeMachine(QemuSystemTest)`
  - `ASSET_IMAGE_BE` (`day17.tar.xz`, SHA-256)
  - `ASSET_IMAGE_LE` (`day13.tar.gz`, SHA-256)
  - `test_microblaze_s3adsp1800_big_endian()`
    - boots `day17/ballerina.bin`
    - waits for `"This architecture does not have kernel memory protection"`
  - `test_microblaze_s3adsp1800_little_endian()`
    - `require_netdev('user')`
    - `-M endianness=little`
    - `-nic user,tftp=<tftproot>`
    - login flow + TFTP fetch + md5 verification (`821cd3...`)
- **Dependencies:**
  - `qemu_test` helpers: `QemuSystemTest`, `Asset`, `wait_for_console_pattern`, `exec_command_and_wait_for_pattern`
  - User-mode networking and TFTP support in test environment
  - External asset hosts (`qemu-advcal.gitlab.io`, `qemu-advent-calendar.org`)
- **Integration role:** Primary architecture coverage test for machine boot behavior and basic runtime networking/file transfer path.
- **Risks:**
  - Documented flakiness in big-endian boot (kernel may hang after early message), reducing assertion depth.
  - Little-endian path depends on network/TFTP timing and guest tool availability, increasing CI nondeterminism risk.
  - One asset URL uses plain HTTP, potentially weaker transport guarantees.
- **Study notes:** The BE test intentionally asserts an early kernel line only; investigate historical failures before tightening checks. LE test doubles as regression coverage for `endianness=little` plus user-net TFTP plumbing.

