# Research: sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_ast2600_buildroot_tpm.py

Source group: `group-036830-42de58e35c78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/functional/arm/meson.build`
- Purpose: Defines ARM functional test grouping and per-test timeout overrides for Meson-driven test selection.
- Important symbols/configuration: `test_arm_timeouts` (longer budgets for heavy OpenBMC/buildroot tests), `tests_arm_system_quick` (`migration`), `tests_arm_system_thorough` (broad board/SoC coverage), `tests_arm_linuxuser_thorough` (`bflt`).
- Dependencies: Consumed by QEMU Meson test harness; names must match Python test module registrations.
- Integration role: Central scheduling/control-plane file tying test names to CI lanes and timeout policy.
- Risks: Name drift between this list and actual test files silently drops coverage; stale timeout values can cause flaky failures or waste CI time.
- Study notes: Treat as authoritative manifest for ARM functional scope and runtime expectations.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_ast1030.py`
- Purpose: Boots AST1030 Zephyr firmware variants and validates shell/OTP wiring behavior.
- Important symbols/configuration: `AST1030Machine(AspeedTest)`, two assets (`v00.03.06` ELF and `v00.01.07` BIN), OTP blockdev mapping via `-blockdev ... -global aspeed-otp.drive=otp`.
- Dependencies: `AspeedTest` helpers (`archive_extract`, `generate_otpmem_image`), `exec_command_and_wait_for_pattern`.
- Integration role: Early-generation AST10x0 coverage including console command execution and OTP backend attachment.
- Risks: Heavy command sequence may be timing-sensitive; prompt text (`uart:~$`) must remain stable in upstream Zephyr images.
- Study notes: Good reference for validating multiple firmware formats (`.elf` vs `.bin`) and multi-stage command probes.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_ast1060.py`
- Purpose: Boots AST1060 Zephyr prototype image and checks OTP block device hookup.
- Important symbols/configuration: `ASSET_ASPEED_AST1060_PROT_3_05`, machine `ast1060-evb`, OTP drive wiring identical to AST1030 pattern.
- Dependencies: `AspeedTest`, `Asset`, command/pattern helper.
- Integration role: Adds AST1060 bring-up smoke + OTP backend plumbing validation.
- Risks: Single asset release dependency; minimal command probing may miss deeper regressions.
- Study notes: Mirrors AST1030 OTP test structure, useful for cross-SoC comparison.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_ast2500_buildroot.py`
- Purpose: Boots AST2500 buildroot flash image and validates I2C temp sensor emulation path.
- Important symbols/configuration: asset `buildroot-2025.11/flash.img`; injects `tmp105` on `aspeed.i2c.bus.3`; checks lm75 binding and QOM temperature update.
- Dependencies: `AspeedTest` buildroot boot/poweroff helpers; guest sysfs/I2C tooling.
- Integration role: Exercises AST2500 machine + kernel driver interaction + QOM-to-guest observability.
- Risks: Hardcoded hwmon index (`hwmon1`) can drift across kernel/image changes.
- Study notes: Strong example of end-to-end device-model verification from QEMU property to guest-visible value.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_ast2500_sdk.py`
- Purpose: Smoke boot AST2500 OpenBMC SDK image and verify login prompt.
- Important symbols/configuration: `ASSET_SDK_V1101_AST2500`; boot via `do_test_arm_aspeed_sdk_start(...image-bmc)`.
- Dependencies: `AspeedTest` SDK boot helper and scratch-path conventions.
- Integration role: Fast regression signal for AST2500 SDK image bootability.
- Risks: Only checks prompt; limited peripheral/feature validation.
- Study notes: Baseline minimal SDK boot test pattern.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_ast2500_sdk_515.py`
- Purpose: Same as previous, but kernel 5.15 SDK variant.
- Important symbols/configuration: `ASSET_SDK_V1101_AST2500_515`; expects `ast2500-default-515 login:`.
- Dependencies: Same Aspeed SDK helper stack.
- Integration role: Version-split coverage to catch kernel-line-specific regressions.
- Risks: Duplication with non-515 test may diverge over time if only one gets updates.
- Study notes: Demonstrates parallel image-track strategy in test matrix.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_ast2600_buildroot.py`
- Purpose: Boots AST2600 buildroot and validates I2C temp/RTC/eeprom behavior.
- Important symbols/configuration: devices `tmp105`, `ds1338`, `i2c-echo`; boot offset `0xf00`; runtime checks via `i2cset`, `hexdump`, `hwclock`.
- Dependencies: `AspeedTest` buildroot helpers, guest I2C/RTC tools.
- Integration role: Rich functional verification of AST2600 peripheral models in one scenario.
- Risks: Output-string and path fragility (`hwmon1`, hexdump format); some imports appear unused (`tempfile`, `subprocess`).
- Study notes: Good blueprint for multi-device guest-driven emulation testing.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_ast2600_buildroot_tpm.py`
- Purpose: Boots AST2600 buildroot with external `swtpm` and verifies TPM-over-I2C operation.
- Important symbols/configuration: `@skipIfMissingCommands('swtpm')`; launches `swtpm socket`; QEMU `-tpmdev emulator` + `tpm-tis-i2c`; checks PCR value.
- Dependencies: Host `swtpm`, temp directory in `/tmp` (AppArmor workaround), buildroot image with TPM tools.
- Integration role: Security/peripheral-path coverage beyond pure boot tests.
- Risks: Deterministic PCR expectation may vary with firmware/software stack changes; external process lifecycle can be flaky.
- Study notes: Includes explicit host security policy consideration in test design.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_ast2600_sdk.py`
- Purpose: Full AST2600 SDK boot/login plus I2C, RTC, PCIe NIC, and I3C validation.
- Important symbols/configuration: `require_netdev('user')`; adds `e1000e`, `mock-i3c-target`, temp/RTC devices; helper methods `do_ast2600_pcie_test` and `do_ast2600_i3c_test`.
- Dependencies: Aspeed SDK image, guest tools (`lspci`, `ip`, `i3ctransfer`, `hwclock`), QEMU device models.
- Integration role: High-value broad regression test for AST2600 feature surface.
- Risks: Hardcoded interface naming (`eth4`) and hwmon index (`hwmon19`) are brittle; requires stable guest userspace credentials.
- Study notes: Best in-group example of combined boot + subsystem verification.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_ast2600_sdk_515.py`
- Purpose: Smoke boot AST2600 SDK 5.15 image.
- Important symbols/configuration: `ASSET_SDK_V1101_AST2600_515`; expected login prompt includes `-515`.
- Dependencies: `AspeedTest` SDK start helper.
- Integration role: Kernel-track compatibility guard for AST2600.
- Risks: Narrow assertion scope (prompt only).
- Study notes: Minimal complementary coverage to richer non-515 test.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_ast2600_sdk_otp.py`
- Purpose: Verifies OTP persistence/access across U-Boot and Linux in AST2600 SDK boot flow.
- Important symbols/configuration: explicit U-Boot interaction (`Hit any key`, `otp pb strap`, `otp read strap`), blockdev OTP mapping, reboot loop checks.
- Dependencies: `AspeedTest`, console helpers (`wait_for_console_pattern`, command helpers), networked SDK boot args.
- Integration role: Cross-boot-stage OTP behavior validation, not just device attachment.
- Risks: Highly prompt-sensitive U-Boot scripting; imports include unused `exec_command`.
- Study notes: Distinctive for validating same state in bootloader and OS contexts.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_bletchley.py`
- Purpose: Boots Bletchley OpenBMC image on AST2600-based board profile.
- Important symbols/configuration: compressed MTD asset; `do_test_arm_aspeed_openbmc('bletchley-bmc', uboot='2019.04', cpu_id='0xf00', soc='AST2600 rev A3')`.
- Dependencies: `AspeedTest` OpenBMC boot helper; external image hosting.
- Integration role: Board-specific OpenBMC image compatibility test.
- Risks: Relies on externally hosted image and fixed U-Boot/SOC banner strings.
- Study notes: Template for simple board-specific OpenBMC smoke tests.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_catalina.py`
- Purpose: Boots Catalina OpenBMC image.
- Important symbols/configuration: asset pinned to specific Git commit path; same AST2600 banner expectations as bletchley.
- Dependencies: `AspeedTest` OpenBMC helper.
- Integration role: Adds another AST2600 platform image regression target.
- Risks: Commit-pinned raw URL can disappear if repo history/access changes.
- Study notes: Demonstrates tighter pinning strategy vs floating `master` URLs.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_gb200nvl_bmc.py`
- Purpose: Boots GB200 NVL OpenBMC image and validates expected hostname context.
- Important symbols/configuration: `image_hostname='gb200nvl-obmc'`; AST2600 banner expectations.
- Dependencies: `AspeedTest` OpenBMC helper and image decompression.
- Integration role: Newer board coverage in Aspeed OpenBMC matrix.
- Risks: Uses `refs/heads/master` raw path; image churn could outpace checksum updates.
- Study notes: Shows hostname override usage in common OpenBMC helper.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_palmetto.py`
- Purpose: Boots Palmetto OpenBMC image on AST2400 profile.
- Important symbols/configuration: `cpu_id='0x0'`, `soc='AST2400 rev A1'`, uncompressed `.mtd` asset.
- Dependencies: `AspeedTest` OpenBMC helper.
- Integration role: Legacy AST2400 coverage in Aspeed suite.
- Risks: Legacy image stack may be more fragile or less maintained.
- Study notes: Useful contrast with AST2500/2600 tests in same family.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_rainier.py`
- Purpose: Validates Rainier eMMC OpenBMC boot path and independent Debian kernel+DTB boot.
- Important symbols/configuration: two assets (qcow2 eMMC, Debian kernel .deb); checks SPL/U-Boot/Linux milestones and partition visibility.
- Dependencies: `AspeedTest`, archive extraction from Debian package, network requirement for eMMC flow.
- Integration role: Covers full platform boot chain and standalone kernel boot on `rainier-bmc`.
- Risks: Long sequence of exact console patterns is brittle; HTTP snapshot dependency for Debian package.
- Study notes: Strong dual-mode test (firmware image boot + direct kernel boot) for same board.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_romulus.py`
- Purpose: Boots Romulus OpenBMC image on AST2500 profile.
- Important symbols/configuration: `soc='AST2500 rev A1'`, `uboot='2019.04'`.
- Dependencies: `AspeedTest` OpenBMC helper.
- Integration role: Adds IBM/OpenBMC AST2500 platform regression target.
- Risks: Minimal assertions beyond helper’s boot checks.
- Study notes: Similar structure to Palmetto/Witherspoon; mainly board/image coverage expansion.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_aspeed_witherspoon.py`
- Purpose: Boots Witherspoon OpenBMC image on AST2500 with older U-Boot expectation.
- Important symbols/configuration: `uboot='2016.07'` differs from many other boards.
- Dependencies: `AspeedTest` helper and external image.
- Integration role: Captures compatibility with older bootloader stack.
- Risks: Older boot flow may be more timing-sensitive; `.ubi.mtd` format specifics hidden in helper.
- Study notes: Important for regression detection across heterogeneous bootloader versions.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_bflt.py`
- Purpose: Linux-user test for bFLT loader using STM32 rootfs busybox binary.
- Important symbols/configuration: `LoadBFLT(QemuUserTest)`, decorators `skipIfMissingCommands('cpio')` and `skipUntrustedTest`, asserts busybox banner and `uname` output.
- Dependencies: host `cpio`, `bz2`, trusted-network policy.
- Integration role: Only `tests_arm_linuxuser_thorough` entry, validating user-mode binary format support.
- Risks: External rootfs source age/availability; strict version-string assertions.
- Study notes: Distinct from system emulation tests; checks loader correctness in user emulation path.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_bpim2u.py`
- Purpose: Multi-scenario Banana Pi M2 Ultra testing (kernel boot, initrd, SD rootfs networking, OpenWrt image boot).
- Important symbols/configuration: shared Armbian kernel asset; `image_pow2ceil_expand`; `skipBigDataTest` for OpenWrt image; U-Boot interruption flow.
- Dependencies: `LinuxKernelTest`, network backend for DHCP/ping cases, guest tools (`ifconfig`, `udhcpc`, `ping`).
- Integration role: Broad board-level validation including storage and network device models.
- Risks: Large-image tests are resource/time heavy; manual file cleanup and many external URLs can increase flake rate.
- Study notes: Good model for layered test depth from smoke boot to functional networking.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_canona1100.py`
- Purpose: Boots Canon A1100 barebox firmware and confirms console init.
- Important symbols/configuration: `timeout = 90`; extracts BIOS from advent-calendar tarball; waits for `running /env/bin/init`.
- Dependencies: `QemuSystemTest`, firmware asset archive.
- Integration role: Non-Linux firmware boot sanity for `canon-a1100`.
- Risks: Single pattern assertion offers limited diagnostics on partial failures.
- Study notes: Minimal firmware-console availability check.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_collie.py`
- Purpose: Boots Collie kernel+initrd and waits for reboot-trigger signal.
- Important symbols/configuration: assets for `zImage` and `rootfs-sa110.cpio`; append `rdinit=/sbin/init console=ttySA1`.
- Dependencies: `LinuxKernelTest` launch helper.
- Integration role: Legacy ARM SA110 platform coverage.
- Risks: Depends on guest auto-reboot behavior; sparse runtime interaction.
- Study notes: Compact legacy-board smoke pattern.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_cubieboard.py`
- Purpose: Tests Cubieboard via initrd, SATA-rootfs, and OpenWrt SD workflows.
- Important symbols/configuration: reused Armbian kernel asset, optional big-data OpenWrt path, USB disabled via boot args, manual reboot checks.
- Dependencies: Linux test base, network for OpenWrt case, image expansion utility.
- Integration role: Validates multiple storage transports and boot styles for Allwinner A10.
- Risks: No cleanup in first two tests may leave temp artifacts; output/prompt matching can break with guest updates.
- Study notes: Useful comparison to BananaPi/OrangePi patterns with similar SoC family.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_emcraft_sf2.py`
- Purpose: Boots Emcraft SF2 with U-Boot payload and SPI flash image, then verifies networking in guest.
- Important symbols/configuration: clones SPI image to writable scratch, chmod 0600, truncates to 16 MiB, pings host gateway.
- Dependencies: `file_truncate` helper, network backend, external test binaries.
- Integration role: Exercises MTD-backed boot and NIC behavior on `emcraft-sf2`.
- Risks: Assumes fixed flash geometry and guest networking command behavior.
- Study notes: Demonstrates safe mutable-copy pattern for read-only fetched assets.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_integratorcp.py`
- Purpose: Boots Integrator/CP Linux; includes optional framebuffer Tux logo computer-vision validation.
- Important symbols/configuration: `skipUntrustedTest`; `skipIfMissingImports("numpy","cv2")`; HMP `screendump` + template matching threshold `0.92`.
- Dependencies: Python `numpy`/`cv2`, HMP screendump support, trusted-network assets.
- Integration role: Covers both serial-console and display pipeline behavior.
- Risks: CV matching sensitive to rendering differences; optional path can skip silently in minimal environments.
- Study notes: One of few tests validating graphical output, not just serial text.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_max78000fthr.py`
- Purpose: Functional validation of MAX78000 FTHR firmware interactions (cache, reset, TRNG, AES, UART flow).
- Important symbols/configuration: loads same binary as kernel and via loader device at `0x10000000`; command-driven assertions (`i`, `r`, `z`, `t`, `a`).
- Dependencies: `QemuSystemTest` interactive console helper.
- Integration role: MCU-style board behavioral test beyond Linux boot.
- Risks: Exact crypto output strings are strict and may fail with firmware changes.
- Study notes: Strong interactive protocol test for peripheral/firmware semantics.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_microbit.py`
- Purpose: Runs MicroPython on `microbit` machine and checks REPL plus reset behavior.
- Important symbols/configuration: loads `.hex` via `-device loader`; executes `import machine` and `mch.reset()`.
- Dependencies: `QemuSystemTest`, MicroPython asset.
- Integration role: Lightweight embedded firmware regression on microcontroller target.
- Risks: REPL prompt/text coupling; external hosted hex availability.
- Study notes: Clean example of scripted REPL interaction test.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_migration.py`
- Purpose: ARM migration transport smoke tests (TCP localhost, Unix socket, exec).
- Important symbols/configuration: inherits `MigrationTest`; machine fixed to `npcm750-evb`; three transport methods.
- Dependencies: migration framework in `migration.py`.
- Integration role: Only quick ARM system test in Meson list; high signal for migration feature regressions.
- Risks: Focuses on one machine type, so migration issues on other ARM boards may be missed.
- Study notes: Transport-matrix coverage with minimal per-test logic.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_orangepi.py`
- Purpose: Extensive Orange Pi PC coverage: direct kernel, initrd, SD rootfs, Armbian, and NetBSD via injected U-Boot.
- Important symbols/configuration: multiple large assets, `skipBigDataTest` on heavy cases, U-Boot env scripting, image expansion to fit filesystem.
- Dependencies: Linux test base, network backend, `shutil` for SPL injection, interactive console helpers.
- Integration role: One of the most comprehensive board tests in ARM suite (Linux distro diversity + bootloader path).
- Risks: Very heavy downloads and long boot paths; many exact string checks and manual staging steps increase flake surface.
- Study notes: Key file for studying advanced end-to-end boot orchestration in tests.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_quanta_gsj.py`
- Purpose: Tests Quanta GSJ boot from flash and separate initrd/kernel/dtb path.
- Important symbols/configuration: `skipSlowTest` on flash flow; U-Boot interruption plus kernel arg overrides to mask slow services/drivers.
- Dependencies: `LinuxKernelTest`, OpenBMC assets, interactive console helper.
- Integration role: NPCM730-based OpenBMC platform coverage with boot-time mitigation tuning.
- Risks: Class name `EmcraftSf2Machine` appears mismatched (likely copy/paste), which is confusing for maintenance; bootarg masks may hide real regressions.
- Study notes: Demonstrates pragmatic CI timeout control via bootarg service masking.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_raspi2.py`
- Purpose: Validates Raspberry Pi 2 kernel boot (UART path) and initrd boot with basic runtime checks.
- Important symbols/configuration: old `raspberrypi-kernel_1.20190215` asset; command line uses `dwc_otg.fiq_fsm_enable=0`; checks USB keyboard enumeration.
- Dependencies: Linux test framework, initrd asset, guest shell commands.
- Integration role: Broadly used ARM board baseline with serial+USB coverage.
- Risks: Very old kernel package source may become unavailable; fixed hardware IDs/messages can drift.
- Study notes: Includes both boot parameter verification and post-boot guest command validation.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_realview.py`
- Purpose: Boots OpenWrt initramfs on `realview-eb-mpcore`, validates shell/network readiness and ping.
- Important symbols/configuration: `require_netdev('user')`; loops until dmesg/ifconfig patterns observed before ping.
- Dependencies: Linux test base, network backend, guest busybox tooling.
- Integration role: SMP-capable RealView coverage with practical network bring-up checks.
- Risks: Poll loops depend on guest command output format; legacy OpenWrt image age.
- Study notes: Nice pattern for handling asynchronous interface readiness.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_replay.py`
- Purpose: Record/replay determinism tests across `virt`, `cubieboard`, and `vexpress-a9`.
- Important symbols/configuration: inherits `ReplayKernelBase`; uses `run_rr(..., shift=1)` with console success patterns; includes dtb/initrd args where needed.
- Dependencies: replay framework (`replay_kernel`), multiple kernel assets.
- Integration role: Validates `-icount`/replay correctness on heterogeneous ARM machines.
- Risks: Replay can be sensitive to timing/model changes; multiple external assets increase fragility.
- Study notes: Important non-functional reliability coverage (determinism).

