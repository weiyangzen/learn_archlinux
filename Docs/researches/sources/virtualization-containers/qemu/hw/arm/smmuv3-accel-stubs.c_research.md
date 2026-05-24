# Research: sources/virtualization-containers/qemu/hw/arm/smmuv3-accel-stubs.c

Source group: `group-036217-0e9f34177ce2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/arm/realview.c`
- **Purpose:** QEMU machine model for ARM RealView boards (`realview-eb`, `realview-eb-mpcore`, `realview-pb-a8`, `realview-pbx-a9`), wiring CPUs, RAM layout, IRQs, and board peripherals.
- **Important symbols/config:** `realview_init()`, `realview_binfo`, `realview_board_type`, `realview_board_id[]`, `SMP_BOOT_ADDR`, `SMP_BOOTREG_ADDR`, `GIC_EXT_IRQS`; machine class defaults (CPU type, max CPUs, SD auto-create).
- **Dependencies:** ARM boot loader path (`arm_load_kernel`), GIC/MPcore devices, PL0xx peripherals, PCI host (`realview_pci`), NICs (`smc91c111`/`lan9118`), SD/MMC (`pl181` + `TYPE_SD_CARD`), QOM/sysbus/qdev.
- **Integration role:** Legacy ARM board bring-up path; provides fixed memory map and device wiring for older kernels/firmware and regression coverage.
- **Risks:** Uses mutable global `realview_binfo`; hardcoded memory/IRQ maps; explicit “hack” RAM page at `0xe0000000` for secondary CPU boot indicates model workaround vs hardware-accurate flow.
- **Study notes:** Compare PB vs EB branches (`is_pb`, `is_mpcore`), especially RAM aliasing and GIC/periph base differences; review `split_irq_from_named()` for PL181 GPIO/sysctl signal fanout.

## `sources/virtualization-containers/qemu/hw/arm/sabrelite.c`
- **Purpose:** Machine model for Freescale i.MX6 SABRELITE board.
- **Important symbols/config:** `sabrelite_binfo`, `sabrelite_init()`, `TYPE_FSL_IMX6`, `fec-phy-num=6`, SPI NOR setup (`sst25vf016b`), secondary boot/reset hooks (intentionally no-op).
- **Dependencies:** i.MX6 SoC device model (`hw/arm/fsl-imx6.h`), ARM boot loader, SPI bus/flash, GPIO-to-CS wiring (`s->gpio[2]` line 19), qtest gating.
- **Integration role:** Thin board wrapper around SoC model: validates RAM size, maps DDR, adds board-specific flash and boot behavior.
- **Risks:** Direct internal SoC path resolution (`object_resolve_path_component(..., "spi1")`) is brittle; exits on RAM overflow via `exit(1)` (hard failure path).
- **Study notes:** This board boots via DT (`board_id = -1`); check interaction with `secure_boot = true` and SRC-managed secondary CPU handling in SoC model.

## `sources/virtualization-containers/qemu/hw/arm/sbsa-ref.c`
- **Purpose:** SBSA reference AArch64 platform machine model with firmware/pflash, GICv3/ITS, PCIe, SMMUv3, UART/RTC/WDT/GPIO/AHCI/XHCI, NUMA/FDT support.
- **Important symbols/config:** `SBSAMachineState`, `sbsa_ref_memmap[]`, `sbsa_ref_irqmap[]`, `create_fdt()`, `create_gic()`, `create_pcie()`, `sbsa_firmware_init()`, `RAMLIMIT_BYTES`, `SBSA_GTIMER_HZ=1GHz`.
- **Dependencies:** ARM boot + DT tooling, GICv3/ITS classes, pflash CFI, gpex PCI host, SMMUv3, ACPI/firmware assumptions, QEMU NUMA APIs.
- **Integration role:** Primary standards-oriented ARM server reference machine; central for SystemReady/SBSA-style boot testing and PCIe/SMMU integration.
- **Risks:** KVM explicitly unsupported; many fatal `exit(1)` validation paths; secure/non-secure memory overlays are subtle and easy to regress; firmware source constraints (`-bios` vs `if=pflash`) enforced strictly.
- **Study notes:** Track secure-memory view layering and dual-flash visibility rules; follow CPU creation + MP affinity + redistributor capacity checks for high-CPU-count behavior.

