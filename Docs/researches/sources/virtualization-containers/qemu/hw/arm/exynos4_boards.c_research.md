# Research: sources/virtualization-containers/qemu/hw/arm/exynos4_boards.c

Source group: `group-036214-bd23696fac85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/arm/boot.c`
- **Purpose:** Core ARM boot orchestration for QEMU boards: kernel/image loading, boot stub generation, DTB/ATAGS setup, PSCI setup, SMP secondary boot, and CPU reset-time entry behavior.
- **Important symbols/config:** `arm_load_kernel()`, `arm_setup_direct_kernel_boot()`, `arm_setup_firmware_boot()`, `arm_load_dtb()`, `do_cpu_reset()`, `arm_write_bootloader()`, fixup tables (`bootloader`, `bootloader_aarch64`, `smpboot`), load offsets (`KERNEL_LOAD_ADDR`, `KERNEL64_LOAD_ADDR`), and `arm_boot_info` hooks (`modify_dtb`, `write_secondary_boot`, `secondary_cpu_reset_hook`, etc.).
- **Dependencies:** QEMU loader/fw_cfg/device-tree helpers, ARM CPU feature flags (EL2/EL3/AArch64), KVM/TCG behavior, memory-device/NUMA introspection, ROM blob reset semantics.
- **Integration role:** Shared infrastructure used by many ARM machine files; board code mostly fills `arm_boot_info` and delegates actual boot mechanics here.
- **Risks:** Heavy use of `assert()`/`exit(1)` for invalid configs; boot behavior varies by EL/security/PSCI settings; DTB placement and initrd placement are address-sensitive; ATAGS path has `<4GiB` RAM constraint.
- **Study notes:** Trace call flow `arm_load_kernel()` → direct/firmware path → possible DTB rewrite → reset hook (`do_cpu_reset`) for final CPU mode/PC selection.

## FILE: `sources/virtualization-containers/qemu/hw/arm/collie.c`
- **Purpose:** Machine model for Sharp Zaurus SL-5500 (“collie”) using SA-1110.
- **Important symbols/config:** Fixed RAM `512 MiB`; flash setup via `pflash_cfi01_register()` at `SA_CS0/SA_CS1`; boot info `loader_start = SA_SDCS0`, `board_id = 0x208`.
- **Dependencies:** `sa1110_init()`, pflash block backends, `arm_load_kernel()`, board memory map constants from `strongarm.h`.
- **Integration role:** Thin board wrapper that instantiates SoC/peripherals and hands kernel boot to generic ARM boot code.
- **Risks:** Rejects non-default RAM size; assumes two pflash devices and fixed mapping.
- **Study notes:** Good minimal example of legacy ARM board wiring + direct use of `arm_boot_info`.

## FILE: `sources/virtualization-containers/qemu/hw/arm/cubieboard.c`
- **Purpose:** Cubieboard machine definition around Allwinner A10 SoC.
- **Important symbols/config:** Enforces RAM to `512 MiB` or `1 GiB`; rejects BIOS (`machine->firmware`); configures EMAC PHY addr and timer clocks; optional BootROM SD path via `allwinner_a10_bootrom_setup()`.
- **Dependencies:** `AwA10State`, I2C PMU (`axp209_pmu`), SD card bus/device, `arm_load_kernel()`.
- **Integration role:** Board-level policy + peripheral attachment; delegates kernel boot to shared ARM boot logic.
- **Risks:** Hard-fails on unsupported firmware/RAM values; IDE path noted TODO.
- **Study notes:** Distinguishes BootROM SD boot (no kernel passed) vs normal kernel boot path.

## FILE: `sources/virtualization-containers/qemu/hw/arm/digic.c`
- **Purpose:** Canon DIGIC SoC device model (not board), with ARM946 CPU, timers, UART.
- **Important symbols/config:** `digic_init()` child creation; `digic_realize()` sets `reset-hivecs=true`, maps timers at `0xc0210000 + n*0x100`, UART at `0xc0800000`.
- **Dependencies:** DIGIC timer/UART device types; `serial_hd(0)` chardev binding.
- **Integration role:** Reusable SoC block consumed by DIGIC board machine(s).
- **Risks:** `user_creatable=false` because realize directly consumes global serial backend.
- **Study notes:** Clean split between SoC device model and board ROM/memory handling in companion file.