### `sources/virtualization-containers/qemu/tests/functional/arm/test_smdkc210.py`
- Purpose: Boots Exynos4210 (`smdkc210`) with initrd and confirms successful boot.
- Important symbols/configuration: Debian 4.19 kernel+DTB extraction; verbose early console args; `-no-reboot`.
- Dependencies: Linux test base and legacy Debian snapshot package.
- Integration role: Exynos platform smoke coverage.
- Risks: Comment notes UART stuck for further user commands, so verification depth is limited.
- Study notes: Shows constrained validation when runtime interaction is unreliable.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_stellaris.py`
- Purpose: Serial-console behavioral tests for two Stellaris boards with different firmware payloads.
- Important symbols/configuration: `lm3s6965evb` advent binary checks lyric string; `lm3s811evb` interactive ASCII transform check (`789` -> `cdf`).
- Dependencies: `QemuSystemTest`, command/pattern helper.
- Integration role: MCU-oriented coverage for Stellaris machine models.
- Risks: Tight coupling to exact firmware output text.
- Study notes: Good example of protocol-style UART interaction validation.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_sx1.py`
- Purpose: Tests SX1 across initrd, SD-rootfs, and pflash-rootfs variants, expecting automatic successful reboot path.
- Important symbols/configuration: shared `CONSOLE_ARGS`; `kunit.enable=0`; `-snapshot` for mutable media tests; explicit `vm.wait(timeout=120)`.
- Dependencies: Linux test base and three board-specific artifacts.
- Integration role: Multi-boot-medium validation for a legacy mobile ARM target.
- Risks: Depends on userspace auto-reboot contract; storage device naming assumptions.
- Study notes: Clear tri-variant design for same kernel across different root devices.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_tuxrun.py`
- Purpose: Reproduces tuxrun baseline boot methodology for armv5/armv7/armv7be.
- Important symbols/configuration: inherits `TuxRunBaselineTest`; sets `machine/cpu/console`; invokes `common_tuxrun` with kernel/rootfs/(optional dtb) assets.
- Dependencies: `qemu_test.tuxruntest`, tuxboot storage assets.
- Integration role: Aligns QEMU testing with external LKFT/tuxrun ecosystem expectations.
- Risks: External storage endpoints and dated snapshots may expire; relies on helper internals for many assertions.
- Study notes: Strategic interoperability test rather than board-specific deep probe.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_vexpress.py`
- Purpose: Boots Advent Calendar vexpress-a9 kernel+dtb and checks known banner text.
- Important symbols/configuration: extracts `day16` archive; launches kernel with dtb from scratch path.
- Dependencies: Linux test framework, day16 asset.
- Integration role: Lightweight vexpress smoke in thorough system set.
- Risks: Single-string assertion and third-party tarball dependency.
- Study notes: Minimal counterpart to richer vexpress usage in replay tests.

### `sources/virtualization-containers/qemu/tests/functional/arm/test_virt.py`
- Purpose: Basic `virt` machine kernel boot and command-line echo verification.
- Important symbols/configuration: Fedora vmlinuz asset; command line `console=ttyAMA0`; checks `Kernel command line:` output.
- Dependencies: `LinuxKernelTest`.
- Integration role: Fast generic ARM virt baseline sanity.
- Risks: No post-boot functional checks, so regressions beyond early boot may slip.
- Study notes: Canonical minimal smoke test for ARM `virt`.

