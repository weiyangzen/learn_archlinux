# Research: sources/virtualization-containers/qemu/tests/functional/ppc/test_virtex_ml507.py

Source group: `group-036843-9a32760b1efe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/qemu/tests/functional/ppc/meson.build](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/meson.build)
- Purpose: Declares PPC functional test grouping and per-test timeout overrides for QEMU’s Meson-driven test selection.
- Important symbols/configuration: `test_ppc_timeouts = {'40p': 240}` extends runtime budget for slow `40p`; `tests_ppc_system_quick` contains `migration`, `74xx`; `tests_ppc_system_thorough` lists broader machine coverage.
- Dependencies: Consumed by higher-level QEMU Meson test harness logic.
- Integration role: Controls CI/runtime profile split (fast smoke vs full coverage).
- Risks/study notes: Misclassification (quick vs thorough) can hide regressions or slow CI; timeout tuning is critical for flaky emulated firmware/boot paths.

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_40p.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_40p.py)
- Purpose: Functional coverage for IBM PReP/40p boot paths across firmware and guest OS images.
- Important symbols/configuration: `IbmPrep40pMachine(QemuSystemTest)`, `timeout=60`; assets for IBM firmware, NetBSD 4 floppy, NetBSD 7.1.2 ISO, Linux sandalfoot image; `@skipUntrustedTest()` on proprietary firmware test.
- Dependencies: `qemu_test` helpers (`wait_for_console_pattern`, `exec_command_and_wait_for_pattern`), remote asset fetch, TCG accelerator.
- Integration role: Validates OpenBIOS behavior, fw_cfg memory reporting (`-m 192`), legacy firmware compatibility, and bootability of multiple PPC OS payloads.
- Risks/study notes: External URLs and old archives can rot; console-pattern assertions are brittle to banner changes; untrusted/proprietary firmware path may be skipped in stricter environments.

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_74xx.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_74xx.py)
- Purpose: Smoke tests for multiple 74xx/G4 CPU models on PPC.
- Important symbols/configuration: `Ppc74xxCpu(QemuSystemTest)`, `timeout=5`; repeated per-CPU tests (`7400`…`7457a`) on `g3beige`; expects OpenBIOS plus CPU type string.
- Dependencies: `qemu_test`, TCG, OpenBIOS console output.
- Integration role: Fast compatibility check that CPU model selection maps to expected firmware-visible CPU family strings.
- Risks/study notes: Very short timeout plus string matching can cause transient failures; assertions depend on exact OpenBIOS wording (e.g., `MPC86xx` for `7448`).

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_amiga.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_amiga.py)
- Purpose: Verifies AmigaOne board boot firmware path.
- Important symbols/configuration: `AmigaOneMachine(QemuSystemTest)`; downloads ZIP updater image, extracts final 512 KiB via `tail -c 524288` as `u-boot-amigaone.bin`; checks `FLASH:` on console.
- Dependencies: `subprocess`, `qemu_test` archive utilities, external Hyperion download, TCG.
- Integration role: Tests board-specific BIOS extraction/use workflow rather than generic kernel boot.
- Risks/study notes: Relies on host `tail` utility and exact archive layout (`floppy_edition/updater.image`); upstream download access/auth changes can break fetch.

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_bamboo.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_bamboo.py)
- Purpose: Boots Linux on `bamboo` and validates basic userspace + networking.
- Important symbols/configuration: `BambooMachine`, `timeout=90`; kernel/initrd assets; `-nic user,model=virtio-net-pci,restrict=on`; login, `ping 10.0.2.2`, then `halt`.
- Dependencies: `qemu_test` command helpers, user-mode networking availability, TCG, GitHub-hosted boot artifacts.
- Integration role: End-to-end board sanity check including guest network functionality.
- Risks/study notes: Network timing and packet-loss assertions can be flaky; remote artifact pinning via hash helps integrity but not availability.

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_mac.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_mac.py)
- Purpose: Boots known PPC ELF payload on `g3beige` and `mac99`.
- Important symbols/configuration: `MacTest(LinuxKernelTest)`; shared `do_day15_test()` using `day15.tar.xz`; forces `require_accelerator("tcg")`; adds `-M graphics=off`; waits for `QEMU advent calendar`.
- Dependencies: `LinuxKernelTest` framework, external qac asset archive.
- Integration role: Common regression coverage for two classic mac-style PPC machine types with unified payload.
- Risks/study notes: Explicitly avoids non-TCG due to unreliable KVM mode detection; test value is primarily boot/message presence, not deep runtime behavior.

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_migration.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_migration.py)
- Purpose: Exercises VM migration transports for PPC.
- Important symbols/configuration: `PpcMigrationTest(MigrationTest)`; machine fixed to `sam460ex`; runs `migration_with_tcp_localhost`, `_with_unix`, `_with_exec`.
- Dependencies: Shared `migration` test module infrastructure.
- Integration role: PPC-specific binding of generic migration framework to ensure transport paths work on this target machine.
- Risks/study notes: Coverage depth depends on base `MigrationTest`; failures may be infra/transport-level rather than PPC CPU-specific.

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_mpc8544ds.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_mpc8544ds.py)
- Purpose: Boots `mpc8544ds` kernel artifact and checks console for expected banner.
- Important symbols/configuration: `Mpc8544dsMachine`, `timeout=90`, `panic_message`; extracts `creek/creek.bin` from `day04.tar.xz`; waits for success banner with panic guard pattern.
- Dependencies: `qemu_test` asset/archive helpers, TCG, qac archive hosting.
- Integration role: Board-specific boot regression from prebuilt artifact.
- Risks/study notes: Minimal behavioral assertions (banner-only); panic guard helps fast fail but may miss subtler malfunctions after banner.

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_ppe42.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_ppe42.py)
- Purpose: Functional instruction test harness for IBM PPE42 via loaded test image.
- Important symbols/configuration: `Ppe42Machine`, `timeout=90`, `poll_period=1.0`; completion criterion is HMP `info registers` containing `NIP fff80200`; loads image with `-device loader`; `-action panic=pause`.
- Dependencies: `asyncio`, `qemu_test`, HMP command/event APIs, GitHub-hosted binary.
- Integration role: More logic-heavy pass/fail detection than banner tests; monitors STOP events for early failure and polls register state.
- Risks/study notes: Completion encoded as a magic PC value is fragile to test-image/linker changes; exception handling logs useful diagnostics but still hard-fails on monitor API issues.

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_replay.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_replay.py)
- Purpose: Record/replay validation for PPC kernel boot workloads.
- Important symbols/configuration: `PpcReplay(ReplayKernelBase)`; day15 asset; `run_rr(..., 'QEMU advent calendar', args=('-M','graphics=off'))`; tested on `g3beige` and `mac99`.
- Dependencies: `ReplayKernelBase` replay framework, TCG, external archive.
- Integration role: Ensures deterministic replay path remains functional for representative PPC machines.
- Risks/study notes: Determinism-sensitive; environmental drift can produce replay mismatches not directly tied to machine emulation bugs.

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_sam460ex.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_sam460ex.py)
- Purpose: Boots Buildroot Linux on `sam460ex` and validates console/network lifecycle through shutdown.
- Important symbols/configuration: `Sam460exTest(LinuxKernelTest)`; kernel asset from qemu-ppc-boot; `-device virtio-net-pci,netdev=net0` + `-netdev user,id=net0`; checks boot milestones, DHCP lease, login, `poweroff`.
- Dependencies: `LinuxKernelTest`, `exec_command_and_wait_for_pattern`, user netdev support, external kernel artifact.
- Integration role: End-to-end functional path for a key PPC board, including guest init and network.
- Risks/study notes: Assertion sequence is stricter than smoke tests and may fail on benign log timing/text changes; no explicit timeout override here, relies base behavior.

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_tuxrun.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_tuxrun.py)
- Purpose: Reproduces tuxrun-style PPC32 baseline boot using known-good artifacts.
- Important symbols/configuration: `TuxRunPPC32Test(TuxRunBaselineTest)`; kernel/rootfs assets dated `20241119`; machine `ppce500`, `cpu='e500mc'`, `wait_for_shutdown=False`, `drive="virtio-blk-pci"`.
- Dependencies: `qemu_test.tuxruntest` baseline machinery, tuxboot storage assets.
- Integration role: Aligns QEMU testing with external LKFT/tuxrun workflows for regression comparability.
- Risks/study notes: `wait_for_shutdown=False` reduces end-of-run guarantees; external storage endpoints are a supply/availability dependency despite hash checks.

## [sources/virtualization-containers/qemu/tests/functional/ppc/test_virtex_ml507.py](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/functional/ppc/test_virtex_ml507.py)
- Purpose: Boots virtex-ml507 Linux payload with DTB and validates console banner.
- Important symbols/configuration: `VirtexMl507Machine`, `timeout=90`, `panic_message`; extracts `day08.tar.xz`; runs with `-kernel hippo/hippo.linux`, `-dtb hippo/virtex440-ml507.dtb`, `-m 512`.
- Dependencies: `qemu_test` archive helpers, TCG, qac archive hosting.
- Integration role: Board-specific boot regression including explicit DTB path wiring.
- Risks/study notes: Hardcoded extracted paths assume archive structure stability; banner-based pass criteria gives shallow functional depth.

