# Research: sources/virtualization-containers/qemu/include/hw/sparc/sun4m_iommu.h

Source group: `group-036422-d9cb3e298eff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/sparc/sparc32_dma.h`

- **Purpose**: Declares SPARC32 DMA-related QOM/SysBus device state types and DMA memory helper APIs used by ESP SCSI DMA and LANCE Ethernet DMA paths.
- **Important symbols/configuration**:
  - `DMA_REGS` (`4`) and `DMADeviceState::dmaregs[DMA_REGS]` define a small register bank.
  - QOM type names: `sparc32-dma-device`, `sparc32-espdma`, `sparc32-ledma`, `sparc32-dma`.
  - `DMADeviceState` carries shared DMA plumbing: `iomem`, `irq`, `iommu` pointer, `gpio[2]`.
  - `ESPDMADeviceState` embeds `SysBusESPState`; `LEDMADeviceState` embeds `SysBusPCNetState`.
  - `SPARC32DMAState` aggregates top-level DMA memory regions (`dmamem`, `ledma_alias`) and both child DMA devices.
  - Exported data-move hooks (`ledma_memory_read/write`, `espdma_memory_read/write`) are implemented in `sparc32_dma.c`.
- **Dependencies**:
  - Core bus/object: `hw/core/sysbus.h`, `qom/object.h`.
  - Device-specific children: `hw/scsi/esp.h`, `hw/net/lance.h`.
- **Integration role**:
  - Acts as the interface contract between SPARC machine wiring and DMA-capable child controllers (ESP and LANCE).
  - Top-level `SPARC32DMAState` suggests a composite device exposing shared DMA address space plus per-device frontends.
- **Risks / attention points**:
  - `void *iommu` is weakly typed; misuse/casting bugs are possible at call sites.
  - Endianness/byte-swap behavior (`do_bswap`) is delegated to helpers; correctness depends on matching guest/device expectations.
  - Shared base struct with child embedding requires strict QOM init/order discipline.
- **Study notes**:
  - Next file to inspect: `hw/sparc/sparc32_dma.c` for register semantics, IRQ/GPIO behavior, and exact IOMMU interaction.

## `sources/virtualization-containers/qemu/include/hw/sparc/sparc64.h`

- **Purpose**: Minimal public interface for SPARC64 CPU device initialization and interrupt-vector IRQ injection.
- **Important symbols/configuration**:
  - `IVEC_MAX` (`0x40`) indicates vector space bound used by SPARC64 interrupt-vector handling.
  - `sparc64_cpu_devinit(const char *cpu_type, uint64_t prom_addr)` constructs/initializes CPU with PROM address context.
  - `sparc64_cpu_set_ivec_irq(void *opaque, int irq, int level)` provides IRQ level update entrypoint.
- **Dependencies**:
  - `target/sparc/cpu-qom.h` for `SPARCCPU` type/QOM CPU definitions.
- **Integration role**:
  - Used by machine init code to create SPARC64 CPUs and bind interrupt delivery callbacks.
- **Risks / attention points**:
  - `void *opaque` in IRQ setter hides concrete type; interface safety relies on caller discipline.
  - `IVEC_MAX` usage must align with controller code to avoid out-of-range IRQ vector mapping.
- **Study notes**:
  - Follow implementations/callers of both functions in SPARC64 machine files to map boot flow and IRQ fan-in.

## `sources/virtualization-containers/qemu/include/hw/sparc/sun4m_iommu.h`

- **Purpose**: Declares Sun4m IOMMU device state and type identifiers for QEMU SysBus/QOM integration.
- **Important symbols/configuration**:
  - `IOMMU_NREGS` = `(4 * 4096 / 4)` (4096 regs) indicates a large emulated register/TLB-related storage area.
  - `IOMMUState` fields include:
    - Translation-facing pieces: `AddressSpace iommu_as`, `IOMMUMemoryRegion iommu`.
    - MMIO/register state: `MemoryRegion iomem`, `uint32_t regs[]`.
    - Platform state: `hwaddr iostart`, `qemu_irq irq`, `uint32_t version`.
  - Type macros: `TYPE_SUN4M_IOMMU`, `TYPE_SUN4M_IOMMU_MEMORY_REGION`, instance checker.
- **Dependencies**:
  - `hw/core/sysbus.h`, `qom/object.h`.
- **Integration role**:
  - Provides DMA address translation domain and MMIO control surface for Sun4m platform devices.
  - Exposes interrupt line and versioning, likely for fault/status signaling and model differentiation.
- **Risks / attention points**:
  - Large raw `regs[]` array may hide sparse/aliased semantics; indexing bugs can be subtle.
  - `iostart` and translation setup are critical; misconfiguration can break DMA isolation/guest I/O.
- **Study notes**:
  - Inspect corresponding `.c` for register map, fault behavior, and how `iommu_as` is attached to downstream DMA masters.

## `sources/virtualization-containers/qemu/include/hw/sparc/sun4u_iommu.h`

- **Purpose**: Declares Sun4u IOMMU device state/type contract; similar role to Sun4m but with different register model.
- **Important symbols/configuration**:
  - `IOMMU_NREGS` (`3`) with `uint64_t regs[IOMMU_NREGS]` implies a compact 64-bit register set.
  - `IOMMUState` includes `iommu_as`, `iommu`, and `iomem` (no explicit IRQ/version/iostart fields here).
  - Type macros: `TYPE_SUN4U_IOMMU`, `TYPE_SUN4U_IOMMU_MEMORY_REGION`, instance checker.
- **Dependencies**:
  - `hw/core/sysbus.h`, `qom/object.h`.
- **Integration role**:
  - Supplies Sun4u DMA translation/memory-region endpoint with a narrower control register interface than Sun4m.
- **Risks / attention points**:
  - Same struct name `IOMMUState` as Sun4m header; include/macro hygiene is essential to avoid type ambiguity across translation units.
  - 64-bit regs imply strict handling of guest endianness and MMIO access widths in implementation.
- **Study notes**:
  - Compare Sun4u implementation against Sun4m to identify architectural differences in mapping, fault handling, and machine wiring.

