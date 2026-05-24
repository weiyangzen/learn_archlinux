# Research: sources/virtualization-containers/qemu/hw/riscv/microblaze-v-generic.c

Source group: `group-036312-12eba51aa788`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/Kconfig`
- **Purpose:** Build-time feature matrix for RISC-V hw targets; toggles boards and helper subsystems.
- **Important symbols/config:** `RISCV_VIRT`, `MICROCHIP_PFSOC`, `OPENTITAN`, `MICROBLAZE_V`, `MIPS_BOSTON_AIA`, plus helper toggles like `RISCV_IOMMU`, `RISCV_NUMA`, `IBEX`.
- **Dependencies/selects:** Boards gate on `RISCV32`/`RISCV64` and pull in device models via `select` (`PLIC`, `ACLINT`, PCI/ACPI/IOMMU blocks, vendor peripherals).
- **Integration role:** Drives which C files are compiled (paired with `meson.build`) and which machine types are exposed.
- **Risks:** Heavy `select` chains can silently couple boards to subsystems; `default y` on many machines increases default surface/maintenance burden.
- **Study notes:** Track this jointly with `meson.build` to map symbol -> object file -> runtime machine availability.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/boot.c`
- **Purpose:** Shared RISC-V boot pipeline utilities: firmware/kernel/initrd loading, FDT placement/loading, reset-vector setup, fw_cfg handoff.
- **Important symbols/config:** `riscv_load_firmware`, `riscv_load_kernel`, `riscv_compute_fdt_addr`, `riscv_setup_rom_reset_vec`, `riscv_setup_firmware_boot`, `RISCVBootInfo`.
- **Dependencies:** ELF/image loaders, OpenSBI fw_dynamic structs, libfdt, machine RAM sizing, CPU feature bits (`Zicsr`, RV32/RV64), KVM checks for PLIC hart config.
- **Integration role:** Central glue used by board implementations to avoid duplicating boot logic and ABI conventions.
- **Risks:** Many fatal `exit(1)` paths; FDT placement assumes contiguous DRAM window; reset vector encoding is hand-crafted and arch-width dependent.
- **Study notes:** Verify per-board call ordering (`boot_info_init` -> firmware/kernel load -> FDT compute/load -> reset vec), especially when `-bios none/default` interacts with kernel load address.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/boston-aia.c`
- **Purpose:** Machine model for `boston-aia` (MIPS Boston-derived board running RISC-V CPS/AIA stack).
- **Important symbols/config:** `boston_memmap`, LCD/platreg MMIO ops, `gen_firmware`, `xilinx_pcie_init`, `boston_mach_init`, `DEFINE_MACHINE("boston-aia", ...)`.
- **Dependencies:** `RISCVCPSState`, Xilinx PCIe host, AHCI + IDE drives, e1000e NICs, serial-mm, qtest gating.
- **Integration role:** Top-level board composition tying CPU cluster, interrupt fabric, RAM aliases, flash, PCIe, storage, UART/LCD.
- **Risks:** Strict RAM constraints (1–4 GiB, GiB-aligned); custom reset firmware blob is brittle; many emulated registers/devices are partial/unimplemented.
- **Study notes:** Compare memory map and boot path with legacy Boston behavior; inspect how CPS provides `aplic` IRQ sink consumed here.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/cps.c`
- **Purpose:** Emulates Coherent Processing System container for RISC-V: CPU creation, mhartid layout, CPC/GCR, interrupt/timer blocks.
- **Important symbols/config:** `riscv_cps_realize`, properties (`num-vp`, `num-hart`, `num-core`, `gcr-base`, `cpu-type`), `MHARTID_*` composition.
- **Dependencies:** CPC/GCR object types, ACLINT/APLIC creators, global MSI behavior (`msi_nonbroken`), reset framework.
- **Integration role:** Reusable subsystem board code instantiates (e.g., boston-aia) to get cluster/power-control/register topology.
- **Risks:** `num_vp` validation only covers max count; cluster math assumes divisibility; comment notes forced `msi_nonbroken` revert (global side effect risk).
- **Study notes:** Validate hart indexing vs guest expectations and ensure interrupt-controller instance pointers (`s->aplic`) are stable for parent board wiring.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/meson.build`
- **Purpose:** Compile-unit wiring for RISC-V hw sources under Meson.
- **Important symbols/config:** Conditional `riscv_ss.add(when: 'CONFIG_*', if_true: files(...))` for NUMA, boards, IOMMU, CPS/Boston.
- **Dependencies:** Mirrors Kconfig symbols; missing symbol/file alignment would break build feature availability.
- **Integration role:** Final build graph bridge from configuration to object inclusion.
- **Risks:** Kconfig/meson drift can create dead configs or missing implementations.
- **Study notes:** Keep as first stop when adding/removing board features; verify both build-system layers together.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/microblaze-v-generic.c`
- **Purpose:** Board model for `amd-microblaze-v-generic` using a RISC-V CPU plus Xilinx-style peripheral set.
- **Important symbols/config:** Fixed base addresses/IRQs, `mb_v_generic_init`, one-CPU machine class constraints.
- **Dependencies:** Xilinx intc, timer, uartlite, ethernetlite, axi-ethernet + axi-dma object-link plumbing, serial, NIC config helpers.
- **Integration role:** Provides vendor-specific bring-up platform with BRAM + DDR and mixed implemented/unimplemented peripherals.
- **Risks:** Many `create_unimplemented_device` placeholders; object link sequencing for AXI stream endpoints is fragile; hard-coded CPU feature disables (`h`,`d`).
- **Study notes:** Trace interrupt routing through `xlnx.xps-intc` and confirm guest DTS assumptions match this memory/IRQ map.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/microchip_pfsoc.c`
- **Purpose:** Full machine + SoC model for Microchip PolarFire SoC Icicle Kit.
- **Important symbols/config:** Large `microchip_pfsoc_memmap`, SoC child init/realize, `microchip_icicle_kit_machine_init`, firmware-selection matrix, CLINT freq property.
- **Dependencies:** Hart arrays/clusters, PLIC/ACLINT, Cadence GEM/SDHCI, SiFive PDMA, custom SYSREG/DDR/IOSCB devices, boot helpers (`boot.c`).
- **Integration role:** High-complexity platform integration with split low/high DRAM aliases, SD auto-attach, optional DTB loading.
- **Risks:** No generated DTB (warns user); many peripherals stubbed; firmware/kernel logic has multiple mode branches; RAM minimum and HSS assumptions are strict.
- **Study notes:** Study boot decision table carefully (`-bios`/`-kernel` combinations) and how reset vector is placed in eNVM window.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/numa.c`
- **Purpose:** RISC-V NUMA utility layer for socket/hart mapping, memory slicing, and FDT NUMA distance export.
- **Important symbols/config:** `riscv_socket_*` helpers, `riscv_socket_fdt_write_distance_matrix`, `riscv_numa_possible_cpu_arch_ids`.
- **Dependencies:** `MachineState` NUMA metadata (`numa_state`, `possible_cpus`), FDT helpers.
- **Integration role:** Consumed by NUMA-capable boards (notably `virt`) to standardize topology checks and DT representation.
- **Risks:** Assumes contiguous hart-id ranges per socket for validation logic; exits fatally on impossible NUMA node/cpu ratios.
- **Study notes:** Confirm caller populates `possible_cpus` consistently before NUMA checks and FDT generation.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/opentitan.c`
- **Purpose:** OpenTitan-compatible RISC-V board + lowRISC Ibex SoC composition.
- **Important symbols/config:** `ibex_memmap`, `opentitan_machine_init`, `lowrisc_ibex_soc_realize`, single-hart defaults (`TYPE_RISCV_CPU_IBEX`).
- **Dependencies:** Ibex-specific UART/timer/SPI-host devices, SiFive PLIC, hart array, boot helpers for firmware/kernel loading.
- **Integration role:** Minimal RAM board with broad MMIO map where many security peripherals are stubs.
- **Risks:** RAM size is fixed to default; extensive unimplemented devices limit software coverage; no dynamic DT generation shown.
- **Study notes:** Map implemented IRQs (UART/timer/SPI-host) vs stubs to understand what OpenTitan software can realistically boot/test.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/riscv-iommu-bits.h`
- **Purpose:** Spec-aligned constants/bitfields/struct layouts for RISC-V IOMMU registers, queue records, contexts, commands, and events.
- **Important symbols/config:** Register offsets (`RISCV_IOMMU_REG_*`), capability bits, `riscv_iommu_dc`, `riscv_iommu_command`, fault causes/ttypes, HPM event IDs.
- **Dependencies:** Used by all IOMMU implementation units (`riscv-iommu*.c/.h`).
- **Integration role:** Single source of protocol truth; decode/encode contract between MMIO model and translation/queue logic.
- **Risks:** Any mismatch from spec revisions propagates widely; typo-level issues in enums/macros can create hard-to-find behavior bugs.
- **Study notes:** Cross-check against cited spec revision (1.0, 3/2023) before extending features.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/riscv-iommu-hpm.c`
- **Purpose:** HPM support logic: cycle counter emulation, event-counter increment/filtering, overflow IRQ scheduling, event-to-counter mapping maintenance.
- **Important symbols/config:** `riscv_iommu_hpmcycle_read`, `riscv_iommu_hpm_incr_ctr`, `riscv_iommu_hpm_timer_cb`, `riscv_iommu_process_*` write handlers.
- **Dependencies:** IOMMU register helpers/state, virtual clock/timer, GLib hash table, tracepoints.
- **Integration role:** Called from MMIO read/write and translation path to implement perf-monitor semantics.
- **Risks:** Subtle race/timing behavior around overflow and inhibit toggles; map update correctness is crucial when event selectors are rewritten.
- **Study notes:** Follow CY inhibit transitions and overflow propagation (`IOHPMCYCLES.OVF` vs `IOCOUNTOVF`) for correctness auditing.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/riscv-iommu-hpm.h`
- **Purpose:** Public prototypes for IOMMU HPM helper entry points.
- **Important symbols/config:** Function declarations for cycle read, counter increment, timer callback, and write-side processors.
- **Dependencies:** Includes core `riscv-iommu.h` state definitions.
- **Integration role:** Interface boundary between generic IOMMU core and HPM helper module.
- **Risks:** Low by itself; drift between declarations and implementations can break build or runtime linkage.
- **Study notes:** Useful map of all HPM hook points expected by `riscv-iommu.c`.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/riscv-iommu-pci.c`
- **Purpose:** PCIe wrapper for core RISC-V IOMMU device.
- **Important symbols/config:** `RISCVIOMMUStatePci`, `riscv_iommu_pci_realize`, MSI-X vector layout (5 vectors), `riscv_iommu_pci_setup_iommu`.
- **Dependencies:** PCI config/bar APIs, MSI-X infra, core IOMMU child device, VM state (unmigratable).
- **Integration role:** Exposes IOMMU as PCI endpoint, configures interrupts and attaches IOMMU ops to root bus.
- **Risks:** Non-migratable state; behavior differs if platform lacks MSI-X (`warn_report_err` fallback); root-bus discovery failure is fatal.
- **Study notes:** Check how ICVEC vectors map to MSI-X table entries and how multiple IOMMUs on one bus are chained.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/riscv-iommu-sys.c`
- **Purpose:** SysBus/platform-device wrapper for core IOMMU with wired IRQ and software-managed MSI table/PBA MMIO windows.
- **Important symbols/config:** `RISCVIOMMUStateSys`, `riscv_iommu_sysdev_notify`, `riscv_iommu_sysdev_init_msi`, properties `addr/base-irq/irqchip`.
- **Dependencies:** SysBus IRQ plumbing, optional PCI bus autodiscovery for iommu_ops hookup, core IOMMU child.
- **Integration role:** Non-PCI integration path, supporting both WSI (wired) and MSI delivery selected via `FCTL_WSI`.
- **Risks:** `irqchip`/`base-irq` misconfiguration can silently break interrupts; MSI table emulation is minimal and write semantics are narrow.
- **Study notes:** Compare interrupt behavior with PCI variant; both share core but differ significantly in notification transport.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/riscv-iommu.c`
- **Purpose:** Core RISC-V IOMMU engine: MMIO CSR behavior, command/fault/PRI queues, context/pagetable walks, MSI/MRIF remap, caching, PCI IOMMU integration hooks.
- **Important symbols/config:** `RISCVIOMMUState`, `riscv_iommu_ctx_fetch`, `riscv_iommu_spa_fetch`, `riscv_iommu_translate`, `riscv_iommu_process_cq_tail`, `riscv_iommu_mmio_{read,write}`, memory-region class ops.
- **Dependencies:** Register bit defs, HPM helpers, DMA APIs, PCI bus/IOMMU ops, GLib hash tables, timers/tracing.
- **Integration role:** Shared backend used by both PCI and SysBus frontends; owns translation semantics and software-visible register contract.
- **Risks:** High complexity and many spec-state transitions; cache invalidation correctness is critical; many UNSPEC/edge paths handled via fault queues, easy to regress.
- **Study notes:** Read in slices: (1) ctx fetch/validation, (2) translation walk, (3) command queue invalidation semantics, (4) MMIO WARL/W1C behavior, (5) bus integration.

## FILE: `sources/virtualization-containers/qemu/hw/riscv/riscv-iommu.h`
- **Purpose:** Core state and helper API for the RISC-V IOMMU implementation.
- **Important symbols/config:** `struct RISCVIOMMUState`, `struct RISCVIOMMUContext`, property-facing fields (`enable_*`, `hpm_cntrs`, cache limits), register accessor inlines.
- **Dependencies:** QOM/qdev, DMA, generic hw/riscv iommu headers, bit definitions header.
- **Integration role:** Contract header shared by core and wrappers (`pci`, `sys`, `hpm`).
- **Risks:** Central struct layout changes ripple across modules; bitfield widths (devid/process_id) constrain behavior and must match spec/attrs limits.
- **Study notes:** Keep this open while reading `riscv-iommu.c`; most internal invariants are encoded in these fields.

