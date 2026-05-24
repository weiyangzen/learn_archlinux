# Research: sources/virtualization-containers/qemu/tests/functional/mips/test_replay.py

Source group: `group-036838-541d29329a31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/mips/meson.build`
- **Purpose:** Registers MIPS functional test variants and per-target timeout tuning for QEMU’s Meson test harness.
- **Important symbols/configuration:**
  - `test_mips_timeouts = { 'malta': 480 }`: extends timeout for Malta tests (likely due to slow boot/network/image steps).
  - `tests_mips_system_thorough = ['malta', 'replay', 'tuxrun']`: declares the thorough system-test set for MIPS.
- **Dependencies:** Meson-based QEMU test discovery/runner conventions; names must match test modules/suites elsewhere.
- **Integration role:** Acts as the suite index and runtime policy layer (which MIPS tests run, and how long they may take).
- **Risks:**
  - Timeout drift if tests get slower/faster.
  - Name-list mismatch can silently exclude intended coverage.
- **Study notes:** Cross-check how `tests_mips_system_thorough` is consumed by top-level functional test orchestration and CI presets.

### `sources/virtualization-containers/qemu/tests/functional/mips/test_malta.py`
- **Purpose:** End-to-end functional validation for big-endian 32-bit MIPS Malta boot flows (kernel-only, initrd/cpio, and Wheezy disk image path).
- **Important symbols/configuration:**
  - Helpers:
    - `mips_run_common_commands(...)`: validates core platform visibility (`uname`, interrupts, devices, ioports).
    - `mips_check_wheezy(...)`: boots qcow2 image with NIC/device checks, HTTP download validation, SMBus/MTD/PCH-style probes.
  - Test class: `MaltaMachineConsole(LinuxKernelTest)`.
  - Assets pinned by SHA256: Debian kernel packages, initrd, Wheezy kernel/disk.
  - VM setup knobs: `-kernel`, `-initrd`, `-append`, `-drive snapshot=on`, `-netdev user` with `tftp`/`hostfwd`, `-device <nic>`, `-no-reboot`.
  - Decorator: `@skipFlakyTest(...)` on `test_wheezy`.
- **Dependencies:**
  - `qemu_test` APIs (`LinuxKernelTest`, `Asset`, command/pattern wait helpers, flaky skip).
  - External artifact hosts: `snapshot.debian.org`, `github.com/groeck/...`, `people.debian.org`.
  - Guest userspace tools (`ip`, `route`, `tftp`, `md5sum`, `lspci`).
- **Integration role:** Primary functional confidence suite for Malta machine/device plumbing and guest I/O behavior; validates real guest interactions, not just boot banner.
- **Risks:**
  - Network/external asset availability and long-term URL stability.
  - Output-pattern brittleness (`grep`/prompt matching sensitive to guest changes).
  - Flaky Wheezy path already acknowledged via skip.
  - Legacy guest/tool assumptions (`python -m SimpleHTTPServer`, old distro behaviors).
- **Study notes:** Map each probe string to expected emulated devices (XT-PIC, `ata_piix`, PIIX4 SMBus, GT-64120, MTD layout) to understand hardware coverage depth.

### `sources/virtualization-containers/qemu/tests/functional/mips/test_replay.py`
- **Purpose:** Validates record/replay determinism for MIPS Malta boot scenarios.
- **Important symbols/configuration:**
  - Class `MipsReplay(ReplayKernelBase)`.
  - `test_replay_mips_malta`: Debian 2.6.32 kernel boot replay, flaky-skipped.
  - `test_replay_mips_malta_cpio`: Debian 4.5 + initrd replay, marked slow.
  - Core call: `self.run_rr(..., shift=5, args=...)` with console success patterns.
- **Dependencies:**
  - `replay_kernel.ReplayKernelBase` and `qemu_test` decorators/assets.
  - Same external kernel/initrd asset pipeline as functional tests.
- **Integration role:** Adds deterministic execution coverage layer, complementary to normal functional boot tests.
- **Risks:**
  - Replay tests are sensitive to timing and host variability (`shift=5` tuning may age poorly).
  - Existing flaky marker indicates known instability.
  - Slow classification can reduce default CI exposure.
- **Study notes:** Inspect `ReplayKernelBase.run_rr` semantics (record phase, replay phase, assertions) to understand failure modes and what `shift` compensates for.

### `sources/virtualization-containers/qemu/tests/functional/mips/test_tuxrun.py`
- **Purpose:** Runs Malta using tuxrun-style known-good kernel/rootfs artifacts to mirror LKFT-like regression workflows.
- **Important symbols/configuration:**
  - Class `TuxRunMipsTest(TuxRunBaselineTest)`.
  - Assets: buildroot MIPS32 kernel/rootfs from `storage.tuxboot.com` with pinned hashes.
  - `test_mips32` sets:
    - `machine='malta'`
    - `cpu='mips32r6-generic'`
    - `root='sda'`
    - `wait_for_shutdown=False`
    - drive wiring `driver=ide-hd,bus=ide.0,unit=0`
  - Execution via `common_tuxrun(...)`.
- **Dependencies:**
  - `qemu_test.tuxruntest.TuxRunBaselineTest` abstraction.
  - Tuxboot-hosted artifacts and compression support (`.ext4.zst` handling in framework).
- **Integration role:** Provides a modern baseline-boot/regression path aligned with external kernel test ecosystems, distinct from Debian snapshot fixtures.
- **Risks:**
  - Artifact recency/availability tied to dated build path (`20241119`) and external storage uptime.
  - `wait_for_shutdown=False` can miss graceful shutdown regressions.
  - CPU/model/root-device assumptions may break if baseline images change expectations.
- **Study notes:** Compare this tuxrun flow with `test_malta.py` checks to identify coverage gaps (tuxrun focuses on baseline boot path, less on deep device probing).

