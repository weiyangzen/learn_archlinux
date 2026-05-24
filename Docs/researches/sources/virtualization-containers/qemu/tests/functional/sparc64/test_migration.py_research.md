# Research: sources/virtualization-containers/qemu/tests/functional/sparc64/test_migration.py

Source group: `group-036853-3a4113a05654`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/sparc64/meson.build`
- **Purpose:** Registers Sparc64 functional test groups for Meson-driven test selection.
- **Important symbols/configuration:** `tests_sparc64_system_quick = ['migration']`; `tests_sparc64_system_thorough = ['sun4u', 'tuxrun']`.
- **Dependencies:** Meson test discovery conventions used by QEMU’s functional test infrastructure.
- **Integration role:** Controls which Sparc64 tests run in faster CI paths vs deeper/longer validation paths.
- **Risks:** Misclassification (quick vs thorough) can skew CI signal quality or runtime budget.
- **Study notes:** This file is the entry point for suite composition; map names here to `test_*.py` modules.

### `sources/virtualization-containers/qemu/tests/functional/sparc64/test_migration.py`
- **Purpose:** Validates Sparc64 live migration transport modes on `sun4u`.
- **Important symbols/configuration:** `Sparc64MigrationTest(MigrationTest)`; per-test setup `self.set_machine('sun4u')`; exercises `migration_with_tcp_localhost()`, `migration_with_unix()`, `migration_with_exec()`.
- **Dependencies:** Shared `MigrationTest` base (from `migration` module) provides migration workflows and test harness behavior.
- **Integration role:** Provides architecture-specific coverage of generic migration logic; included in the **quick** Sparc64 set.
- **Risks:** Coverage is machine-specific (`sun4u` only) and only for three transport paths; failures may come from shared base logic, not Sparc64-specific code.
- **Study notes:** Review `MigrationTest` to understand assertions, VM lifecycle, and transport-specific expectations.

### `sources/virtualization-containers/qemu/tests/functional/sparc64/test_sun4u.py`
- **Purpose:** Boots a known Linux kernel on Sparc64 `sun4u` and verifies console usability.
- **Important symbols/configuration:** `Sun4uMachine(QemuSystemTest)` with `timeout = 90`; `ASSET_IMAGE` tarball URL + SHA256; extracts `day23/vmlinux`; VM args `-kernel <file> -append printk.time=0`; success pattern: `'Starting logging: OK'`.
- **Dependencies:** `qemu_test` (`QemuSystemTest`, `Asset`, `wait_for_console_pattern`), remote asset hosting, archive extraction utility in base test class.
- **Integration role:** Baseline functional boot test for Sparc64 machine correctness; in **thorough** set.
- **Risks:** External artifact availability/integrity dependence; brittle console-string matching; kernel/userspace message changes can cause false negatives.
- **Study notes:** Track provenance/versioning of `day23` asset and verify why this exact console marker is treated as readiness.

### `sources/virtualization-containers/qemu/tests/functional/sparc64/test_tuxrun.py`
- **Purpose:** Reproduces Sparc64 boot flow aligned with tuxrun/tuxboot-style regression environments.
- **Important symbols/configuration:** `TuxRunSparc64Test(TuxRunBaselineTest)`; assets `vmlinux` and `rootfs.ext4.zst` (buildroot snapshot `20241119`) with SHA256; runtime settings: `set_machine('sun4u')`, `self.root='sda'`, `self.wait_for_shutdown=False`; `common_tuxrun(..., drive="driver=ide-hd,bus=ide.0,unit=0")`.
- **Dependencies:** `qemu_test.Asset`, `qemu_test.tuxruntest.TuxRunBaselineTest`, remote tuxboot storage, shared tuxrun orchestration in base class.
- **Integration role:** Validates Sparc64 boot compatibility against standardized external baseline images; in **thorough** set.
- **Risks:** High external dependency risk (network/storage snapshot churn); hardware config coupling (`ide-hd`, `sda`) may fail if machine defaults or device modeling change.
- **Study notes:** Inspect `common_tuxrun` to understand expected boot-complete criteria and how `wait_for_shutdown=False` affects pass/fail timing.

