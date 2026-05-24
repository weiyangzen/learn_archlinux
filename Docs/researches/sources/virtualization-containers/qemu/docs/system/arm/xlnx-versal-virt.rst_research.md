# Research: sources/virtualization-containers/qemu/docs/system/arm/xlnx-versal-virt.rst

Source group: `group-036177-387d88cbefbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/docs/system/arm/aspeed.rst`
- **Purpose:** Master board guide for Aspeed BMC-focused machines across AST2400/2500/2600/2700 and AST10x0 families, with boot workflows.
- **Important symbols/configuration:** Machine names (`ast2500-evb`, `rainier-bmc`, `ast2700fc`, `ast1030-evb`), machine options (`execute-in-place`, `fmc-model`, `spi-model`, `boot-emmc`, `bmc-console`), OTP backend via `-global aspeed-otp.drive=otp`.
- **Dependencies:** OpenBMC/Aspeed release images, flash/MTD backends, SD/eMMC images, optional vbootrom (`ast27x0_bootrom.bin`), and multi-loader usage for AST2700 boot chains.
- **Integration role:** Canonical operational doc tying board models to practical QEMU CLI invocation and storage topology decisions (kernel/DTB vs flash vs eMMC vs loader chain).
- **Risks/gaps:** Large unsupported device surface (eSPI, mailbox, MCTP, PCIe, display, etc.); AST2600 eMMC backend limitations via `-drive`; AST2700 flow depends on specific boot image layout; docs note feature state “as of QEMU-10.0”.
- **Study notes:** Prioritize mapping each machine to SoC generation and default boot medium; validate whether firmware expects XIP-like flash behavior; track AST2700 `-bios` default lookup behavior.

## `sources/virtualization-containers/qemu/docs/system/arm/b-l475e-iot01a.rst`
- **Purpose:** Board-specific page for STM32L475-based IoT node emulation.
- **Important symbols/configuration:** Machine `b-l475e-iot01a`; optional 8x8 LED display (DM163); boot via `-kernel firmware.bin`.
- **Dependencies:** STM32 board framework docs and STM32L4x5 SoC implementation.
- **Integration role:** Complements generic STM32 docs with this board’s implemented/missing peripheral set.
- **Risks/gaps:** ADC/SPI/TIMER listed missing here despite broader STM32 support elsewhere, so board-level capability differs from family-level expectations.
- **Study notes:** Cross-check with `hw/arm/stm32l4x5_soc.c` unimplemented list when debugging guest peripheral failures.

## `sources/virtualization-containers/qemu/docs/system/arm/bananapi_m2u.rst`
- **Purpose:** Usage and limitations for `bpim2u` (Allwinner R40-based board).
- **Important symbols/configuration:** Boot via `-kernel` or BootROM+`-sd`; Linux DTB `sun8i-r40-bananapi-m2-ultra.dtb`; functional test suite `func-arm-arm_bpim2u`.
- **Dependencies:** Linux/U-Boot build configs (`sunxi_defconfig`, `Bananapi_M2_Ultra_defconfig`), OpenWrt/buildroot images, SD image power-of-two resizing.
- **Integration role:** Practical bridge from QEMU model to realistic guest boot/media workflows.
- **Risks/gaps:** No HDMI/audio/RTC; typo-like flag mention (`-dbt`) in prose can mislead command copy/paste.
- **Study notes:** Distinguish “direct kernel boot” from “BootROM path” because required artifacts and troubleshooting differ.

## `sources/virtualization-containers/qemu/docs/system/arm/collie.rst`
- **Purpose:** Minimal device inventory for Sharp Zaurus SL-5500 (`collie`).
- **Important symbols/configuration:** Machine `collie`; implemented blocks include NOR flash, RTC, GPIO, UART, SSP.
- **Dependencies:** StrongARM SA1110 model support.
- **Integration role:** Quick capability declaration for legacy PDA emulation.
- **Risks/gaps:** No boot examples or known-good kernel guidance; likely requires external historical board knowledge.
- **Study notes:** Treat as a compact hardware checklist, not an operational guide.