## FILE: `sources/virtualization-containers/qemu/hw/arm/digic_boards.c`
- **Purpose:** DIGIC board-level machines (currently Canon A1100) with ROM/pflash handling.
- **Important symbols/config:** `DigicBoard` hooks (`add_rom0/add_rom1`), ROM load helper `digic_load_rom()`, pflash model `digic4_add_k8p3215uqb_rom()`, machine defaults (`64 MiB` RAM).
- **Dependencies:** DIGIC SoC device, `pflash_cfi02_register()`, BIOS file lookup/load functions, qtest guard.
- **Integration role:** Combines generic DIGIC SoC with board-specific flash chip emulation and firmware image attachment.
- **Risks:** Firmware load is fatal on missing/bad image outside qtest; RAM size fixed by machine class.
- **Study notes:** Pattern for board families: shared init + per-board ROM wiring through function pointers.

## FILE: `sources/virtualization-containers/qemu/hw/arm/exynos4210.c`
- **Purpose:** Full Exynos4210 SoC model with CPU cluster, dual GIC path, combiners, many peripherals, and custom SMP secondary boot blob.
- **Important symbols/config:** Huge IRQ topology via `combiner_grp_to_gic_id`, `combinermap`, `exynos4210_init_board_irqs()`; custom secondary loader `exynos4210_write_secondary()`; SoC realization in `exynos4210_realize()`.
- **Dependencies:** A9 MPCore private region, external GIC, internal/external combiners, OR/split IRQ devices, UART/I2C/SDHCI/EHCI/PL330/etc.
- **Integration role:** SoC backbone used by Exynos4 boards; exports IRQ helper `exynos4210_get_irq()` and SMP boot helper used by board boot info.
- **Risks:** IRQ routing complexity is high; splitter count must exactly match `EXYNOS4210_NUM_SPLITTERS`; partial device fidelity in comments/approximations.
- **Study notes:** Focus on IRQ fanout construction first; most peripheral wiring follows a repeated realize/map/connect pattern.

## FILE: `sources/virtualization-containers/qemu/hw/arm/exynos4_boards.c`
- **Purpose:** Board wrappers for Exynos4210-based NURI and SMDKC210 machines.
- **Important symbols/config:** Static board tables for `board_id`, `smp_bootreg_addr`, RAM; boot info sets `write_secondary_boot = exynos4210_write_secondary`; optional LAN9118 NIC on SMDKC210.
- **Dependencies:** Exynos4210 SoC device, `arm_load_kernel()`, LAN9118 NIC, RAM split across DRAM0/DRAM1 ranges.
- **Integration role:** Board policy layer over Exynos4210 SoC, including RAM layout and machine metadata (CPU count fixed to SoC max).
- **Risks:** Uses static mutable `exynos4_board_binfo`; assumes fixed 1 GiB in board tables.
- **Study notes:** See `exynos4_boards_init_common()` for the shared setup path and per-board deltas.

## FILE: `sources/virtualization-containers/qemu/hw/arm/fsl-imx25.c`
- **Purpose:** i.MX25 SoC model with ARM926 + AVIC + core peripherals and memory regions.
- **Important symbols/config:** Child arrays for UART/GPT/EPIT/I2C/GPIO/eSDHC/USB; `IMX25_ESDHC_CAPABILITIES`; property `fec-phy-num`.
- **Dependencies:** IMX peripheral device types, AVIC interrupt controller, `serial_hd()`, NIC config helper, ROM/RAM/alias MemoryRegions.
- **Integration role:** Reusable SoC device used by i.MX25 board models (e.g., `imx25_pdk`).
- **Risks:** `user_creatable=false` due global serial assumptions and single-CPU board expectations; many hard-wired MMIO/IRQ constants.
- **Study notes:** Good template for older i.MX SoC style: explicit realize loops + static addr/irq tables.

