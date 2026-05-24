# Research: sources/virtualization-containers/qemu/hw/sparc64/sun4u_iommu.c

Source group: `group-036328-e6bc631d1cbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/hw/sparc64/Kconfig`
- **Purpose**: Build-time feature wiring for SPARC64 machine targets (`SUN4U`, `NIAGARA`).
- **Important symbols/config**:
  - `SUN4U`: enabled by default on `SPARC64`; pulls in PCI/ISA-era platform devices (`PCI_SABRE`, `IDE_CMD646`, `M48T59`, serial/parallel, keyboard, floppy, CHRP NVRAM).
  - `NIAGARA`: enabled by default on `SPARC64`; selects `SUN4V_RTC`, `UNIMP`, `EMPTY_SLOT`.
- **Dependencies**: Kconfig `depends on SPARC64`; mix of `imply` (soft enable) vs `select` (hard enable) affects transitive build composition.
- **Integration role**: Governs which device models compile for `hw/sparc64` and therefore which machine types are usable at runtime.
- **Risks**: Heavy `select` usage can force components even if partially unsuitable; behavior differences between `imply` and `select` can hide missing optional modules.
- **Study notes**: Map these symbols against Meson `CONFIG_*` gates and machine registration to understand final target matrix.

### FILE: `sources/virtualization-containers/qemu/hw/sparc64/meson.build`
- **Purpose**: Source-set registration for SPARC64 hardware objects.
- **Important symbols/config**:
  - Always builds `sparc64.c`.
  - Conditionally builds `niagara.c` with `CONFIG_NIAGARA`.
  - Conditionally builds `sun4u.c` and `sun4u_iommu.c` with `CONFIG_SUN4U`.
- **Dependencies**: Meson `ss.source_set()` + Kconfig-generated `CONFIG_*`.
- **Integration role**: Binds Kconfig decisions to compiled C units and exports arch set via `hw_arch += {'sparc64': sparc64_ss}`.
- **Risks**: Misaligned Kconfig/Meson flags can silently drop machine implementations.
- **Study notes**: Verify generated config headers for `CONFIG_SUN4U`/`CONFIG_NIAGARA` when debugging missing machine types.

### FILE: `sources/virtualization-containers/qemu/hw/sparc64/niagara.c`
- **Purpose**: Defines `-M niagara` (Sun4v/Niagara) machine initialization and memory map.
- **Important symbols/config**:
  - `NiagaraBoardState` memory regions: HV RAM/ROM, NVRAM, MD ROM, PROM, optional virtual disk RAM.
  - Fixed address map constants (`NIAGARA_*_BASE/SIZE`), PROM layout offsets (`Q_OFFSET`, `OBP_OFFSET`).
  - Machine class: `max_cpus = 1`, default CPU `Sun-UltraSparc-T1`, boot order `c`.
- **Dependencies**:
  - CPU common init: `sparc64_cpu_devinit()`.
  - Firmware/image loading: `rom_add_file_fixed()`.
  - Devices: MMIO serial, `sun4v_rtc_init()`, unimplemented IOB placeholder.
  - Optional ramdisk via legacy `DriveInfo`/`BlockBackend`.
- **Integration role**: Minimal Sun4v platform path, separate from sun4u PCI-heavy board; relies on external firmware blobs (`reset.bin`, `q.bin`, `openboot.bin`, etc.).
- **Risks**:
  - Hard failure via `exit(1)` on missing firmware or bad ramdisk.
  - `blk_getlength()` stored in `int` may be a size truncation hazard for large images.
  - Stubbed I/O block (`create_unimplemented_device`) limits device realism.
- **Study notes**: Track expected firmware provenance; compare with qtest bypass logic in `add_rom_or_fail()`.

### FILE: `sources/virtualization-containers/qemu/hw/sparc64/sparc64.c`
- **Purpose**: Shared SPARC64 CPU-side board support: reset vectoring, IVEC IRQ signaling, tick/stick/hstick timer plumbing.
- **Important symbols/config**:
  - `sparc64_cpu_set_ivec_irq()` manipulates `interrupt_index`, `ivec_status`, `ivec_data`.
  - `CPUTimer` lifecycle: `cpu_timer_create/reset`, `cpu_tick_set_count/get_count/set_limit`.
  - Reset behavior (`main_cpu_reset`): first reset jumps to `prom_addr + 0x20`, later resets `+0x40`; seeds `%g1..%g3`.
- **Dependencies**:
  - SPARC CPU/QOM (`object_new`, `qdev_realize`), QEMU virtual clock/timer APIs, reset registration.
  - Tracepoints in `trace-events`.