## `sources/virtualization-containers/qemu/docs/system/arm/cpu-features.rst`
- **Purpose:** Deep reference for Arm CPU feature properties and probing/selection semantics.
- **Important symbols/configuration:** `-cpu` properties (`pmu`, `aarch64`, `sve*`, `sme*`, `kvm-*`, `x-rme`, `x-l0gptsz`), QMP `query-cpu-model-expansion`.
- **Dependencies:** Accelerator context (TCG/KVM) and host capability strongly affect valid property sets.
- **Integration role:** Core behavioral contract for management layers and advanced VM compatibility tuning.
- **Risks/gaps:** Feature dependency ordering can cause non-obvious errors; KVM constraints limit model expansion and supported toggles; experimental RME options are unstable by design.
- **Study notes:** Always probe full model first, then apply desired property set in one transaction; for SVE/SME prefer explicit enable list for reproducibility.

## `sources/virtualization-containers/qemu/docs/system/arm/cubieboard.rst`
- **Purpose:** Device summary for Allwinner A10-based `cubieboard`.
- **Important symbols/configuration:** Machine `cubieboard`; includes SATA, SDHCI, USB, SPI, I2C, EMAC, RTC.
- **Dependencies:** A10 SoC model in QEMU.
- **Integration role:** Concise emulated hardware coverage reference.
- **Risks/gaps:** No explicit missing-device list or boot command examples.
- **Study notes:** Use alongside generic Allwinner/Linux boot docs for real bring-up steps.

## `sources/virtualization-containers/qemu/docs/system/arm/digic.rst`
- **Purpose:** Status note for Canon A1100 (`canon-a1100`) emulation.
- **Important symbols/configuration:** Emulation rooted in CHDK/Magic Lantern reverse engineering; can run experimental barebox.
- **Dependencies:** Reverse-engineered DIGIC behavior.
- **Integration role:** Communicates scope and current viability.
- **Risks/gaps:** Explicitly cannot run original camera firmware; high incompleteness risk.
- **Study notes:** Best treated as experimental platform for bootloader/hardware RE tasks.

## `sources/virtualization-containers/qemu/docs/system/arm/emcraft-sf2.rst`
- **Purpose:** Device overview for SmartFusion2 SOM (`emcraft-sf2`).
- **Important symbols/configuration:** Cortex-M4 SoC; system timer/registers, SPI, UART, EMAC.
- **Dependencies:** Microsemi SmartFusion2 model.
- **Integration role:** Minimal capability declaration for embedded firmware testing.
- **Risks/gaps:** No boot recipe or missing-device matrix.
- **Study notes:** Expect to source board-specific firmware workflow externally.

## `sources/virtualization-containers/qemu/docs/system/arm/emulation.rst`
- **Purpose:** Architecture-level support matrix for Arm A/R/M profile in TCG.
- **Important symbols/configuration:** Large FEAT_* list, `max` CPU behavior, M-profile extension list.
- **Dependencies:** Arm architecture manuals for semantic detail; named CPU models gate subset exposure.
- **Integration role:** Baseline “what is implemented at architecture feature level” across system emulation docs.
- **Risks/gaps:** Feature presence here does not guarantee every machine/CPU exposes it; includes experimental caveats (e.g., RME).
- **Study notes:** Use this as capability ceiling; use board/CPU docs as capability filter.

## `sources/virtualization-containers/qemu/docs/system/arm/exynos.rst`
- **Purpose:** Brief mapping for Exynos4210 boards `nuri` and `smdkc210`.
- **Important symbols/configuration:** Machine names and Cortex-A9 SoC context.
- **Dependencies:** Exynos4 model support.
- **Integration role:** Entry-point identification, not operational documentation.
- **Risks/gaps:** No device tables or boot options.
- **Study notes:** Must pair with source code or other docs for practical use.

