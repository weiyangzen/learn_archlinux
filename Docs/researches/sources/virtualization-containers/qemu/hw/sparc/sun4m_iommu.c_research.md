# Research: sources/virtualization-containers/qemu/hw/sparc/sun4m_iommu.c

Source group: `group-036327-585eae423591`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/sparc/Kconfig`
- **Purpose**: Declares SPARC machine-feature configs used by QEMU build logic for 32-bit SPARC targets.
- **Important symbols/config**
  - `SUN4M`: enabled by default on `SPARC && !SPARC64`; pulls in many classic Sun4m devices (`CS4231`, `ECCMEMCTL`, `ESCC`, `ESP`, `SLAVIO`, `LANCE`, etc.) and implies framebuffers (`TCX`, `CG3`).
  - `LEON3`: enabled by default on `SPARC && !SPARC64`; selects `GRLIB`.
  - `GRLIB` and `SLAVIO` both select `PTIMER`.
- **Dependencies**: Kconfig-level dependency graph controls which device modules are compiled/available.
- **Integration role**: Feeds Meson/compile-time feature flags (`CONFIG_LEON3`, `CONFIG_SUN4M`) used in `hw/sparc/meson.build`.
- **Risks**: `default y` can unintentionally include broad device sets; symbol coupling (`select`) can hide transitive enablement.
- **Study notes**: Track `depends on`, `imply`, `select` semantics separately; they affect behavior differently.

---

### `sources/virtualization-containers/qemu/hw/sparc/leon3.c`
- **Purpose**: Implements the `leon3_generic` machine: CPU bring-up, reset path, memory map, GRLIB bus/peripherals, firmware/kernel loading.
- **Important symbols/config**
  - Memory/layout constants: `LEON3_PROM_OFFSET=0`, `LEON3_RAM_OFFSET=0x40000000`, MMIO offsets for UART/IRQMP/TIMER/APB/AHB PnP.
  - `ResetData`: tracks per-CPU reset metadata and entry PC.
  - Boot helpers: `write_bootloader()` + `gen_store_u32()` synthesize SPARC boot stub when kernel is loaded without BIOS.
  - IRQ flow: `leon3_set_pil_in`, `leon3_irq_ack`, `leon3_irq_manager`; integrates IRQMP ack + cache-control side effects.
  - Machine registration: `DEFINE_MACHINE("leon3_generic", ...)`.
- **Dependencies**: SPARC CPU core, QOM/qdev/sysbus, GRLIB devices (`irqmp`, `gptimer`, `apb_uart`, PnP), loader APIs (`load_elf`, `load_uimage`, BIOS file lookup), reset/qtest subsystems.
- **Integration role**: Full platform composition root for LEON3 emulation, including SMP startup GPIO wiring and peripheral discovery tables (AHB/APB PnP entries).
- **Risks**
  - Hardcoded boot MMIO init values/addresses in emitted boot stub can drift from device models.
  - Uses `exit(1)` on many failures (abrupt termination vs recoverable errors).
  - RAM capped at 1 GiB; mismatch with user expectations if undocumented externally.
- **Study notes**: Follow `leon3_generic_hw_init()` top-to-bottom as canonical bring-up sequence; watch tracepoints for IRQ/cache events.

---

### `sources/virtualization-containers/qemu/hw/sparc/meson.build`
- **Purpose**: Build wiring for SPARC hardware source set.
- **Important symbols/config**
  - Adds `leon3.c` when `CONFIG_LEON3`.
  - Adds `sun4m.c` and `sun4m_iommu.c` when `CONFIG_SUN4M`.
  - Registers set under `hw_arch += {'sparc': sparc_ss}`.
- **Dependencies**: Consumes Kconfig-generated config symbols.
- **Integration role**: Bridge between feature configuration and compiled machine/device objects.
- **Risks**: Misaligned config symbol names or missing source entries silently drop machine support.
- **Study notes**: Validate Kconfig↔Meson symbol parity first when machine files appear “missing” at runtime.

---

### `sources/virtualization-containers/qemu/hw/sparc/sun4m.c`
- **Purpose**: Main platform implementation for Sun4m-family machines (SS-5/10/20, LX, Voyager, etc.), including board-specific address maps and shared device graph construction.
- **Important symbols/config**
  - Boot/load constants: `KERNEL_LOAD_ADDR`, `INITRD_LOAD_ADDR`, `PROM_FILENAME`, `CFG_ADDR` for fw_cfg MMIO.
  - `sun4m_hwdef`: per-board hardware map/version table (IOMMU/ECC versions, MMIO bases, max RAM, machine IDs).
  - Custom/aux devices: `macio_idreg`, `tcx_afx`, `openprom`, `memory` (RAM frontend).
  - Core init functions: `sun4m_hw_init`, `sun4m_load_kernel`, `slavio_*` initializers, `sparc32_dma_init`, `iommu_init`.
  - Type registration: board machine types (`SS-5`, `SS-10`, etc.) + abstract `sun4m-common`.
- **Dependencies**: Broad cross-subsystem dependencies (CPU, sysbus/qdev, Slavio devices, IOMMU, DMA, ESP SCSI, LANCE NIC, ESCC serial, NVRAM/RTC, fw_cfg, graphics TCX/CG3, reset/powerdown, loaders).
- **Integration role**: Central orchestrator for Sun4m machine topology; translates machine class data (`hwdef`) into concrete instantiated/wired devices and firmware data exposure.
- **Risks**
  - Large monolithic init path: easy to introduce ordering regressions.
  - Many board variants with subtle address/version differences; copy-paste drift risk.
  - Several unimplemented devices are stubbed; guest behavior may differ from real hardware.
  - Strict display/depth constraints trigger hard failures for unsupported modes.
- **Study notes**: Understand in layers: generic init flow, then per-board `hwdef` overrides; `fw_cfg` population is key for guest boot contracts.

---

### `sources/virtualization-containers/qemu/hw/sparc/sun4m_iommu.c`
- **Purpose**: Emulates Sun4m IOMMU registers and DMA address translation via IOPTE page tables.
- **Important symbols/config**
  - Register definitions/masks (`IOMMU_CTRL`, `IOMMU_BASE`, `IOMMU_AFSR/AFAR`, `IOMMU_SBCFG*`, etc.).
  - Translation logic: `iommu_page_get_flags()`, `iommu_translate_pa()`, `sun4m_translate_iommu()`.
  - Fault path: `iommu_bad_addr()` sets AFSR/AFAR and raises IRQ.
  - Device lifecycle: `iommu_reset`, `iommu_realize`, VM migration state (`vmstate_iommu`).
  - MemoryRegion class: `TYPE_SUN4M_IOMMU_MEMORY_REGION` with custom `translate`.
- **Dependencies**: QOM/sysbus device model, address-space APIs, IOMMU framework, migration, IRQ signaling, tracing.
- **Integration role**: Provides DMA translation/fault behavior for Sun4m devices; consumed by platform init in `sun4m.c`.
- **Risks**
  - Commented TODO for SBus probing fault behavior indicates partial hardware fidelity.
  - Correctness depends on guest-managed IOPTE tables in RAM; debugging requires visibility into both regs and memory tables.
  - IRQ clear behavior tied to AFSR/AFAR reads/writes; guest-driver assumptions must match.
- **Study notes**: Trace `IOMMU_CTRL_RNGE` handling to understand effective IOVA window; follow read/write side effects on error registers.

---

### `sources/virtualization-containers/qemu/hw/sparc/trace-events`
- **Purpose**: Defines SPARC tracepoints compiled into QEMU tracing backends.
- **Important symbols/config**
  - Sun4m IRQ raise/lower events.
  - Sun4m IOMMU register access, range updates, page translation, bad address events.
  - LEON3 IRQ set/reset and cache freeze interrupt-helper events.
- **Dependencies**: Consumed by QEMU trace codegen; exposed via `trace.h`.
- **Integration role**: Primary observability hooks for interrupt and IOMMU debugging in these machine models.
- **Risks**: Limited coverage for some init paths; absence of tracepoints can obscure boot-order bugs.
- **Study notes**: Enable these events first when diagnosing guest boot hangs or DMA faults on SPARC targets.

---

### `sources/virtualization-containers/qemu/hw/sparc/trace.h`
- **Purpose**: Local include shim to generated trace header for this directory.
- **Important symbols/config**: `#include "trace/trace-hw_sparc.h"`.
- **Dependencies**: Build-time trace generation pipeline.
- **Integration role**: Lets C files call `trace_*` functions without direct generated-path coupling in each file.
- **Risks**: Build/config mismatch in trace generation breaks all trace calls in this subtree.
- **Study notes**: Minimal file; main value is confirming trace namespace (`hw_sparc`).