## FILE: `sources/virtualization-containers/qemu/hw/arm/fsl-imx31.c`
- **Purpose:** i.MX31 SoC model (ARM1136 + AVIC + basic peripherals).
- **Important symbols/config:** Initializes UART/GPT/EPIT/I2C/GPIO/WDT; sets GPIO `has-edge-sel=false`; secure ROM + ROM + IRAM + alias regions.
- **Dependencies:** IMX31-specific CCM/GPT, AVIC, serial backend, MemoryRegion APIs.
- **Integration role:** SoC device for i.MX31 machine models.
- **Risks:** `user_creatable=false` for same serial/global assumptions; some behaviors simplified versus real silicon.
- **Study notes:** Similar structure to i.MX25, with fewer subsystems and explicit secure ROM mapping.

## FILE: `sources/virtualization-containers/qemu/hw/arm/fsl-imx6.c`
- **Purpose:** i.MX6 SoC model with Cortex-A9 MPCore, GIC, and broad peripheral set including PCIe.
- **Important symbols/config:** CPU count bounded by `FSL_IMX6_NUM_CPUS`; secondary CPUs start powered off; properties like `fec-phy-num`; PCIe IRQ fan-in via `pcie4_msi_irq` OR gate.
- **Dependencies:** A9MPCore, IMX6 peripheral devices (UART/GPIO/I2C/uSDHC/USB/SPI/ENET/WDT), DesignWare PCIe host, unimplemented placeholder devices.
- **Integration role:** Foundation SoC for i.MX6 board machines; integrates SMP, interrupts, MMIO map, and on-chip memories.
- **Risks:** Mixed implemented/unimplemented hardware; many fixed capability constants; relies on global `serial_hd()`.
- **Study notes:** Follow realize order: CPU/GIC first, then clocks/controllers, then I/O blocks, then memory regions.

## FILE: `sources/virtualization-containers/qemu/hw/arm/fsl-imx6ul.c`
- **Purpose:** i.MX6UL SoC model (single Cortex-A7) with extensive peripheral mapping and many placeholders.
- **Important symbols/config:** Enforces single CPU; ENET dual-controller PHY linkage via `phy-connected`; multiple `create_unimplemented_device()` ranges; watchdog pretimeout enabled.
- **Dependencies:** A15MPCORE_PRIV as A7 cluster container, IMX6UL-specific GPT/CCM plus generic IMX peripherals, chipidea USB, LCDIF.
- **Integration role:** Mid-fidelity SoC model for 6UL boards with real core peripherals and stubs for missing blocks.
- **Risks:** Large unimplemented surface (audio/CAN/ADC/etc.); typo-like naming reuse (`"a7mpcore-qspi"` used for CAAM placeholder) suggests maintenance hazard.
- **Study notes:** Two-phase ENET setup (properties first, then realize) is crucial due cross-controller MDIO dependency.

## FILE: `sources/virtualization-containers/qemu/hw/arm/fsl-imx7.c`
- **Purpose:** i.MX7 SoC model with 1–2 Cortex-A7 CPUs, broad peripheral set, and many unimplemented blocks.
- **Important symbols/config:** Dynamic CPU creation by `ms->smp.cpus`; secondary CPU power-off defaults; ENET dual-link property handling; PCIe + MSI OR gate; many stubs.
- **Dependencies:** A15MPCORE_PRIV/GIC path, IMX7-specific CCM/analog/SRC/GPR/GPT plus common IMX peripherals.
- **Integration role:** Main SoC implementation for i.MX7 board models, including SMP and interrupt wiring.
- **Risks:** Heavy dependence on stubs for subsystems; global serial/NIC assumptions; correctness sensitive to IRQ index constants.
- **Study notes:** Compare with i.MX6UL for shared design patterns and incremental SoC generation changes.

## FILE: `sources/virtualization-containers/qemu/hw/arm/fsl-imx8mm.c`
- **Purpose:** i.MX8MM SoC model (AArch64, GICv3) with large declarative memmap and selective implemented peripherals.
- **Important symbols/config:** `fsl_imx8mm_memmap[]`; CPU feature toggles under KVM (`has_el2/has_el3`), `cntfrq=8MHz`; GICv3 redistributor region count array; aggregated GPT5/6 IRQ via OR gate.
- **Dependencies:** GICv3 class, KVM PMU integration hooks, IMX8MP-derived CCM/analog components, DWC3 USB, USDHC/ENET/PCIe models.
- **Integration role:** Modern SoC core used by `imx8mm-evk`; maps implemented blocks and auto-creates stubs for remaining regions.
- **Risks:** Partial implementation with many `create_unimplemented_device()` regions; KVM/PMU and timer wiring correctness is subtle; ENET 1588 IRQ constant references IMX6 symbol.
- **Study notes:** Memmap-driven structure is key; implemented-vs-stub split happens centrally in final loop.