## `sources/virtualization-containers/qemu/docs/system/arm/imx25-pdk.rst`
- **Purpose:** Emulated device list for NXP `imx25-pdk`.
- **Important symbols/configuration:** ARM926-based i.MX25; includes AVIC, CCM, GPT/EPIT, FEC, RNGC, I2C/GPIO/USB.
- **Dependencies:** i.MX25 SoC subsystem models.
- **Integration role:** Quick board capability snapshot.
- **Risks/gaps:** No boot invocation guidance.
- **Study notes:** Useful for checking peripheral expectation mismatches in guest BSPs.

## `sources/virtualization-containers/qemu/docs/system/arm/imx8m.rst`
- **Purpose:** Detailed runbook for `imx8mp-evk` and `imx8mm-evk`.
- **Important symbols/configuration:** Direct `-kernel` boot, Buildroot defconfigs, SD bus attachment (`if=sd,bus=2`), optional `-accel kvm`.
- **Dependencies:** Buildroot-generated artifacts, Linux Image+DTB, i.MX8M device model.
- **Integration role:** Practical launch path plus explicit KVM caveats.
- **Risks/gaps:** KVM alters CPU type semantics and lacks EL2/EL3 for guest; machine excluded from virtualization security boundary expectations.
- **Study notes:** For trusted workload development use KVM for speed; for firmware chain testing stay with TCG/direct kernel assumptions.

## `sources/virtualization-containers/qemu/docs/system/arm/integratorcp.rst`
- **Purpose:** Emulated hardware list for `integratorcp`.
- **Important symbols/configuration:** Multiple CPU options, PL011 UARTs, PL110 LCD, PL181 MMC/SD, PS/2 via PL050.
- **Dependencies:** Classic Arm reference platform peripherals.
- **Integration role:** Defines supported legacy dev board profile.
- **Risks/gaps:** No boot examples or limitations section.
- **Study notes:** Good baseline for old Linux/RTOS targets expecting PrimeCell-heavy topology.

## `sources/virtualization-containers/qemu/docs/system/arm/kzm.rst`
- **Purpose:** Device summary for `kzm` (i.MX32-based board).
- **Important symbols/configuration:** ARM1136 CPU; LAN9118, AVIC/CCM, GPT/EPIT, I2C/GPIO/watchdog.
- **Dependencies:** i.MX32 model and LAN9118 device.
- **Integration role:** Compact compatibility reference.
- **Risks/gaps:** No explicit boot procedures.
- **Study notes:** Validate guest DTS against available peripherals before blaming kernel issues.

## `sources/virtualization-containers/qemu/docs/system/arm/max78000.rst`
- **Purpose:** Boot and support status for `max78000fthr`.
- **Important symbols/configuration:** Cortex-M4 SoC, unsupported RISC-V coprocessor; boot with `-kernel` and recommended loader at `0x10000000`.
- **Dependencies:** Optional ROM behavior emulation assumptions.
- **Integration role:** Clarifies memory placement required for practical firmware execution.
- **Risks/gaps:** Major missing peripherals (I2C/SPI/CNN/CRC) constrain realistic app coverage.
- **Study notes:** If ROM unavailable, ensure firmware vector table is valid to satisfy reset expectations.

## `sources/virtualization-containers/qemu/docs/system/arm/mcimx6ul-evk.rst`
- **Purpose:** Minimal identity statement for `mcimx6ul-evk`.
- **Important symbols/configuration:** Single Cortex-A7 CPU.
- **Dependencies:** i.MX6UL board model.
- **Integration role:** Placeholder-level board entry.
- **Risks/gaps:** Lacks supported-device and boot details.
- **Study notes:** Requires code-level inspection for real capability mapping.

## `sources/virtualization-containers/qemu/docs/system/arm/mcimx7d-sabre.rst`
- **Purpose:** Minimal identity statement for `mcimx7d-sabre`.
- **Important symbols/configuration:** i.MX7Dual-based SABRE board.
- **Dependencies:** i.MX7D model.
- **Integration role:** Name-to-hardware mapping only.
- **Risks/gaps:** Very sparse; contains minor typo (“based an an”).
- **Study notes:** Treat as index entry; consult source for actionable behavior.

