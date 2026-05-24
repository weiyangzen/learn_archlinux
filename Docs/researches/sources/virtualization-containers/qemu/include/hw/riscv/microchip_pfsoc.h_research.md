# Research: sources/virtualization-containers/qemu/include/hw/riscv/microchip_pfsoc.h

Source group: `group-036412-bd71689f3770`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/riscv/boot.h`
- **Purpose:** Public boot helper API for RISC-V machines (firmware/kernel/initrd/FDT/reset vector orchestration).
- **Important symbols/config:** `RISCV32_BIOS_BIN`, `RISCV64_BIOS_BIN`; `RISCVBootInfo`; boot flow entry points like `riscv_find_and_load_firmware`, `riscv_load_kernel`, `riscv_setup_rom_reset_vec`, `riscv_setup_firmware_boot`.
- **Dependencies:** `cpu-defs`, loader APIs, `RISCVHartArrayState`, `MachineState`.
- **Integration role:** Shared contract used by multiple board models to keep boot behavior consistent across direct-kernel and firmware-boot paths.
- **Risks:** Address calculation bugs (`image_*`, FDT placement, ROM sizing) can cause early boot failures; 32/64-bit path mismatches are easy regression points.
- **Study notes:** Trace call order from machine init into firmware load, kernel load, FDT load, then reset vector setup.

### `sources/virtualization-containers/qemu/include/hw/riscv/boot_opensbi.h`
- **Purpose:** Encodes OpenSBI FW_DYNAMIC handoff ABI structures/constants for 32-bit and 64-bit targets.
- **Important symbols/config:** `FW_DYNAMIC_INFO_MAGIC_VALUE`, `FW_DYNAMIC_INFO_VERSION`, `FW_DYNAMIC_INFO_NEXT_MODE_*`; `fw_dynamic_info64/32`; `sbi_scratch_options`.
- **Dependencies:** `cpu-defs` integer types only; logically tied to OpenSBI handoff format.
- **Integration role:** Enables QEMU boot code to populate OpenSBI-consumable metadata before jumping to firmware.
- **Risks:** ABI layout/version drift or wrong mode/address fields will break firmware handoff silently.
- **Study notes:** Validate packing/field sizes against current OpenSBI FW_DYNAMIC docs and per-XLEN boot paths.

### `sources/virtualization-containers/qemu/include/hw/riscv/cps.h`
- **Purpose:** State/config header for a RISC-V Coherent Processing System model.
- **Important symbols/config:** `RISCVCPSState`; `MAX_HARTS`; CM base/size (`GLOBAL_CM_BASE`, `CM_SIZE`); mhartid bit shifts; AIA/APLIC/PLIC/CLINT offsets and sizing constants.
- **Dependencies:** SysBus/QOM, `riscv_cmgcr`, `riscv_cpc`, target RISC-V CPU types.
- **Integration role:** Defines topology and interrupt-map constants used to assemble a clustered CPS machine.
- **Risks:** Hardcoded address/IRQ constants and mhartid encoding must match guest expectations; typo in comment (“Arbitray”) hints low polish risk.
- **Study notes:** Cross-check constants against board memory map docs and implementation wiring of `aplic`/`cpus`.

### `sources/virtualization-containers/qemu/include/hw/riscv/iommu.h`
- **Purpose:** Minimal type declarations for RISC-V IOMMU devices.
- **Important symbols/config:** QOM type names: `riscv-iommu`, `riscv-iommu-pci`, `riscv-iommu-device`, `riscv-iommu-mr`; `FDT_IRQ_TYPE_EDGE_LOW`.
- **Dependencies:** QOM/object system.
- **Integration role:** Shared include for board code that instantiates system or PCI IOMMU variants and FDT IRQ metadata.
- **Risks:** Sparse API surface means behavior assumptions live elsewhere; incorrect IRQ type constant usage can break DT interrupt binding.
- **Study notes:** Follow implementations for MMIO region subtype (`RISCVIOMMUSpace`) and FDT node emission.

### `sources/virtualization-containers/qemu/include/hw/riscv/microchip_pfsoc.h`
- **Purpose:** Full machine/SoC interface for Microchip PolarFire SoC and Icicle Kit machine.
- **Important symbols/config:** `MicrochipPFSoCState`, `MicrochipIcicleKitState`; dual clusters (`e_*`, `u_*`), many integrated peripherals; large MMIO index enum; IRQ assignments; PLIC geometry constants.
- **Dependencies:** Boards, clusters, hart arrays, UART, DMA, DDR/sysreg/ioscb, GEM, SDHCI.
- **Integration role:** Central contract for composing the PolarFire platform topology and interrupt/memory map.
- **Risks:** Very high constant density (device IDs, IRQs, PLIC offsets) increases drift/regression risk when hardware model evolves.
- **Study notes:** Verify enum order/indices are used consistently as memmap keys; audit IRQ numbers against platform spec.

### `sources/virtualization-containers/qemu/include/hw/riscv/numa.h`
- **Purpose:** NUMA helper API for RISC-V machines (socket/hart/memory mapping + FDT emission).
- **Important symbols/config:** `riscv_socket_*` query helpers; FDT writers; NUMA CPU mapping helpers (`riscv_numa_cpu_index_to_props`, possible CPU arch IDs).
- **Dependencies:** `MachineState`, SysBus, `system/numa.h`, CPU topology structs.
- **Integration role:** Bridges QEMU generic NUMA config to RISC-V-specific hart/socket and DT representation.
- **Risks:** Non-contiguous hart IDs or wrong socket memory ranges can produce invalid guest topology/perf behavior.
- **Study notes:** Check behavior for non-NUMA fallback (`socket_count==1`) and invalid socket IDs (`-1` returns).

### `sources/virtualization-containers/qemu/include/hw/riscv/opentitan.h`
- **Purpose:** Board/SoC interface for OpenTitan-compatible Ibex platform.
- **Important symbols/config:** `LowRISCIbexSoCState`, `OpenTitanState`; two SPI hosts enum; device index enum (`IBEX_DEV_*`); IRQ ID enum for UART/timer/SPI host.
- **Dependencies:** Hart array, SiFive PLIC, Ibex UART/timer/SPI host, boards/QOM.
- **Integration role:** Defines compositional state and fixed IDs used by OpenTitan machine init and interrupt routing.
- **Risks:** Partial peripheral list vs full OpenTitan ecosystem can lead to guest DT/driver expectation gaps.
- **Study notes:** Map `IBEX_DEV_*` indices to actual MMIO table in implementation; verify reset vector and flash alias semantics.

### `sources/virtualization-containers/qemu/include/hw/riscv/riscv_hart.h`
- **Purpose:** Core reusable state object for an array of RISC-V harts.
- **Important symbols/config:** `RISCVHartArrayState` fields: hart count/base ID, CPU type, reset vector, RNMI vectors, `RISCVCPU *harts`.
- **Dependencies:** SysBus, target RISC-V CPU definition, QOM.
- **Integration role:** Foundational building block embedded by nearly all RISC-V board SoC structs.
- **Risks:** Ownership/lifetime of dynamic vector pointers (`rnmi_*`) and `harts` array must be consistent across machine reset/unrealize paths.
- **Study notes:** Track how machine code initializes `cpu_type`, hart IDs, and per-hart exception vectors.

### `sources/virtualization-containers/qemu/include/hw/riscv/shakti_c.h`
- **Purpose:** Shakti C-class SoC/machine interface.
- **Important symbols/config:** `ShaktiCSoCState`, `ShaktiCMachineState`; device index enum (`SHAKTI_C_*`); PLIC config constants and hart config `"MS"`.
- **Dependencies:** Hart array, boards, Shakti UART.
- **Integration role:** Provides the fixed topology for this board model (CPU + PLIC + UART + ROM).
- **Risks:** Small model with hardcoded PLIC sizing/IRQ assumptions; guest compatibility depends on exact map fidelity.
- **Study notes:** Confirm `SHAKTI_C_PLIC_NUM_SOURCES` includes source 0 by design (comment indicates it).

### `sources/virtualization-containers/qemu/include/hw/riscv/sifive_cpu.h`
- **Purpose:** Compile-time CPU type aliasing for SiFive E/U cores based on target XLEN.
- **Important symbols/config:** `SIFIVE_E_CPU`, `SIFIVE_U_CPU` map to `E31/U34` on RV32 and `E51/U54` on RV64.
- **Dependencies:** Preprocessor `TARGET_RISCV32/64` and target CPU type macros.
- **Integration role:** Lets board code use generic SiFive CPU aliases without XLEN-specific ifdefs everywhere.
- **Risks:** Wrong build target assumptions can select incompatible CPU models.
- **Study notes:** Check all board code consuming these macros is compiled only for appropriate target variants.

### `sources/virtualization-containers/qemu/include/hw/riscv/sifive_e.h`
- **Purpose:** SiFive E-series SoC/machine definition.
- **Important symbols/config:** `SiFiveESoCState`, `SiFiveEState` (+ `revb` flag); device index enum; IRQ enum; PLIC geometry constants, hart config `"M"`.
- **Dependencies:** Hart arrays, SiFive CPU aliases, GPIO, AON block, boards.
- **Integration role:** Shared configuration contract for sifive_e machine variants and peripheral/interrupt layout.
- **Risks:** Variant-specific interrupt source count note (G000 vs G002/G003) is encoded as one value; may mismatch some firmware expectations.
- **Study notes:** Inspect where `revb` branches alter map/feature behavior and whether DT reflects that.

### `sources/virtualization-containers/qemu/include/hw/riscv/sifive_u.h`
- **Purpose:** SiFive U-series SoC/machine definition with management + compute clusters.
- **Important symbols/config:** `SiFiveUSoCState`, `SiFiveUState`; large device/IRQ enums; clock constants; `MSEL_*` boot mode constants; PLIC geometry.
- **Dependencies:** Boards, clusters, hart arrays, SiFive peripherals (PRCI/OTP/GPIO/SPI/PDMA/PWM), GEM.
- **Integration role:** Core topology/config source for sifive_u machine initialization, boot mode, and interrupt routing.
- **Risks:** Many IRQ IDs and mode constants increase integration fragility; `fdt_size`/`start_in_flash`/`msel` interactions can cause boot-path regressions.
- **Study notes:** Follow how `msel` selects boot mapping and whether CPU type override (`cpu_type`) propagates to both clusters.

### `sources/virtualization-containers/qemu/include/hw/riscv/spike.h`
- **Purpose:** Interface for Spike-compatible machine model.
- **Important symbols/config:** `SPIKE_CPUS_MAX`, `SPIKE_SOCKETS_MAX`; `SpikeState` with per-socket hart arrays; minimal device index enum.
- **Dependencies:** `MachineState`, hart array, SysBus.
- **Integration role:** Lightweight topology wrapper for a Spike-like platform with socketed CPU groups.
- **Risks:** Max limits are compile-time; misconfigured CPU/socket counts may fail late in machine init.
- **Study notes:** Compare how per-socket hart arrays are populated vs virt machine’s socket handling.

### `sources/virtualization-containers/qemu/include/hw/riscv/virt.h`
- **Purpose:** Main interface for the generic `virt` RISC-V machine, including interrupt architecture variants, ACPI, PCIe, and IOMMU toggles.
- **Important symbols/config:** `RISCVVirtState`; `RISCVVirtAIAType`; memmap/IRQ enums; PLIC constants; FDT interrupt-cell width macros; IMSIC sizing compile-time checks; helpers `virt_is_acpi_enabled`, `virt_is_iommu_sys_enabled`, `virt_acpi_setup`.
- **Dependencies:** Boards, hart arrays, SysBus, flash, IMSIC, fw_cfg, PCI host types.
- **Integration role:** Central configuration/state hub for the most featureful RISC-V virtual platform in QEMU.
- **Risks:** High coupling across AIA/PLIC/IMSIC, sockets/CPUs/guest-files sizing, and DT/ACPI generation; compile-time limits guard some but not all runtime misconfigurations.
- **Study notes:** Track how `memmap` and `aia_type` drive device creation paths and FDT node shape.

### `sources/virtualization-containers/qemu/include/hw/riscv/xiangshan_kmh.h`
- **Purpose:** Interface for Xiangshan Kunminghu FPGA-prototype-compatible machine.
- **Important symbols/config:** `XIANGSHAN_KMH_MAX_CPUS`; SoC/machine structs; device index enum with APLIC/IMSIC split M/S; UART IRQ; CLINT timebase; IMSIC/APLIC sizing constants.
- **Dependencies:** Boards and hart array.
- **Integration role:** Defines a newer board’s core topology and interrupt architecture parameters.
- **Risks:** Newer model (copyright 2025) may evolve quickly; fixed IMSIC guest/id constants can diverge from upstream hardware revisions.
- **Study notes:** Validate APLIC/IMSIC constants against implementation and DT bindings, especially guest bits/count.

