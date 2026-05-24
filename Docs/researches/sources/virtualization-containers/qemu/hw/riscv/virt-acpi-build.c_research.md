# Research: sources/virtualization-containers/qemu/hw/riscv/virt-acpi-build.c

Source group: `group-036313-c310a2bd0033`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/riscv/riscv_hart.c`
- **Purpose**: Generic container device for a homogeneous array of RISC-V harts (`TYPE_RISCV_HART_ARRAY`), including per-hart creation, reset wiring, and selected per-hart properties.
- **Important symbols/config**:
  - `riscv_harts_props`: `num-harts`, `hartid-base`, `cpu-type`, `resetvec`, RNMI vector arrays.
  - `riscv_hart_realize()`: initializes each `RISCVCPU`, sets `mhartid`, optional RNMI vectors, registers reset callback, realizes device.
  - qtest-only CSR command path: `csr_qtest_callback()` → `csr_call()` for `get_csr`/`set_csr`.
- **Dependencies**: QOM/qdev (`object_initialize_child`, properties), RISC-V CPU internals (`riscv_csrr`, `riscv_csrrw`), reset framework, qtest command channel.
- **Integration role**: Reused by multiple boards/SoCs (`virt`, `sifive_*`, `spike`, etc.) as the CPU cluster primitive.
- **Risks**:
  - `g_assert()` in qtest CSR path can abort process on malformed input/internal failures.
  - RNMI vector arrays silently partial-apply by hart index; mismatch counts can be easy to misconfigure.
  - `warn_report_once` may hide repeated configuration mistakes after first warning.
- **Study notes**: This file is the CPU-array “building block”; board files mostly configure its properties and wire interrupt/timer fabric around it.

## `sources/virtualization-containers/qemu/hw/riscv/shakti_c.c`
- **Purpose**: Machine + SoC model for Shakti C-class board (`TYPE_RISCV_SHAKTI_MACHINE`, `TYPE_RISCV_SHAKTI_SOC`).
- **Important symbols/config**:
  - `shakti_c_memmap[]`: authoritative MMIO/RAM/ROM layout.
  - `shakti_c_machine_state_init()`: realizes SoC, maps RAM, optional firmware load, installs ROM reset vector.
  - `shakti_c_soc_state_realize()`: realizes hart array, creates PLIC + ACLINT SWI/MTIMER, maps UART and ROM.
- **Dependencies**: `riscv_hart`, SiFive PLIC helper, ACLINT helpers, RISC-V boot helpers, serial backend (`serial_hd(0)`).
- **Integration role**: A fixed, SDK-compatible board target with one hart and fixed CPU type (`TYPE_RISCV_CPU_SHAKTI_C`).
- **Risks**:
  - `dc->user_creatable = false` is required because realize path consumes global serial backend and internal CPU creation assumptions.
  - CPU type is hardcoded in instance init, not CLI-overridable yet.
  - Several memmap entries (GPIO/I2C) are defined but not realized here; guest-visible fidelity may be partial.
- **Study notes**: Good minimal example of board split into machine-level boot orchestration and SoC-level device wiring.

## `sources/virtualization-containers/qemu/hw/riscv/sifive_e.c`
- **Purpose**: SiFive Freedom E-compatible board and SoC emulation.
- **Important symbols/config**:
  - `sifive_e_memmap[]`: full peripheral map including MROM, CLINT, PLIC, UARTs, XIP, DTIM.
  - `sifive_e_machine_init()`: enforces exact RAM size (`DTIM` size), sets reset vector blob (`revb`-dependent), optional kernel load.
  - `sifive_e_soc_realize()`: realizes hart array, PLIC/ACLINT/PRCI/AON/GPIO/UART, connects GPIO/AON IRQs, creates placeholders for unimplemented devices.
  - `revb` machine property toggles alternate reset jump target.
- **Dependencies**: hart array, ACLINT/PLIC, PRCI/AON/GPIO/UART devices, ROM/blob loader, boot helpers.
- **Integration role**: Single-hart microcontroller-style board with strict memory model and partial peripheral emulation.
- **Risks**:
  - Hard fail if RAM size differs from default.
  - Many peripherals are `create_unimplemented_device()`, so software probing those blocks may see stubs.
  - `serial_hds` usage makes SoC non-reentrant (`user_creatable = false`).
- **Study notes**: Shows a common QEMU pattern: real critical blocks + explicit unimplemented placeholders for address-map compatibility.

## `sources/virtualization-containers/qemu/hw/riscv/sifive_u.c`
- **Purpose**: SiFive Freedom U-compatible machine with rich SoC (multi-hart, PCI-like peripherals, SPI flash/SD, dynamic FDT).
- **Important symbols/config**:
  - `sifive_u_memmap[]`: broad FU540-style map (CLINT/PLIC/PRCI/UART/SPI/GPIO/OTP/GEM/PDMA/L2LIM/DRAM/flash).
  - `create_fdt()`: large dynamic DT generator, including clocks, CPUs, interrupt topology, DMA/cache/SPI/GEM/PWM/UART aliases/chosen.
  - Machine props: `start-in-flash`, `msel`, `serial`; affect boot source and OTP serial.
  - `sifive_u_machine_init()`: SoC init, RAM/flash map, DTB load or synthesize, firmware/kernel/fdt/reset vec flow, SPI flash + SD attachment.
  - `sifive_u_soc_realize()`: dual-cluster CPU realization (E management + U compute), PLIC/MMIO devices/IRQ wiring.
- **Dependencies**: Device-tree APIs, boot helpers, ACLINT/PLIC, SPI/SD stack, Cadence GEM, PRCI/OTP/GPIO/PDMA/PWM.
- **Integration role**: Feature-rich reference board combining realistic boot-source behavior and many platform devices.
- **Risks**:
  - Boot behavior precedence (`start_in_flash` overrides `msel`) can surprise users.
  - Several `sysbus_realize(..., errp)` calls are unchecked (continue after failure risk in some paths).
  - L2-LIM behavior is intentionally over-permissive vs hardware way-enable semantics.
- **Study notes**: Central file for understanding RISC-V board-level DT composition and QEMU boot handoff patterns with mixed firmware/kernel cases.

## `sources/virtualization-containers/qemu/hw/riscv/spike.c`
- **Purpose**: Spike-compatible board model with HTIF + CLINT and optional NUMA/socket topology.
- **Important symbols/config**:
  - `spike_memmap[]`: minimal map (MROM, HTIF, CLINT, DRAM).
  - `create_fdt()`: per-socket CPU/cluster/memory/CLINT nodes; `stdout-path` via `/htif`.
  - `spike_board_init()`: validates socket/hartid continuity, realizes per-socket hart arrays and ACLINT, loads firmware/kernel/FDT, installs reset vector, initializes HTIF.
  - ELF probing (`spike_test_elf_image`) decides whether HTIF custom base in DT should be used.
- **Dependencies**: NUMA helpers (`riscv_socket_*`), ACLINT, HTIF, boot helpers, FDT builder.
- **Integration role**: Lightweight board for Spike-style software stacks and compliance/test environments.
- **Risks**:
  - Many fatal `exit()` paths on topology/config issues.
  - HTIF symbol/base behavior depends on ELF detection; non-ELF payloads need correct DT handling.
- **Study notes**: Useful for studying multi-socket RISC-V initialization without PCI/virtio complexity.

## `sources/virtualization-containers/qemu/hw/riscv/trace-events`
- **Purpose**: Tracepoint declarations for RISC-V IOMMU subsystem (`riscv-iommu.c`).
- **Important symbols/config**:
  - Events cover attach/fault/PRI/ATS translation, MSI/IRQ notification, reset hooks, and HPM counter behavior.
- **Dependencies**: QEMU tracing infrastructure (`trace-events` generator) and `trace/trace-hw_riscv.h`.
- **Integration role**: Debug/observability surface for IOMMU runtime behavior and interrupt/translation flows.
- **Risks**:
  - High-frequency paths (`dma`, counters) can generate heavy trace volume and perturb performance when enabled.
- **Study notes**: Start here when diagnosing IOMMU mapping/fault handling before stepping into implementation.

## `sources/virtualization-containers/qemu/hw/riscv/trace.h`
- **Purpose**: Local trace include shim.
- **Important symbols/config**: Includes generated header `trace/trace-hw_riscv.h`.
- **Dependencies**: Build-time trace code generation from `trace-events`.
- **Integration role**: Standard per-subdir pattern so C files can include one stable header.
- **Risks**: None beyond normal trace-generation dependency.
- **Study notes**: No logic; only wiring.

## `sources/virtualization-containers/qemu/hw/riscv/virt-acpi-build.c`
- **Purpose**: ACPI table generation and runtime update path for RISC-V `virt` machine.
- **Important symbols/config**:
  - Build pipeline: `virt_acpi_build()` emits DSDT, FADT, MADT, RHCT, optional RIMT, SPCR, MCFG, optional SRAT/SLIT, XSDT, RSDP.
  - `riscv_acpi_madt_add_rintc()` encodes per-hart RINTC, including AIA-dependent external interrupt IDs and optional IMSIC base/size.
  - `build_rhct()` exports ISA, optional CMO, optional MMU-mode metadata, and per-hart references.
  - `build_rimt()` maps PCI root-complex IDs to IOMMU node metadata.
  - Runtime blob patching: `virt_acpi_build_update()` + `acpi_ram_update()`, migration state via `vmstate_virt_acpi_build`.
- **Dependencies**: ACPI AML/table builders, virt machine memmap/layout, NUMA and CPU arch-id APIs, KVM timebase query, fw_cfg ACPI hooks, virtio/pci ACPI helpers.
- **Integration role**: Core ACPI producer enabling RISC-V guests to boot with ACPI instead of DT.
- **Risks**:
  - Table-size migration sensitivity; warns if blob exceeds half of fixed allocation.
  - ACPI content branches heavily on AIA mode/socket count/IOMMU; easy to regress cross-config compatibility.
  - `build_rimt_id_mapping()` writes `source_id_base` into “Destination Device ID Base” field despite a `dest_id_base` parameter; worth auditing for spec/implementation mismatch.
- **Study notes**: Read alongside `virt.c` to map machine properties (`aia`, `iommu-sys`, NUMA) to ACPI outputs.

## `sources/virtualization-containers/qemu/hw/riscv/virt.c`
- **Purpose**: Main RISC-V `virt` board implementation (device topology, interrupt fabric, DT generation/finalization, boot orchestration, ACPI/IOMMU integration, hotplug behavior).
- **Important symbols/config**:
  - `virt_memmap[]`: authoritative platform memory map.
  - Interrupt-controller paths:
    - Legacy PLIC (`virt_create_plic`), or AIA (`virt_create_aia`) with APLIC/IMSIC and optional KVM AIA integration.
    - ACLINT vs CLINT behavior gated by accel/mode (`virt_aclint_allowed`, `have_aclint`).
  - DT creation split:
    - `create_fdt()` creates base tree + static nodes.
    - `finalize_fdt()` adds socket-aware CPUs/memory/interrupt topology, virtio/PCIe/reset/UART/RTC and optional IOMMU nodes.
  - Boot sequence in notifier `virt_machine_done()` (firmware/kernel/fdt/reset vector, KVM direct-kernel path, SMBIOS, ACPI).
  - Machine properties: `aclint`, `aia`, `aia-guests`, `acpi`, `iommu-sys`; plus hotplug callbacks that mutate DT and IOMMU mode.
- **Dependencies**: Broad cross-subsystem coupling (RISC-V CPU/boot/NUMA, interrupt controllers, PCIe GPEX, virtio, fw_cfg, ACPI, SMBIOS, flash, KVM/TCG, platform bus, IOMMU devices).
- **Integration role**: Primary general-purpose RISC-V virtualization board in QEMU; many other components target its contracts.
- **Risks**:
  - High configuration matrix (TCG/KVM, PLIC/AIA variants, socket count, ACPI/DT, IOMMU modes) increases regression surface.
  - Some behaviors are mode-coupled and surprising (e.g., KVM forbids machine-mode firmware; hotplugging certain devices forces `iommu_sys` off).
  - FDT/ACPI must stay aligned with realized hardware; drift causes guest boot/runtime failures.
- **Study notes**: Use as the central map; follow call chain `virt_machine_init()` → device creation, then `virt_machine_done()` for final boot artifacts.

## `sources/virtualization-containers/qemu/hw/riscv/xiangshan_kmh.c`
- **Purpose**: Board + SoC emulation for Xiangshan Kunminghu FPGA platform.
- **Important symbols/config**:
  - `xiangshan_kmh_memmap[]`: ROM/UART/CLINT/APLIC/IMSIC/DRAM layout.
  - `xiangshan_kmh_create_aia()`: creates per-hart M/S IMSIC and M/S APLIC in MSI mode.
  - `xiangshan_kmh_soc_realize()`: realizes hart array, AIA, UART, ACLINT, ROM.
  - `xiangshan_kmh_machine_init()`: realizes SoC, maps RAM, sets ROM reset vector, optionally loads firmware.
- **Dependencies**: hart array, ACLINT/APLIC/IMSIC helpers, serial-mm, boot helpers.
- **Integration role**: New specialized board target with fixed CPU type (`TYPE_RISCV_CPU_XIANGSHAN_KMH`) and firmware-centric DT expectation.
- **Risks**:
  - Comment indicates DTB expected inside firmware; missing/incompatible firmware can break boot.
  - AIA setup uses constant `XIANGSHAN_KMH_IMSIC_GUEST_BITS` in guest count expression (`1 + ...`); naming suggests bit-count, so semantics should be verified.
- **Study notes**: Compact example of a modern AIA-first board without PCI/virtio complexity.