## `sources/virtualization-containers/qemu/docs/system/arm/mps2.rst`
- **Purpose:** Comprehensive board-family doc for MPS2/MPS3 FPGA images (`mps2-an*`, `mps3-an*`).
- **Important symbols/configuration:** Image-specific machine names, AN536 `-smp 2`, AN524 `remap=BRAM|QSPI`.
- **Dependencies:** Guest image must match exact FPGA variant memory map and CPU type.
- **Integration role:** Key compatibility layer between abstract board name and concrete AN image behavior.
- **Risks/gaps:** Several hardware behaviors intentionally unimplemented or simplified (remap behavior, QSPI-as-ROM, no USB model on MPS3, AN536 SCC controls).
- **Study notes:** UART routing on AN536 is non-intuitive; serial silence may be wrong UART selection, not guest failure.

## `sources/virtualization-containers/qemu/docs/system/arm/musca.rst`
- **Purpose:** Overview for dual-Cortex-M33 Musca boards (`musca-a`, `musca-b1`).
- **Important symbols/configuration:** Asymmetric CPU features on Musca-A (CPU0 lacks FPU/DSP, CPU1 has them).
- **Dependencies:** SSE-200 subsystem model and variant-specific memory map.
- **Integration role:** Communicates high-level emulation shape and major omissions.
- **Risks/gaps:** Broad unimplemented peripheral list; wrong-variant firmware will fail due to map differences.
- **Study notes:** Build guest artifacts per exact variant and per-core feature assumptions.

## `sources/virtualization-containers/qemu/docs/system/arm/musicpal.rst`
- **Purpose:** Device summary for `musicpal` internet radio emulation.
- **Important symbols/configuration:** MV88W8618 core, RAM/SRAM/flash sizes, audio stack, display, buttons/wheels.
- **Dependencies:** Marvell-specific peripherals and codec model.
- **Integration role:** Legacy appliance platform capability declaration.
- **Risks/gaps:** No boot method guidance.
- **Study notes:** Useful for UI/input/audio path testing in vintage embedded stacks.

## `sources/virtualization-containers/qemu/docs/system/arm/nrf.rst`
- **Purpose:** nRF family status with current support focused on `microbit` (nRF51822).
- **Important symbols/configuration:** Boot via `-device loader,file=test.hex` (Intel HEX), ARMv6-M Cortex-M0 target.
- **Dependencies:** nRF51 peripheral subset model.
- **Integration role:** Clarifies supported generation and unsupported newer nRF lines.
- **Risks/gaps:** Missing watchdog/RTC/I2C/SPI/ADC/radio limits real wireless application fidelity.
- **Study notes:** Radio absence is critical; use for core/peripheral bring-up, not end-to-end BLE behavior.

## `sources/virtualization-containers/qemu/docs/system/arm/nuvoton.rst`
- **Purpose:** Board-family guide for Nuvoton iBMC (`npcm750-evb`, `quanta-gsj`, `npcm845-evb`, etc.).
- **Important symbols/configuration:** Machine variants by SoC family (NPCM7xx vs NPCM8xx), firmware boot as MTD `-drive ... if=mtd`.
- **Dependencies:** OpenBMC images (Jenkins) and BMC-centric peripherals.
- **Integration role:** BMC emulation capability matrix plus boot entrypoint for OpenBMC testing.
- **Risks/gaps:** Host-to-BMC LPC/eSPI path and many datacenter-critical blocks missing (KCS, VUART, GMAC, PCIe, security blocks, etc.).
- **Study notes:** Suitable for kernel/userspace portions that avoid host interface dependencies; login default note (`0penBmc`) helps test automation.

