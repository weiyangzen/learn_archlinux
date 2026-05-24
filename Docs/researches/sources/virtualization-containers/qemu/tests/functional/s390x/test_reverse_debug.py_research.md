# Research: sources/virtualization-containers/qemu/tests/functional/s390x/test_reverse_debug.py

Source group: `group-036849-6eec63c15c2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/s390x/meson.build`
- **Purpose**: Declares the s390x functional test inventory and per-test timeout overrides for QEMU’s Meson test harness.
- **Important symbols/config**:
  - `test_s390x_timeouts = {'ccw_virtio': 420}`: extends runtime budget for the heavy device/hotplug test.
  - `tests_s390x_system_quick = ['vmstate', 'reverse_debug']`: fast lane selection.
  - `tests_s390x_system_thorough = [...]`: broader coverage set including boot paths, PXE, replay, topology, tuxrun.
- **Dependencies**: Meson test orchestration conventions used by QEMU’s functional test framework.
- **Integration role**: Entry point that decides which s390x tests run in quick vs thorough CI profiles.
- **Risks**: Misclassification (quick vs thorough) can hide regressions or slow pipelines; stale timeout values can cause false failures.
- **Study notes**: Cross-check these names against actual test module names and CI jobs to ensure coverage is active.

---

### `sources/virtualization-containers/qemu/tests/functional/s390x/test_boot_4k.py`
- **Purpose**: Verifies s390x boot behavior from a 4K-sector DASD-like image, including boot menu and `loadparm` selection paths.
- **Important symbols/config**:
  - `ASSET_DISK`: compressed raw image fixture with checksum pinning.
  - `basic_machine_setup()`: shared machine+blockdev setup (`s390-ccw-virtio`, `-blockdev driver=file`).
  - Test matrix: default boot, `loadparm` via `-machine` and `-device`, CCW vs PCI vs SCSI, menu rendering/timeout.
  - `@skipFlakyTest(...)` on PCI loadparm case.
- **Dependencies**: `QemuSystemTest`, `Asset`, console pattern helpers; external disk image hosted on GitHub.
- **Integration role**: Guards firmware/bootloader behavior for non-512-byte sector media and multi-entry kernel selection logic.
- **Risks**: Asset availability drift; brittle string matching on kernel versions/menu text; known flaky PCI path.
- **Study notes**: This is firmware/boot UX validation more than kernel functionality; useful to track regressions in IPL/zIPL menu handling and block geometry detection.

---

### `sources/virtualization-containers/qemu/tests/functional/s390x/test_ccw_virtio.py`
- **Purpose**: End-to-end s390x guest validation for mixed CCW and zPCI virtio devices, including hotplug/unplug and QMP/HMP interactions.
- **Important symbols/config**:
  - Multiple pinned kernel/initrd assets (Debian installer, Fedora 31 rescue).
  - `timeout = 120`; custom `wait_for_console_pattern` panic guard.
  - `test_s390x_devices`: checks sysfs enumeration, virtio feature bits, `/dev/hwrng`, CRW handling, add/remove devices, balloon behavior.
  - `test_s390x_fedora`: validates CLI propagation (CPU/mem/name/uuid/MAC), optional flaky GPU framebuffer screendump, virtio-crypto hotplug, SCLP CPI event/QOM properties.
- **Dependencies**: `qemu_test` command execution helpers, QMP events/commands, guest userspace tools (`dmesg`, `lspci`, `lscss`), environment flag `QEMU_TEST_FLAKY_TESTS`.
- **Integration role**: High-value system integration test spanning device models, bus semantics, runtime hotplug, and guest-visible metadata.
- **Risks**: Very environment-sensitive (guest timing, device probe races); external assets; flaky branches gated by env var.
- **Study notes**: Good reference for QMP event-driven assertions (`DEVICE_DELETED`, `SCLP_CPI_INFO_AVAILABLE`) and sysfs-level device validation patterns.

---

### `sources/virtualization-containers/qemu/tests/functional/s390x/test_pxelinux.py`
- **Purpose**: Tests s390x PXELINUX config-driven network boot selection logic (`pxelinux.cfg`) beyond basic TFTP boot.
- **Important symbols/config**:
  - `PXELINUX_CFG_CONTENTS`: multi-label config with default/append/initrd/kernel entries.
  - `pxelinux_launch(...)`: builds temporary TFTP tree, writes config filename variants, starts user-mode net boot.
  - Selection cases: default, MAC-based filename, UUID-based filename, IP-based filename prefix, boot menu path.
