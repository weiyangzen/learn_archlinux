# Research: sources/virtualization-containers/qemu/hw/arm/xlnx-versal.c

Source group: `group-036220-1095b2a81d0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/arm/xlnx-versal.c`

- **Purpose**
  - Top-level SoC model for AMD/Xilinx Versal families (`TYPE_XLNX_VERSAL`, `TYPE_XLNX_VERSAL2`): builds CPU clusters, interrupt topology, MMIO map, device tree nodes, storage/network/peripheral wiring, and variant-specific unimplemented regions.
- **Important symbols/configuration**
  - `VersalMap` and static instances `VERSAL_MAP` / `VERSAL2_MAP`: authoritative per-variant address/IRQ/layout data.
  - IRQ descriptor bitfields (`FIELD(VERSAL_IRQ, ...)`) + helpers `OR_IRQ`, `PPU1_IRQ`, `EAM_IRQ`: encode target interrupt controller and optional OR-gate fan-in index.
  - CPU cluster descriptors (`VersalCpuClusterMap`) define CPU model, affinity encoding, per-cluster vs shared GIC, DT exposure, and power-on defaults (`SPO_SECONDARIES`, `SPO_ALL`).
  - `versal_realize_common()` is the assembly pipeline; `versal_realize()` and `versal2_realize()` append variant-specific unimplemented blocks.
  - `VERSION_TO_MAP[]` + `versal_get_version()` dispatch all mapping behavior by class version.
- **Dependencies**
  - QEMU core/QOM/sysbus/memory/FDT APIs.
  - ARM CPU and interrupt stack (`gicv2`, `gicv3`, optional ITS, timer PPIs).
  - Many Xilinx device models: CAN FD, GEM, ZDMA, USB subsystem, OSPI, eFuse, BBRAM, TRNG, RTC, CFU/CFRAME, CRL, PMC IOU SLCR.
- **Integration role**
  - Acts as SoC substrate for Versal machines: exports helper APIs (`versal_get_boot_cpu`, flash/SD/eFuse/bbram attachers, reserved MMIO/IRQ allocators, per-version counts).
  - Encodes hardware/software contract via generated DT nodes (CPU/GIC/timer/UART/CAN/USB/SDHCI/GEM/etc.), including compatibility-preserving GEM DT node ordering.
  - Bridges mixed interrupt routing patterns: split-to-multiple-GIC and OR-combined device IRQ lines.
- **Risks / gaps**
  - Explicitly unimplemented targets: PPU1 and EAM IRQ delivery paths currently return `NULL`; devices mapped to those targets effectively drop IRQs.
  - Several feature stubs only log `LOG_UNIMP` (SD/eMMC select, QSPI/OSPI mux select, SLCR parity behavior).
  - `versal_create_efuse()` intentionally disabled for Versal2 (`TODO for versal2`), so expected functionality may be missing there.
  - RTC model currently does not connect alarm/seconds IRQ outputs despite DT exposing them.
  - Large hardcoded map tables are high-risk for silent drift if RTL/docs change; correctness depends on table fidelity.
- **Study notes**
  - Read this file as: map tables -> IRQ fabric helpers -> device constructors -> realize pipeline.
  - Compare `VERSAL_MAP` vs `VERSAL2_MAP` first; most behavioral differences are data-driven.
  - For IRQ debugging, trace `versal_get_irq()` + `versal_get_gic_irq()` + `versal_get_irq_or_gate_in()` before inspecting individual peripherals.
  - CFU/CFRAME path is a complex subgraph (container + per-cframe links + OR gate); isolate it when validating reconfiguration flows.

## `sources/virtualization-containers/qemu/hw/arm/xlnx-zcu102.c`

- **Purpose**
  - Board-level machine model (`xlnx-zcu102`) wrapping `XlnxZynqMPState` SoC with RAM limits, boot setup, storage media insertion, DT post-processing, and user-facing machine properties.
- **Important symbols/configuration**
  - `struct XlnxZCU102`: machine state with embedded `soc`, `secure`, `virt`, CAN bus links, and `arm_boot_info`.
  - Machine properties: `secure` (TrustZone/EL3 behavior) and `virtualization` (EL2 behavior), exposed via object class property handlers.
  - `zcu102_modify_dtb()`: disables `xlnx,zynqmp-firmware` nodes unless secure mode is on; preserves `method = "hvc"` nodes when virtualization is enabled.
  - `xlnx_zcu102_init()`: validates RAM, realizes SoC, wires CAN links, attaches bbram/efuse backends, auto-plugs SD/SPI/QSPI flash devices, then calls `arm_load_kernel`.