## `sources/virtualization-containers/qemu/docs/system/arm/orangepi.rst`
- **Purpose:** Full operational guide for `orangepi-pc` with Linux/U-Boot/NetBSD flows.
- **Important symbols/configuration:** Boot modes (`-kernel` vs BootROM `-sd`), globals (`allwinner-rtc.base-year`, `allwinner-sid.identifier`), USB storage attach syntax, functional test suite.
- **Dependencies:** Linux/U-Boot build configs, DTB (`sun8i-h3-orangepi-pc.dtb`), external image ecosystems (Armbian/official/buildroot).
- **Integration role:** High-value practical doc for end-to-end guest lifecycle on H3 model.
- **Risks/gaps:** No HDMI/audio; performance issues with SMP-heavy userland; minor typo references (`-dbt`) in prose.
- **Study notes:** Keep kernel append/root device aligned with storage attachment method (SD vs USB mass storage).

## `sources/virtualization-containers/qemu/docs/system/arm/raspi.rst`
- **Purpose:** Board matrix and capability list for Raspberry Pi family (`raspi0`..`raspi4b`).
- **Important symbols/configuration:** Board-to-CPU/RAM mapping; implemented Broadcom peripheral set.
- **Dependencies:** BCM peripheral emulation stack.
- **Integration role:** Central compatibility snapshot across Raspberry Pi machine types.
- **Risks/gaps:** Missing key Pi4 features (PCIe root port, GENET); PWM missing generally.
- **Study notes:** Board choice impacts RAM and CPU generation; avoid assuming full Pi4 networking/PCIe parity.

## `sources/virtualization-containers/qemu/docs/system/arm/realview.rst`
- **Purpose:** RealView variant overview and Linux config caveats.
- **Important symbols/configuration:** Machine variants (`realview-eb`, `realview-pb-a8`, etc.), kernel config requirements (`CONFIG_REALVIEW_HIGH_PHYS_OFFSET`, `CONFIG_SPARSEMEM`) and RAM expectations.
- **Dependencies:** Bootloader-kernel interactions and correct kernel memory model.
- **Integration role:** Prevents silent boot failures by documenting required guest configuration alignment.
- **Risks/gaps:** Wrong kernel config leads to non-booting behavior that looks like emulation failure.
- **Study notes:** Verify board-specific kernel config before peripheral debugging.

## `sources/virtualization-containers/qemu/docs/system/arm/sabrelite.rst`
- **Purpose:** Detailed reference for `sabrelite` (i.MX6 Quad board), Linux/U-Boot boot paths.
- **Important symbols/configuration:** Device superset caveat vs DTB-exposed subset, direct kernel boot CLI, U-Boot network boot sequence.
- **Dependencies:** Linux/U-Boot build configs and optional SD/TFTP flows.
- **Integration role:** Developer-centric bring-up guide across boot chain stages.
- **Risks/gaps:** Device availability depends on DTB, so “implemented in QEMU” may not mean “visible to guest”.
- **Study notes:** Distinguish model capability from board DTB policy when troubleshooting missing peripherals.

## `sources/virtualization-containers/qemu/docs/system/arm/sbsa.rst`
- **Purpose:** Describes `sbsa-ref` as standards-oriented server reference platform (BSA/SBSA/BBR aligned).
- **Important symbols/configuration:** Platform versioning (`machine-version-major/minor`), minimal DTB contract to firmware, supported server-style devices (AHCI/XHCI/PCIe E1000E/Bochs/watchdog).
- **Dependencies:** Firmware built for this static layout; specs-driven behavior expectations.
- **Integration role:** Firmware and compliance testing target distinct from generic `virt`.
- **Risks/gaps:** Minimal DTB is not Linux DTB; firmware compatibility can break across platform-version bumps.
- **Study notes:** Track platform version history to diagnose firmware regressions tied to board evolution.

## `sources/virtualization-containers/qemu/docs/system/arm/stellaris.rst`
- **Purpose:** Device summaries for `lm3s6965evb` and `lm3s811evb`.
- **Important symbols/configuration:** Flash/SRAM sizes differ; display interface differs (`I2C` SSD0303 vs SSI SSD0323).
- **Dependencies:** Cortex-M3 and board-specific display/peripheral wiring.
- **Integration role:** Lightweight board capability matrix for Stellaris targets.
- **Risks/gaps:** No boot instructions or missing-device declarations.
- **Study notes:** Model differences matter for firmware expecting exact display bus/protocol.