## `sources/virtualization-containers/qemu/hw/arm/smmu-common.c`
- **Purpose:** Shared ARM SMMU core logic for software translation cache (IOTLB), PTW helpers for stage-1/stage-2/nested translation, config invalidation, and PCI IOMMU bus-device plumbing.
- **Important symbols/config:** `smmu_iotlb_*` functions, `smmu_ptw_*`, `smmu_translate()`, hash-based caches (`configs`, `iotlb`), `SMMU_IOTLB_MAX_SIZE`, base realize/reset (`smmu_base_realize`, `smmu_base_reset_exit`).
- **Dependencies:** GLib hash tables, QEMU DMA accessors, PCI IOMMU hooks (`PCIIOMMUOps`), internal PTE helpers from `smmu-internal.h`.
- **Integration role:** Backend translation/invalidation engine used by concrete SMMU versions (including SMMUv3 device model).
- **Risks:** Cache invalidation correctness is complex (ASID/VMID/IPA/IOVA range matching); TLB eviction is coarse (`inv_all` at size limit); dependency on correct stage switching in nested paths.
- **Study notes:** Focus on `smmu_translate()` + `smmu_ptw()` call chain and how nested mode rewrites `cfg->stage/asid`; then map command-triggered invalidations from SMMUv3 front-end to these functions.

## `sources/virtualization-containers/qemu/hw/arm/smmu-internal.h`
- **Purpose:** Internal macros/helpers for SMMU page-table descriptor decoding, permission checks, level/index math, and invalidation metadata structs.
- **Important symbols/config:** PTE/type macros (`is_table_pte`, `PTE_AP`, `PTE_AF`), granule/level helpers (`level_shift`, `iova_level_offset`, `get_start_level`, `pgd_concat_idx`), `SMMUIOTLBPageInvInfo`.
- **Dependencies:** Bit extraction helpers and constants shared with `smmu-common.c`.
- **Integration role:** Critical low-level contract layer for translation logic correctness.
- **Risks:** `#define TBI1(tbi) ((tbi) & 0x2 >> 1)` has operator-precedence ambiguity and effectively behaves like `((tbi) & 1)`; worth verifying intent vs implementation.
- **Study notes:** Validate each helper against ARM ARM tables cited in callers; this file is small but high-impact on translation correctness.

## `sources/virtualization-containers/qemu/hw/arm/smmuv3-accel-stubs.c`
- **Purpose:** Build-time fallback stubs when accelerated SMMUv3 (`accel=on`) support is not compiled.
- **Important symbols/config:** `smmuv3_accel_init()` returns false with explicit error; other accel hooks mostly return success no-ops.
- **Dependencies:** SMMUv3 public accel API surface.
- **Integration role:** Keeps link/build stable across configs and cleanly rejects unavailable acceleration mode.
- **Risks:** Silent success from many no-op functions can hide missing functionality unless callers gate correctly via `accel`/init status.
- **Study notes:** Compare behavior with real accel implementation to ensure failure semantics are preserved where required.

## `sources/virtualization-containers/qemu/hw/arm/smmuv3-accel.c`
- **Purpose:** Accelerated SMMUv3 path using host `iommufd` vIOMMU and HWPT objects for VFIO PCI endpoints.
- **Important symbols/config:** compatibility checks (`smmuv3_accel_check_hw_compatible`), vIOMMU/HWPT/vEVENTQ lifecycle, STE install paths (`abort`/`bypass`/`translate`), custom `PCIIOMMUOps` for accel mode, shared sysmem AS optimization.
- **Dependencies:** iommufd backend, VFIO PCI, PCIe topology constraints, SMMUv3 internal register format/macros.
- **Integration role:** Offloads translation/invalidation plumbing to host IOMMU while preserving guest-visible SMMUv3 control model.
- **Risks:** Complex resource lifecycle (vdev/hwpt/viommu/veventq); device eligibility restrictions are strict (emulated endpoints disallowed); migration unsupported and must remain blocked.
- **Study notes:** Follow first-device path (`set_iommu_device` -> alloc viommu/hwpts), then incremental STE updates and teardown (`unset_iommu_device`) to understand ownership and cleanup guarantees.