## FILE: `sources/virtualization-containers/qemu/hw/arm/fsl-imx8mp.c`
- **Purpose:** i.MX8MP SoC model, architecturally similar to i.MX8MM but with expanded peripherals/address map.
- **Important symbols/config:** Large `fsl_imx8mp_memmap[]`; GICv3 + A53 SMP setup; six I2C controllers; GPT5/6 shared IRQ OR gate; PCIe + PHY blocks.
- **Dependencies:** Same modern stack as 8MM (GICv3, KVM PMU hooks, DWC3, IMX ENET/USDHC/SPI/I2C/UART, DesignWare PCIe).
- **Integration role:** Backing SoC for `imx8mp-evk`; provides device instantiation and default stubs for unimplemented regions.
- **Risks:** Partial fidelity with many placeholder regions; per-loop local tables are re-created repeatedly (style/readability cost); same ENET 1588 IRQ cross-symbol usage pattern.
- **Study notes:** Directly comparable to 8MM file; differences are mostly memmap breadth and peripheral counts.

## FILE: `sources/virtualization-containers/qemu/hw/arm/imx25_pdk.c`
- **Purpose:** Board model for i.MX25 PDK using `FslIMX25State`.
- **Important symbols/config:** RAM placement and aliasing across SDRAM0/1 windows; boot info setup (`loader_start`, `board_id=1771`); SD card attachment to each eSDHC; qtest guard before `arm_load_kernel()`.
- **Dependencies:** i.MX25 SoC device, SD card bus, `arm_load_kernel()`, memory alias APIs.
- **Integration role:** Board glue on top of SoC model, especially memory map behavior beyond core SoC.
- **Risks:** Uses one `ram_alias` field repeatedly in loop (only one alias object retained); fixed memory assumptions; kernel boot skipped only via explicit qtest check.
- **Study notes:** Useful example of board-level RAM alias emulation separate from SoC internals.

## FILE: `sources/virtualization-containers/qemu/hw/arm/imx8mm-evk.c`
- **Purpose:** i.MX8MM EVK machine definition on top of `FSL_IMX8MM` SoC.
- **Important symbols/config:** `boot_info` with PSCI SMC and DTB modifier; DTB patching removes unsupported nodes and `cpu-idle-states`; under KVM removes timer `clock-frequency`; default CPU type is `host` under KVM, else `cortex-a53`.
- **Dependencies:** i.MX8MM SoC, ARM boot framework, libfdt node/property nop helpers, SD card bus setup.
- **Integration role:** Board-specific policy, RAM limit validation, DTB sanitization for current emulation coverage.
- **Risks:** DTB surgery may hide expected hardware descriptions; KVM-specific DTB edits can diverge from TCG behavior.
- **Study notes:** This file is the board counterpart to 8MM SoC’s partial implementation strategy.

## FILE: `sources/virtualization-containers/qemu/hw/arm/imx8mp-evk.c`
- **Purpose:** i.MX8MP EVK machine definition on top of `FSL_IMX8MP`.
- **Important symbols/config:** Same pattern as 8MM EVK: boot info with PSCI SMC + `modify_dtb`; removes unsupported FSPI node and CPU idle states; KVM timer-property cleanup; default CPU `host` under KVM.
- **Dependencies:** i.MX8MP SoC, ARM boot loader path, libfdt, SD-card wiring.
- **Integration role:** Board entrypoint defining machine defaults (`4` CPUs, `6 GiB` RAM default) and compatibility adjustments.
- **Risks:** Runtime DTB mutation may mask missing device support; hard RAM max check exits on overflow.
- **Study notes:** Compare with `imx8mm-evk.c`; nearly identical board logic with SoC-specific constants and node list differences.