- **Dependencies**
  - Relies on `hw/arm/xlnx-zynqmp` SoC implementation for almost all hardware behavior.
  - Uses QEMU drive legacy APIs (`drive_get*`, `blk_by_legacy_dinfo`) for backend attachment.
  - Depends on board/machine boot framework (`arm_boot_info`, `arm_load_kernel`).
- **Integration role**
  - Provides a concrete runnable platform configuration and default peripheral media model around generic ZynqMP SoC.
  - Converts machine-level CLI/configuration into SoC property links and boot-time DT adjustments.
- **Risks / gaps**
  - Uses `exit(1)` for several configuration failures (RAM overflow, missing SD bus), which is abrupt vs structured error propagation.
  - Hardcoded flash models (`sst25wf080`, `n25q512a11`) and fixed drive index conventions can surprise users with custom images.
  - DT firmware-node filtering logic depends on exact compatible/method strings and may miss variant naming.
- **Study notes**
  - Treat this file as policy/glue; hardware detail is mostly delegated to `xlnx-zynqmp.c`.
  - When debugging boot/firmware visibility, start from `secure`/`virt` flags and `zcu102_modify_dtb()` effects.

## `sources/virtualization-containers/qemu/hw/arm/xlnx-zynqmp.c`

- **Purpose**
  - Device-level ZynqMP SoC emulation: instantiates APUs/RPUs, GIC(s), memory aliases, and major peripherals; maps MMIO/IRQs and realizes runtime topology based on SMP and security/virt flags.
- **Important symbols/configuration**
  - Extensive address/IRQ constants and per-device arrays (`gem_addr`, `uart_addr`, `can_intr`, etc.) are the SoC memory/interrupt map source.
  - `xlnx_zynqmp_get_rpu_number()` computes optional RPU count from `-smp` beyond APU cores.
  - GIC setup:
    - APU uses one GIC (configured as revision 2).
    - Optional RPU path creates separate `rpu_gic` + `TYPE_SPLIT_IRQ` fanout to mirror SPIs to both interrupt controllers.
  - Memory layout handling splits provided DDR into low/high aliases and maps OCM banks.
  - Peripheral bring-up sequence in `xlnx_zynqmp_realize()` includes GEM/UART/CAN/SATA/SDHCI/SPI/QSPI/DP/DPDMA/IPI/RTC/GDMA/ADMA/USB plus helper-created devices (BBRAM/eFuse/APU ctrl/CRF/TTC/unimplemented MMIO).
- **Dependencies**
  - QEMU ARM CPU/GIC/timer APIs and many Xilinx peripheral models.
  - System memory region APIs for aliasing and MMIO mapping.
  - CAN bus links and NIC configuration helpers.
- **Integration role**
  - Core reusable SoC consumed by board machines (not user-creatable directly; `dc->user_creatable = false`).
  - Exposes aliases (`sd-busN`, `spiN`, `qspiN`) so board code can hot-plug cards/flash cleanly.
  - Encodes SMP-dependent behavior (how many CPUs/peripherals are active, boot CPU selection).
- **Risks / gaps**
  - Heavy reliance on hardcoded maps and IRQ indices; maintenance errors can miswire devices silently.
  - Mixed error handling style (`assert`, propagated `Error`, occasional fatal paths) can make failure modes inconsistent.
  - RPU support is conditional and topology-sensitive; split-IRQ fanout adds complexity in interrupt debugging.
  - Some functionality represented as unimplemented MMIO placeholders (e.g., SERDES).
- **Study notes**
  - For comprehension, follow `xlnx_zynqmp_init()` (object graph declaration) then `xlnx_zynqmp_realize()` (actual wiring).
  - Validate CPU/GIC interactions first when investigating boot issues: boot CPU selection, `has_el2/has_el3`, timer PPIs, and GIC region mapping.
  - Peripheral debug is easiest by matching each `*_addr` / `*_intr` table entry to its corresponding realize block.

