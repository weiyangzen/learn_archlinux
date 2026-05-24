# Research: sources/virtualization-containers/qemu/tests/functional/m68k/test_mcf5208evb.py

Source group: `group-036836-192589f31153`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/qemu/tests/functional/m68k/meson.build](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/m68k/meson.build)
- **Purpose:** Declares m68k functional test groups for build/test orchestration.
- **Important symbols/configuration:** `tests_m68k_system_quick = ['vmstate']`; `tests_m68k_system_thorough = ['mcf5208evb', 'nextcube', 'replay', 'q800', 'tuxrun']`.
- **Dependencies:** Meson test-list consumption logic elsewhere in QEMU build/test infrastructure.
- **Integration role:** Controls which m68k tests run in “quick” vs “thorough” lanes; names map to test modules by convention.
- **Risks:** Group membership drift (new test files not listed); quick/thorough classification can affect CI runtime and coverage.
- **Study notes:** Use this as the entry point to understand m68k test surface and CI cost partitioning.

### [sources/virtualization-containers/qemu/tests/functional/m68k/test_mcf5208evb.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/m68k/test_mcf5208evb.py)
- **Purpose:** Boots `mcf5208evb` with a known ELF payload and verifies console output.
- **Important symbols/configuration:** `Mcf5208EvbTest(LinuxKernelTest)`; `ASSET_DAY07` URL+SHA256; `test_m68k_mcf5208evb()` sets machine, extracts archive, passes `-kernel day07/sanity-clause.elf`, waits for `QEMU advent calendar`.
- **Dependencies:** `qemu_test.LinuxKernelTest`, `qemu_test.Asset`, remote tarball availability, QEMU machine support.
- **Integration role:** Basic functional smoke for ColdFire board boot path and serial-console behavior.
- **Risks:** External asset availability; brittle string match if payload output changes.
- **Study notes:** Good minimal example of `LinuxKernelTest` flow: `set_machine` → extract asset → configure VM → launch → console assertion.

### [sources/virtualization-containers/qemu/tests/functional/m68k/test_nextcube.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/m68k/test_nextcube.py)
- **Purpose:** Validates NeXTcube boot ROM display path via framebuffer dump, dimensions, and OCR text checks.
- **Important symbols/configuration:** `NextCubeMachine(QemuSystemTest)` with `timeout = 15`; `ASSET_ROM`; `check_bootrom_framebuffer()` uses `-bios`, polls HMP `info registers` for FPU-state markers, runs `screendump`.
- **Dependencies:** `QemuSystemTest`, HMP commands (`info registers`, `screendump`), optional `PIL`, optional `tesseract`, `qemu_test.tesseract.tesseract_ocr`.
- **Integration role:** Exercises non-serial boot verification (graphics + OCR), complementing console-based tests.
- **Risks:** Poll loop is content-fragile (hardcoded FPU register strings); OCR can be environment-sensitive; skips if dependencies missing reduce effective coverage.
- **Study notes:** Useful reference for screenshot-based validation and conditional test skipping (`skipIfMissingImports`, `skipIfMissingCommands`).

### [sources/virtualization-containers/qemu/tests/functional/m68k/test_q800.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/m68k/test_q800.py)
- **Purpose:** Boots Debian m68k kernel on `q800` and checks expected early-boot console milestones.
- **Important symbols/configuration:** `Q800MachineTest(LinuxKernelTest)`; `ASSET_KERNEL` (`.udeb` URL+SHA256); kernel member `boot/vmlinux-5.3.0-1-m68k`; cmdline `KERNEL_COMMON_COMMAND_LINE + 'console=ttyS0 vga=off'`; `-audio none`.
- **Dependencies:** `LinuxKernelTest`, archive extraction of Debian package, q800 machine support.
- **Integration role:** Confirms kernel load/boot and serial path for q800; uses “root mount failure” as deterministic endpoint.
- **Risks:** External snapshot dependency; assertion strings tied to kernel log wording.
- **Study notes:** Shows pattern where a controlled failure (`No filesystem could mount root`) is the success criterion.

### [sources/virtualization-containers/qemu/tests/functional/m68k/test_replay.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/m68k/test_replay.py)
- **Purpose:** Record/replay coverage for m68k boot scenarios (`q800` and `mcf5208evb`).
- **Important symbols/configuration:** `M68kReplay(ReplayKernelBase)`; `ASSET_Q800`, `ASSET_MCF5208`; `run_rr(kernel_path, kernel_command_line, console_pattern, args=...)`.
- **Dependencies:** `replay_kernel.ReplayKernelBase`, `qemu_test.Asset`, deterministic replay support in test harness/QEMU.
- **Integration role:** Validates replay subsystem stability on m68k workloads, not just one-shot boot correctness.
- **Risks:** Replay tests can be timing-sensitive; same external-asset/network dependency profile as functional tests.
- **Study notes:** Compare with non-replay counterparts to isolate replay-specific behavior vs baseline boot behavior.

### [sources/virtualization-containers/qemu/tests/functional/m68k/test_tuxrun.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/m68k/test_tuxrun.py)
- **Purpose:** Runs m68k boot using tuxrun-style known-good kernel/rootfs artifacts.
- **Important symbols/configuration:** `TuxRunM68KTest(TuxRunBaselineTest)`; dated assets (`20241119`) with SHA256; machine `virt`; `cpu="m68040"`; `drive="virtio-blk-device"`; `common_tuxrun(...)`.
- **Dependencies:** `qemu_test.tuxruntest.TuxRunBaselineTest`, remote tuxboot storage artifacts, virt machine and virtio-blk support.
- **Integration role:** Aligns QEMU functional coverage with ecosystem regression workflows (LKFT/tuxrun-style boot recipe).
- **Risks:** External artifact hosting dependency; baseline may age relative to current kernels/userspace.
- **Study notes:** Good anchor for cross-project reproducibility because parameters mirror tuxrun conventions rather than ad-hoc local setup.