## `sources/virtualization-containers/qemu/docs/system/arm/stm32.rst`
- **Purpose:** Family-level STM32 board support status and shared boot pattern.
- **Important symbols/configuration:** Machine list by STM32 series, common boot via `-kernel`, peripheral support/missing matrix.
- **Dependencies:** STM32F1/F2/F4/L4 SoC models and board wrappers.
- **Integration role:** Baseline expectation for STM32 emulation breadth across boards.
- **Risks/gaps:** Large missing set includes DMA/GPIO/I2C/USB/RTC/watchdog, limiting realism for production firmware.
- **Study notes:** Always reconcile family-level claims with board-specific pages (e.g., `b-l475e-iot01a`).

## `sources/virtualization-containers/qemu/docs/system/arm/sx1.rst`
- **Purpose:** Basic emulation description for Siemens SX1 (`sx1`, `sx1-v1`).
- **Important symbols/configuration:** OMAP310 (ARM925T), flash layout differs by version, `-pflash` for ROM image.
- **Dependencies:** OMAP310 SoC blocks and board-specific flash geometry.
- **Integration role:** Legacy mobile platform quick reference.
- **Risks/gaps:** Sparse details; version-specific storage sizes easy to misconfigure.
- **Study notes:** Confirm model version before crafting flash images.

## `sources/virtualization-containers/qemu/docs/system/arm/versatile.rst`
- **Purpose:** Hardware summary and Linux boot guidance for `versatileab`/`versatilepb`.
- **Important symbols/configuration:** PCI bridge only maps PCI memory space (not I/O space), example kernel build/boot commands.
- **Dependencies:** Guest drivers must support memory-mapped PCI control for some devices.
- **Integration role:** Classic reference platform with practical boot recipe.
- **Risks/gaps:** Some PCI devices fail due to missing PCI I/O space support.
- **Study notes:** If NIC/storage device fails, check whether driver expects PCI I/O ports.

## `sources/virtualization-containers/qemu/docs/system/arm/vexpress.rst`
- **Purpose:** Coverage and differences for `vexpress-a9` and `vexpress-a15`.
- **Important symbols/configuration:** `-machine secure=on`, `-machine virtualization=on`, virtio-mmio transport addresses/IRQs, SD-only storage reality.
- **Dependencies:** Guest DTB handling, SD-rootfs boot model.
- **Integration role:** Mid-generation ARM dev board model with explicit divergence notes.
- **Risks/gaps:** Many unimplemented blocks; defaults may omit TrustZone/virt extensions unless explicitly enabled.
- **Study notes:** QEMU DTB auto-edits virtio nodes only when DTB is provided; account for that in custom board files.

## `sources/virtualization-containers/qemu/docs/system/arm/virt.rst`
- **Purpose:** Canonical generic ARM virtual platform doc (`virt`), machine options, and best practices.
- **Important symbols/configuration:** Versioned machine types (`virt-X.Y`), options (`secure`, `virtualization`, `mte`, `gic-version`, `msi`, `iommu`, `acpi`, `cxl`, `highmem*`, `dtb-randomness`), CPU model guidance.
- **Dependencies:** Accelerator (TCG/KVM/HVF), guest kernel config (`CONFIG_PCI`, `CONFIG_VIRTIO_PCI`, etc.), DTB-driven discovery.
- **Integration role:** Primary production VM target for non-board-specific ARM guests.
- **Risks/gaps:** Non-versioned `virt` and `-cpu max` can reduce migration stability; advanced knobs (experimental GICv5) are unstable.
- **Study notes:** For portable/migratable fleets pin both machine version and CPU model; treat DTB as authoritative except fixed flash/RAM base addresses.