## `sources/virtualization-containers/qemu/hw/arm/smmuv3-accel.h`
- **Purpose:** Public internal header defining accelerated SMMUv3 state structures and function interface.
- **Important symbols/config:** `SMMUv3AccelState`, `SMMUv3AccelDevice`, `SMMUS1Hwpt`, and accel hook prototypes.
- **Dependencies:** `smmu-common.h`, `system/iommufd.h`, Linux iommufd uapi (guarded by `CONFIG_LINUX`).
- **Integration role:** ABI contract between core SMMUv3 model and accel backend (or stubs).
- **Risks:** Struct coupling is tight to runtime ownership model; any field semantics drift can break lifecycle logic.
- **Study notes:** Use as map for reading `smmuv3.c` command handling hooks into accel functions.

## `sources/virtualization-containers/qemu/hw/arm/smmuv3-internal.h`
- **Purpose:** Internal SMMUv3 definitions: command/event encodings, queue helpers, feature/status helpers, and key decode utilities.
- **Important symbols/config:** `Cmd`/`Evt` layouts, `CMD_*` and `EVT_*` macros, queue macros (`Q_*`), event enums/stringifiers, `smmu_enabled()`, `tg2granule()`, `oas2bits()` declaration helpers.
- **Dependencies:** Register field helpers and shared SMMU/SMMUv3 common headers.
- **Integration role:** Central parsing/formatting contract used by `smmuv3.c` for MMIO register behavior and command/event queue semantics.
- **Risks:** Macro-heavy parsing layer can mask subtle bitfield mistakes; queue wrap/index macros are correctness-critical for guest command processing.
- **Study notes:** Start here before `smmuv3.c` to decode command handlers and event-recording paths quickly.

## `sources/virtualization-containers/qemu/hw/arm/smmuv3.c`
- **Purpose:** Full SMMUv3 device model: MMIO register block, command/event queue handling, config decode (STE/CD), translation dispatch, fault/event reporting, invalidation, migration state, and accel integration points.
- **Important symbols/config:** `smmuv3_translate()`, `smmuv3_cmdq_consume()`, `smmuv3_decode_config()`, `smmuv3_do_translate()`, `smmuv3_init_id_regs()`, `smmu_validate_property()`, device properties (`stage`, `accel`, `ril`, `ats`, `oas`, `ssidsize`).
- **Dependencies:** Base SMMU common layer, accel API, PCI/IOMMU notifier framework, VMState migration framework, ARM registerfield macros.
- **Integration role:** Front-end architectural model driving guest-visible SMMUv3 behavior and connecting to either software translation or host-accelerated path.
- **Risks:** High complexity in command/invalidation semantics and fault classification; property constraints are strict (notably accel mode limitations); migration blocked in accel mode.
- **Study notes:** Read in order: init/reset -> MMIO read/write -> command consume -> config decode -> translate fast path -> notifier invalidation hooks.

## `sources/virtualization-containers/qemu/hw/arm/stellaris.c`
- **Purpose:** Stellaris Cortex-M3 board family emulation (`lm3s811evb`, `lm3s6965evb`) plus in-file peripheral models (system controller, I2C master, partial ADC).
- **Important symbols/config:** `stellaris_init()`, board table `stellaris_boards[]`, `TYPE_STELLARIS_SYS`, `TYPE_STELLARIS_I2C`, `TYPE_STELLARIS_ADC`; device capability bits (`DC*` macros); extensive fixed SoC memory map wiring.
- **Dependencies:** ARMv7-M core (`TYPE_ARMV7M`/NVIC), PL011/PL061/PL022, watchdog, GPTM timer, NIC, SD/SSI, OLED/gamepad helper devices, VMState/reset framework.
- **Integration role:** Legacy MCU board support with mixed reused peripherals and custom controller emulation; useful for embedded firmware bring-up/regression.
- **Risks:** Multiple explicitly partial/unimplemented areas (ADC behavior, peripheral reset semantics, slave I2C, assorted unimplemented devices); comments note deliberate wiring approximations for OLED/SD chip-select behavior.
- **Study notes:** Separate concerns mentally: board wiring vs custom peripheral implementations; for correctness issues, verify capability-bit gated instantiation and clock propagation from `stellaris-sys` to dependent devices.