- **Integration role**: Core utility used by both sun4u and niagara machine init paths via `sparc64_cpu_devinit()`.
- **Risks**:
  - Global static reset counter in reset path impacts semantics across resets.
  - Timer disable/NPT bit handling is subtle and easy to regress.
  - Fixed 100MHz timer frequencies are hardcoded.
- **Study notes**: Correlate timer register semantics with SPARC architecture docs and trace output for validation.

### FILE: `sources/virtualization-containers/qemu/hw/sparc64/sun4u.c`
- **Purpose**: Main Sun4u/Sun4v “PC-like” platform assembly (CPU, RAM, PROM, IOMMU, Sabre PCI host, EBUS/ISA bridge, fw_cfg, boot artifacts).
- **Important symbols/config**:
  - Boot/load constants: `KERNEL_LOAD_ADDR`, `PROM_*`, `FW_CFG_*`, `BIOS_CFG_IOPORT`.
  - Device models/types in-file: `TYPE_EBUS`, `TYPE_OPENPROM`, `TYPE_SUN4U_MEMORY`, `TYPE_SUN4U_POWER`.
  - Machine classes:
    - `sun4u`: default machine, CPU `TI-UltraSparc-IIi`, default NIC `sunhme`.
    - `sun4v`: CPU `Sun-UltraSparc-T1`.
    - both currently `max_cpus = 1`.
  - Compatibility props enforce virtio modern/IOMMU behavior.
- **Dependencies**:
  - Broad subsystem use: PCI/Sabre, ISA serial/parallel/kbd/fdc, M48T59 NVRAM, fw_cfg, loader/ELF, network defaults.
  - Uses `sparc64_cpu_devinit()` and `TYPE_SUN4U_IOMMU`.
- **Integration role**: Central board orchestration for classic SPARC64 emulation path, including firmware boot path hints (`FWPathProvider`).
- **Risks**:
  - Frequent fatal exits on boot artifact load errors.
  - Complex interrupt and PCI slot reservation topology is fragile.
  - Several legacy assumptions (single CPU, specific OpenBIOS/NVRAM conventions, default display depth).
- **Study notes**: Read `sun4uv_init()` top-to-bottom as the authoritative board graph; then map fw_cfg fields to guest firmware/kernel expectations.

### FILE: `sources/virtualization-containers/qemu/hw/sparc64/sun4u_iommu.c`
- **Purpose**: Emulates sun4u IOMMU translation and control registers.
- **Important symbols/config**:
  - Control bits: `IOMMU_CTRL_MMU_EN`, `IOMMU_CTRL_TBW_SIZE`, TSB size shift.
  - TTE decode: valid/write/page-size bits and physical masks for 8K/64K.
  - Register map handlers (`iommu_mem_read/write`) for CTRL/BASE/FLUSH.
  - Translation entrypoint: `sun4u_translate_iommu()`.
- **Dependencies**:
  - QEMU IOMMU memory region framework (`memory_region_init_iommu`, `IOMMUMemoryRegionClass.translate`).
  - System address space reads (`address_space_ldq_be`) for TTE fetch.
- **Integration role**: Supplies DMA address translation for sun4u board devices via dedicated IOMMU address space.
- **Risks**:
  - Unsupported TSB configs return no-permission translation (functional drop).
  - Flush register is effectively a no-op model.
  - Unimplemented register accesses only log warnings, which may mask guest incompatibilities.
- **Study notes**: Validate with tracing when enabling guest DMA-heavy devices; compare guest-programmed TSB parameters to implemented switch cases.

### FILE: `sources/virtualization-containers/qemu/hw/sparc64/trace-events`
- **Purpose**: Tracepoint declarations for SPARC64 board, IOMMU, and timer/IRQ flows.
- **Important symbols/config**:
  - EBUS IRQ forwarding trace.
  - IOMMU MMIO read/write + translation traces.
  - CPU IVEC and tick/stick/hstick state transitions and timer programming traces.
- **Dependencies**: QEMU tracing backend generation; consumed by `trace.h` and `trace_*` calls in C files.
- **Integration role**: Primary observability surface for runtime behavior and regression triage.
- **Risks**: No tracepoints for some failure branches (e.g., direct `exit(1)` paths), limiting postmortem visibility.
- **Study notes**: Enable these events first when debugging boot/IRQ/timer/IOMMU anomalies.

### FILE: `sources/virtualization-containers/qemu/hw/sparc64/trace.h`
- **Purpose**: Local trace include shim for generated SPARC64 trace header.
- **Important symbols/config**: `#include "trace/trace-hw_sparc64.h"`.
- **Dependencies**: Build-generated trace header from `trace-events`.
- **Integration role**: Connects instrumentation declarations to implementation units.
- **Risks**: Build/gen mismatch breaks all `trace_*` calls at compile time.
- **Study notes**: If trace symbols fail, inspect trace generation step and target naming (`hw_sparc64`).