## `sources/virtualization-containers/qemu/docs/system/arm/vmapple.rst`
- **Purpose:** How to run `vmapple` emulating Apple Virtualization.framework device model.
- **Important symbols/configuration:** Requires Apple Silicon + macOS >=12 host, guest macOS 12 VM artifacts, UUID extraction script, aux trimming, `-M vmapple,uuid=...`, HVF accel, vmapple virtio block variants.
- **Dependencies:** Existing Virtualization.framework-installed VM image set and Apple host environment.
- **Integration role:** Interop path for Apple guest virtualization model in QEMU.
- **Risks/gaps:** Guest versions newer than 12.x explicitly unsupported; workflow tightly coupled to host tooling/artifacts.
- **Study notes:** Preserve artifact preparation steps (UUID/aux trim) exactly; startup failures often stem from prep mismatches.

## `sources/virtualization-containers/qemu/docs/system/arm/xenpvh.rst`
- **Purpose:** Describes `xenpvh` as Xen IOREQ backend mode rather than standalone VM manager.
- **Important symbols/configuration:** Xen attach flow (`-xen-domid`, `-xen-attach`), optional TPM path (`-tpmdev emulator`, `tpm-base-addr`, swtpm socket).
- **Dependencies:** Xen toolstack control plane and host `swtpm` when TPM enabled.
- **Integration role:** Integration node between Xen domains and QEMU device emulation.
- **Risks/gaps:** Operational complexity split across Xen/QEMU/swtpm; command-line correctness is sensitive.
- **Study notes:** Treat TPM as an add-on pipeline (host daemon + socket + QEMU wiring), not a single flag.

## `sources/virtualization-containers/qemu/docs/system/arm/xlnx-versal-virt.rst`
- **Purpose:** Virtual-board documentation for AMD Versal/Versal Gen2 models with rich examples.
- **Important symbols/configuration:** Machines `amd-versal-virt`/`amd-versal2-virt`, DTB generation/`-dtb` rewriting, PSCI behavior split by `-kernel`, optional `ospi-flash`, BBRAM/eFUSE file backends, CAN bus bindings.
- **Dependencies:** Linux/PetaLinux/ATF/U-Boot/Xen boot chains, host SocketCAN for CAN integration.
- **Integration role:** High-detail bring-up guide for heterogeneous SoC virtualization and firmware experimentation.
- **Risks/gaps:** PL/AIE unmodeled; security warning for sensitive BBRAM/eFUSE data in plaintext model memory/files; some features absent in Gen2 (eFUSE note).
- **Study notes:** Distinguish “OS boot path” vs “firmware boot path” because PSCI and DTB placement differ materially.

## `sources/virtualization-containers/qemu/docs/system/arm/xlnx-zcu102.rst`
- **Purpose:** Short machine note for `xlnx-zcu102`.
- **Important symbols/configuration:** CPU mix (4x A53 + 2x R5F); machine options `secure` and `virtualization`.
- **Dependencies:** ZynqMP model.
- **Integration role:** Minimal option surface reference.
- **Risks/gaps:** No device list or boot examples.
- **Study notes:** Use as option quick-check; rely on broader ZynqMP docs/source for complete behavior.

## `sources/virtualization-containers/qemu/docs/system/arm/xlnx-zynq.rst`
- **Purpose:** Device coverage and boot notes for `xilinx-zynq-a9`.
- **Important symbols/configuration:** Supports Cortex-A9 MPCore + common PS peripherals; boot mode option `-machine boot-mode={jtag|sd|qspi|nor}`.
- **Dependencies:** Zynq 7000 TRM-aligned SoC model and supplied DTB/kernel/initrd.
- **Integration role:** Practical launch entry for Zynq-7000 style workloads.
- **Risks/gaps:** Example uses `qemu-system-aarch64` for an A9 platform; users must ensure tool/binary choices match guest architecture expectations.
- **Study notes:** Boot-mode option is key when validating guest boot ROM paths vs direct kernel boot behavior.

