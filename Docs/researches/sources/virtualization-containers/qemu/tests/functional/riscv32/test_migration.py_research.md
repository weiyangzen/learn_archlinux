# Research: sources/virtualization-containers/qemu/tests/functional/riscv32/test_migration.py

Source group: `group-036846-cceddd5b1486`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/functional/riscv32/meson.build`

**Purpose**
- Declares the RISC-V 32-bit functional test inventory and test tiers for QEMU’s Meson test harness.

**Important symbols/configuration**
- `tests_riscv32_system_quick = ['migration', 'opensbi']`
- `tests_riscv32_system_thorough = ['tuxrun']`
- Encodes test classification: quick CI-like checks vs heavier/full-path boot validation.

**Dependencies**
- Meson test collection conventions used by QEMU functional test infrastructure.
- Corresponding Python test modules: `test_migration.py`, `test_opensbi.py`, `test_tuxrun.py`.

**Integration role**
- Routing layer between test implementations and runner selection logic (e.g., quick vs thorough suite execution).

**Risks**
- Tier misclassification can affect CI signal quality (slow quick jobs, or insufficient coverage in quick path).
- Naming drift between Meson entries and Python test file/module naming can silently drop tests.

**Study notes**
- This file is the authoritative per-arch test manifest; compare with other arch `meson.build` files to understand suite policy consistency.

---

## `sources/virtualization-containers/qemu/tests/functional/riscv32/test_migration.py`

**Purpose**
- Runs migration functional checks for RISC-V 32-bit targets by specializing a generic migration test base.

**Important symbols/configuration**
- `class Rv32MigrationTest(MigrationTest)`
- Test methods:
  - `test_migration_with_tcp_localhost()` → machine `spike`
  - `test_migration_with_unix()` → machine `virt`
  - `test_migration_with_exec()` → machine `spike`
- Uses `self.set_machine(...)` to pin machine model per scenario.

**Dependencies**
- `from migration import MigrationTest` (shared migration test framework).
- Base class methods: `migration_with_tcp_localhost`, `migration_with_unix`, `migration_with_exec`.

**Integration role**
- Arch-specific adapter that reuses generic migration logic while validating machine-model compatibility on riscv32.

**Risks**
- Machine-specific behavior differences (`spike` vs `virt`) may cause scenario-specific instability.
- If base migration API changes, this thin wrapper can break without local changes.

**Study notes**
- Good example of QEMU test style: minimal arch glue atop reusable framework.
- Review base `MigrationTest` to understand transport setup, VM lifecycle, and assertions.

---

## `sources/virtualization-containers/qemu/tests/functional/riscv32/test_opensbi.py`

**Purpose**
- Reuses the riscv64 OpenSBI functional test entrypoint for riscv32 without duplicating logic.

**Important symbols/configuration**
- `from riscv64.test_opensbi import RiscvOpenSBI`
- `if __name__ == '__main__': RiscvOpenSBI.main()`

**Dependencies**
- Direct dependency on `riscv64.test_opensbi` implementation and its assumptions.

**Integration role**
- Cross-arch aliasing bridge: includes OpenSBI validation in riscv32 suite via shared test class.

**Risks**
- Hidden architecture assumptions in the riscv64 test may not always hold for riscv32.
- Tight coupling to another arch directory can create fragile import/path expectations.

**Study notes**
- This pattern signals intentional deduplication; verify whether runtime machine/firmware params are truly arch-neutral in the reused class.

---

## `sources/virtualization-containers/qemu/tests/functional/riscv32/test_tuxrun.py`

**Purpose**
- Boots known-good tuxboot/tuxrun-style riscv32 kernel+rootfs images to validate end-to-end guest boot on `virt`.

**Important symbols/configuration**
- `class TuxRunRiscV32Test(TuxRunBaselineTest)`
- Assets (URL + SHA256):
  - `ASSET_RISCV32_KERNEL` (`.../20241119/riscv32/Image`)
  - `ASSET_RISCV32_ROOTFS` (`.../20241119/riscv32/rootfs.ext4.zst`)
- Tests:
  - `test_riscv32`: machine `virt`
  - `test_riscv32_maxcpu`: machine `virt`, `self.cpu='max'`
- Shared execution path: `self.common_tuxrun(...)`.

**Dependencies**
- `qemu_test.Asset` for managed remote artifacts + integrity checks.
- `qemu_test.tuxruntest.TuxRunBaselineTest` for common tuxrun boot workflow.
- External storage endpoint `storage.tuxboot.com`.

**Integration role**
- Thorough-tier functional coverage for realistic boot path, filesystem handling, and CPU-model variance (`default` vs `max`).

**Risks**
- Network/external artifact availability can impact reliability.
- Asset version pin (`20241119`) can age; stale images may mask/newly introduce compatibility issues.
- `cpu='max'` path may expose target-dependent feature mismatches.

**Study notes**
- Strong signal test for regressions beyond unit behavior; useful for tracking guest boot interoperability.
- Asset hash pinning improves reproducibility and tamper detection.