- **Dependencies**: local filesystem staging (`shutil`, `os`), `qemu_test` netdev capability checks, remote Debian/Fedora kernel assets.
- **Integration role**: Validates firmware filename resolution order and loadparm/network-boot interactions on s390x.
- **Risks**: Depends on deterministic boot messages and guest networking assumptions (e.g., expected IP-derived config name).
- **Study notes**: Useful for understanding how QEMU s390 boot ROM consumes PXELINUX naming conventions and fallback behavior.

---

### `sources/virtualization-containers/qemu/tests/functional/s390x/test_replay.py`
- **Purpose**: Validates record/replay boot determinism on `s390-ccw-virtio` with a known Fedora kernel.
- **Important symbols/config**:
  - Inherits `ReplayKernelBase`.
  - `test_s390_ccw_virtio()`: sets machine, kernel cmdline `console=sclp0`, invokes `run_rr(..., shift=9)`.
- **Dependencies**: replay framework (`replay_kernel.py`) and external Fedora kernel asset.
- **Integration role**: Ensures replay infrastructure remains functional for s390x kernel boot workloads.
- **Risks**: Replay timing/shift sensitivity; relies on stable console output and external asset host.
- **Study notes**: Minimal test body; most logic is in shared replay base class, so deeper analysis should include that module.

---

### `sources/virtualization-containers/qemu/tests/functional/s390x/test_reverse_debug.py`
- **Purpose**: Runs reverse-debugging smoke coverage for s390x architecture.
- **Important symbols/config**:
  - Inherits `ReverseDebugging`.
  - `reverse_debugging(gdb_arch='s390:64-bit', shift=6, big_endian=True, args=('-no-shutdown',))`.
- **Dependencies**: shared reverse-debugging harness and GDB architecture support.
- **Integration role**: Confirms reverse execution/debug plumbing works with s390x-specific arch/endian settings.
- **Risks**: Debugger/protocol timing fragility; hidden complexity in shared harness.
- **Study notes**: Key value is arch parameterization; examine base class for actual assertions and rr/gdb setup.

---

### `sources/virtualization-containers/qemu/tests/functional/s390x/test_topology.py`
- **Purpose**: Comprehensive validation of s390x CPU topology model, topology mutation APIs, polarization, entitlement, and dedicated CPU semantics.
- **Important symbols/config**:
  - Requires KVM (`require_accelerator("kvm")`) and `-cpu max,ctop=on`.
  - `check_topology(...)`: asserts `query-cpus-fast` props (`core/socket/book/drawer`, `entitlement`, `dedicated`).
  - Broad scenario set: implicit `-smp` mapping, `set-cpu-topology` moves, `-device max-s390x-cpu` placements, polarization changes via guest sysfs dispatching, entitlement/dedicated transitions, error-path tests for invalid moves/overloaded socket.
  - Event coupling: waits for `CPU_POLARIZATION_CHANGE`.
- **Dependencies**: KVM-capable host, Fedora 35 kernel/initrd assets, QMP commands/events, guest sysfs/proc access.
- **Integration role**: Primary behavioral contract test for s390 topology control-plane features across CLI, QMP, and guest-visible state.
- **Risks**: Not runnable under TCG; high sensitivity to kernel support and timing; heavy reliance on exact semantics of entitlement/polarization.
- **Study notes**: Strong source for expected API invariants and failure modes (`GenericError` checks) when evolving topology code.

---

### `sources/virtualization-containers/qemu/tests/functional/s390x/test_tuxrun.py`
- **Purpose**: Boots known-good s390 tuxboot artifacts in a tuxrun-like flow to provide baseline runtime confidence.
- **Important symbols/config**:
  - Inherits `TuxRunBaselineTest`.
  - Buildroot assets pinned by checksum (`bzImage`, `rootfs.ext4.zst`, dated `20241119` path).
  - `common_tuxrun(..., drive="virtio-blk-ccw", haltmsg="Requesting system halt")`.
  - `wait_for_shutdown=False`.
- **Dependencies**: shared tuxrun harness and external storage.tuxboot.com artifacts.
- **Integration role**: Serves as a practical boot sanity check aligned with external kernel test ecosystems (LKFT/tuxrun style).
- **Risks**: External artifact retention/availability; baseline may age vs newer kernel behavior.
- **Study notes**: Good lightweight signal test; deeper failures likely require inspecting `qemu_test.tuxruntest` orchestration and boot command-line defaults.

