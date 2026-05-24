# Research: sources/virtualization-containers/qemu/tests/functional/i386/test_migration.py

Source group: `group-036834-c4a74325c92b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/i386/meson.build`
- **Purpose**: Registers i386 functional test names into two execution tiers for QEMU’s Meson test orchestration.
- **Important symbols/config**
  - `tests_i386_system_quick = ['migration']`
  - `tests_i386_system_thorough = ['replay', 'tuxrun']`
- **Dependencies**: Meson build/test machinery expects matching Python test modules (e.g., `test_migration.py`, `test_replay.py`, `test_tuxrun.py`) discoverable by QEMU’s test harness.
- **Integration role**: Controls test selection granularity (fast CI vs deeper runs) for i386 system functional coverage.
- **Risks**
  - List drift: adding/removing test files without updating these arrays can silently reduce coverage.
  - Tier misclassification can affect CI duration and signal quality.
- **Study notes**: Compare with sibling arch `meson.build` files to understand QEMU’s cross-arch quick/thorough conventions.

---

### `sources/virtualization-containers/qemu/tests/functional/i386/test_migration.py`
- **Purpose**: i386-specific migration smoke tests reusing shared migration logic.
- **Important symbols/config**
  - `class I386MigrationTest(MigrationTest)`
  - Each test sets machine to `isapc` then runs one transport path:
    - `migration_with_tcp_localhost()`
    - `migration_with_unix()`
    - `migration_with_exec()`
  - Entry point: `MigrationTest.main()`
- **Dependencies**
  - External module `migration` providing `MigrationTest` base class and transport helpers.
  - QEMU machine type support for `isapc`.
- **Integration role**: Verifies migration backend compatibility for legacy i386 machine configuration, complementing generic migration test coverage with arch/machine binding.
- **Risks**
  - Assumes `isapc` remains supported and stable in test environments.
  - Transport helper behavior is opaque here; failures may originate in shared base logic, not this file.
- **Study notes**: Read the shared `migration` base to map setup/teardown, migration assertions, and feature gates.

---

### `sources/virtualization-containers/qemu/tests/functional/i386/test_replay.py`
- **Purpose**: Validates record/replay path by booting an i386 kernel and matching a known console pattern.
- **Important symbols/config**
  - `class I386Replay(ReplayKernelBase)`
  - `ASSET_KERNEL`: fixed URL + SHA256 pin.
  - `test_pc()`:
    - machine: `pc`
    - cmdline: `KERNEL_COMMON_COMMAND_LINE + 'console=ttyS0'`
    - expected console substring: `'VFS: Cannot open root device'`
    - invocation: `run_rr(..., shift=5)`
  - Entry point: `ReplayKernelBase.main()`
- **Dependencies**
  - `qemu_test.Asset` for artifact fetch/verification.
  - `replay_kernel.ReplayKernelBase` for replay workflow.
  - Remote asset host `storage.tuxboot.com`.
- **Integration role**: Provides deterministic replay functional check for i386 with serial console assertion rather than full userspace boot.
- **Risks**
  - External asset availability/network instability.
  - Pattern-based assertion may break with kernel log wording changes.
  - `shift=5` tuning is implicit; brittle if replay timing semantics evolve.
- **Study notes**: Inspect `ReplayKernelBase.run_rr` to understand `shift` meaning and failure diagnostics.

---

### `sources/virtualization-containers/qemu/tests/functional/i386/test_tuxrun.py`
- **Purpose**: Boots known-good i386 tuxboot/buildroot artifacts in a tuxrun-like flow to validate end-to-end baseline execution.
- **Important symbols/config**
  - `class TuxRunI386Test(TuxRunBaselineTest)`
  - Pinned assets:
    - `ASSET_I386_KERNEL` (bzImage URL + SHA256)
    - `ASSET_I386_ROOTFS` (rootfs.ext4.zst URL + SHA256)
  - `test_i386()` config:
    - machine: `q35`
    - CPU: `"coreduo"`
    - `wait_for_shutdown = False`
    - `common_tuxrun(..., drive="virtio-blk-pci")`
  - Entry point: `TuxRunBaselineTest.main()`
- **Dependencies**
  - `qemu_test.Asset`
  - `qemu_test.tuxruntest.TuxRunBaselineTest`
  - External tuxboot storage for kernel/rootfs artifacts.
- **Integration role**: Acts as architecture-specific tuxrun baseline regression guard, including machine/CPU/device choices relevant to i386 virtual hardware.
- **Risks**
  - Reliance on remote artifact hosting and fixed dated buildroot images.
  - Hardware profile (`q35` + `coreduo` + `virtio-blk-pci`) may not represent broader i386 matrix.
  - `wait_for_shutdown=False` can hide shutdown-path regressions by design.
- **Study notes**: Review `common_tuxrun` defaults (networking, login checks, timeout behavior) to understand what “pass” guarantees here.

