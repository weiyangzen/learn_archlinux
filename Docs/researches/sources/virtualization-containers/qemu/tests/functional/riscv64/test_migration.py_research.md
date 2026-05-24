# Research: sources/virtualization-containers/qemu/tests/functional/riscv64/test_migration.py

Source group: `group-036847-ca3f57a077f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/riscv64/meson.build`
- **Purpose**: Declares the RISC-V functional test inventory and per-test timeout overrides for QEMU’s Meson test harness.
- **Important symbols/config**:
  - `test_riscv64_timeouts`: custom 120s timeouts for `boston` and `tuxrun`.
  - `tests_riscv64_system_quick`: `migration`, `opensbi` (fast smoke coverage).
  - `tests_riscv64_system_thorough`: `boston`, `sifive_u`, `tuxrun` (heavier boot/integration coverage).
- **Dependencies**: Consumed by Meson/QEMU test infrastructure; names must match Python test module naming conventions expected by the harness.
- **Integration role**: Controls which tests run in quick vs thorough pipelines and prevents false timeout failures for slower boot/image tests.
- **Risks**: Stale timeout values can cause flaky CI; missing/mismatched test names silently reduce coverage.
- **Study notes**: Use this file first to understand intended cadence (smoke vs deep) before reading individual tests.

---

### `sources/virtualization-containers/qemu/tests/functional/riscv64/test_boston.py`
- **Purpose**: Validates Linux boot behavior on `boston-aia` with `mips-p8700`, including SMP bounds and a negative invalid-SMP case.
- **Important symbols/config**:
  - `RiscvBostonTest(QemuSystemTest)`.
  - Assets: `ASSET_FW_PAYLOAD`, `ASSET_ROOTFS` (URL + hash pinned).
  - `_boot_linux_test(smp_count)` shared boot path.
  - Positive cases: `smp=2`, `smp=64`; negative case: `smp=65` expects immediate failure.
  - Console checkpoints: `OpenSBI`, Linux version/model, `e1000e`, init process line.
- **Dependencies**: `qemu_test` framework (`QemuSystemTest`, `Asset`, `wait_for_console_pattern`) and Python `subprocess.run` for explicit failure-path assertion.
- **Integration role**: Board-specific coverage in thorough suite; checks boot path and configuration validation (SMP cap enforcement).
- **Risks**:
  - External artifacts from GitHub may become unavailable.
  - String-matching on stderr (`Invalid SMP CPUs 65`) is brittle to wording changes.
  - File header/path says `riscv64`, but docstring/hardware identifiers are MIPS-flavored; this cross-arch naming can confuse maintenance.
- **Study notes**: Compare with board machine definitions for CPU-limit source of truth; track whether negative-case return code is stable across QEMU versions.

---

### `sources/virtualization-containers/qemu/tests/functional/riscv64/test_migration.py`
- **Purpose**: Exercises live migration transport modes for RISC-V machines.
- **Important symbols/config**:
  - `Rv64MigrationTest(MigrationTest)`.
  - Methods map machine/transport:
    - `virt` + TCP localhost,
    - `spike` + Unix socket,
    - `virt` + exec transport.
- **Dependencies**: Shared `migration.MigrationTest` base provides migration helpers and assertions.
- **Integration role**: Quick-suite regression guard for migration plumbing on RISC-V targets.
- **Risks**:
  - Heavy reliance on base-class behavior means regressions may be opaque from this file alone.
  - Transport-specific environmental constraints (socket/process behavior) can introduce host-dependent flakiness.
- **Study notes**: Read `tests/functional/migration.py` next to understand exact success criteria and synchronization strategy.

---

### `sources/virtualization-containers/qemu/tests/functional/riscv64/test_opensbi.py`
- **Purpose**: Minimal boot smoke test ensuring OpenSBI banner/progress appears across key RISC-V machine types.
- **Important symbols/config**:
  - `RiscvOpenSBI(QemuSystemTest)`, `timeout = 5`.
  - Shared `boot_opensbi()` waits for `Platform Name` and `Boot HART MEDELEG`.
  - Coverage: `spike`, `sifive_u`, `virt`.
- **Dependencies**: `qemu_test` console-wait helpers; default firmware/OpenSBI availability in target machine setup.
- **Integration role**: Fast early-failure detector in quick suite for machine bring-up/firmware regressions.
- **Risks**:
  - Very short timeout (`5`) can be sensitive on slow CI hosts.
  - Pattern checks are narrow and may miss deeper functional breakage beyond early firmware logs.
- **Study notes**: Treat as smoke gate, not full boot validation; pair with Linux boot tests for end-to-end confidence.

---

### `sources/virtualization-containers/qemu/tests/functional/riscv64/test_sifive_u.py`
- **Purpose**: Boots Linux on `sifive_u` and validates MMC/SPI rootfs behavior in both success and failure modes.
- **Important symbols/config**:
  - `SifiveU(LinuxKernelTest)`.
  - Assets: kernel image + gzipped rootfs, both hash-pinned.
  - `do_test_riscv64_sifive_u_mmc_spi(connect_card)` toggles SD drive attachment.
  - Kernel cmdline uses `earlycon=sbi console=ttySIF0 root=/dev/mmcblk0`; panic/noreboot flags differ by case.
  - Expected patterns:
    - with card: `Boot successful.`
    - without card: root device open failure message.
- **Dependencies**: `LinuxKernelTest` utilities (`uncompress`, console wait), `os.remove` cleanup, external tuxboot/GitHub artifact hosting.
- **Integration role**: Thorough-suite storage-path validation for sifive_u board, including negative boot-path correctness.
- **Risks**:
  - Mutating `kernel_command_line` after initial `-append` add means added flags may not actually reach QEMU (possible logic bug/ineffective tuning).
  - Manual `os.remove` can leak temp files if test aborts before cleanup.
  - Exact kernel error string matching can drift with kernel versions.
- **Study notes**: Verify argument assembly order in `LinuxKernelTest` patterns; consider `try/finally` for cleanup hardening.

---

### `sources/virtualization-containers/qemu/tests/functional/riscv64/test_tuxrun.py`
- **Purpose**: Reproduces tuxrun-style baseline boot tests for RISC-V 64-bit and RV32-on-virt scenarios using known-good images.
- **Important symbols/config**:
  - `TuxRunRiscV64Test(TuxRunBaselineTest)`.
  - Four assets: riscv64/riscv32 kernels and rootfs images, hash-pinned.
  - Test variants:
    - default riscv64,
    - riscv64 with `self.cpu='max'`,
    - rv32 mode with `self.cpu='rv32'`.
  - Uses `common_tuxrun(...)` shared workflow.
- **Dependencies**: `qemu_test.tuxruntest.TuxRunBaselineTest` orchestration and external `storage.tuxboot.com` artifact availability.
- **Integration role**: Thorough-suite real-world baseline compatibility check aligned with LKFT/tuxrun workflows.
- **Risks**:
  - Network-hosted artifacts and compression formats (`.zst`) are external failure points.
  - Mutable instance attribute `self.cpu` can create inter-test coupling if base class does not reset state per test instance.
- **Study notes**: Inspect `TuxRunBaselineTest` for state-reset guarantees and expected boot-complete markers to assess flake sources.

