# Research: sources/virtualization-containers/qemu/include/hw/m68k/q800-glue.h

Source group: `group-036396-b6fd661819c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/m68k/mcf.h`

- **Purpose**: Shared ColdFire (`m68k`) device interface header exposing UART/interrupt-controller constructors and UART MMIO handlers.
- **Important symbols/config**:
  - `mcf_uart_read` / `mcf_uart_write`: MMIO access callbacks (`hwaddr`, size-aware).
  - `mcf_uart_create`, `mcf_uart_create_mmap`: UART device creation, one variant also maps at `base`.
  - `mcf_intc_init`: initializes ColdFire interrupt controller with `sysmem`, `base`, and CPU binding.
  - `TYPE_MCF5206_MBAR`: QOM type name for MCF5206 MBAR device.
- **Dependencies**:
  - `exec/hwaddr.h` for address types.
  - `target/m68k/cpu-qom.h` for `M68kCPU`.
  - Forward coupling to QEMU core types (`DeviceState`, `qemu_irq`, `MemoryRegion`, `Chardev`).
- **Integration role**: Contract layer between ColdFire board init code and specific device implementations (`mcf_uart.c`, `mcf_intc.c`, `mcf5206.c`).
- **Risks**:
  - Tight ABI coupling: signature/type changes break multiple device/board files.
  - Address/size misuse in MMIO handlers can cause subtle emulation bugs.
  - Type string drift (`TYPE_MCF5206_MBAR`) can break QOM object creation.
- **Study notes**:
  - Follow callers of `mcf_intc_init` and `mcf_uart_create_mmap` to map actual memory layout and IRQ wiring.
  - Check how `size` is validated in UART handlers (8/16/32-bit behavior).

## `sources/virtualization-containers/qemu/include/hw/m68k/mcf_fec.h`

- **Purpose**: Minimal public definition for ColdFire FEC (Fast Ethernet Controller) QOM device.
- **Important symbols/config**:
  - `TYPE_MCF_FEC_NET` = `"mcf-fec"` QOM type identifier.
  - `OBJECT_DECLARE_SIMPLE_TYPE(mcf_fec_state, MCF_FEC_NET)` declares cast/check helpers.
  - `FEC_NUM_IRQ` = `13` (IRQ line count constant for this device model).
- **Dependencies**:
  - `qom/object.h` for QOM macros/type declaration.
- **Integration role**: Gives board/device code a stable type name and struct-forwarding macro without exposing implementation internals.
- **Risks**:
  - `FEC_NUM_IRQ` mismatch versus implementation or board routing can break interrupt mapping.
  - Type-name mismatch prevents object instantiation.
- **Study notes**:
  - Verify where `FEC_NUM_IRQ` is consumed (array sizing, IRQ registration, DT-like setup).
  - Inspect corresponding source for actual IRQ semantics (13 lines likely include TX/RX/error subinterrupts).

## `sources/virtualization-containers/qemu/include/hw/m68k/next-cube.h`

- **Purpose**: Shared constants/enums for NeXT Cube machine emulation, mainly DMA channels and IRQ numbering.
- **Important symbols/config**:
  - Device type strings: `TYPE_NEXTFB`, `TYPE_NEXTKBD`.
  - `enum next_dma_chan`: channel IDs (`FD`, Ethernet RX/TX, `SCSI`, `SCC`, `SND`).
  - DMA status/control bit masks: `DMA_ENABLE`, `DMA_SUPDATE`, `DMA_COMPLETE`, plus command bits like `DMA_SETENABLE`, `DMA_DEV2M`, `DMA_RESET`.
  - `enum next_irqs`: global interrupt indices and `NEXT_NUM_IRQS`.
- **Dependencies**: No includes; pure constant header intended for broad reuse.
- **Integration role**: Canonical numbering/bit definitions so DMA, interrupt controller logic, and peripherals agree on protocol.
- **Risks**:
  - Enum ordering is effectively ABI within the machine model; reordering breaks wiring.
  - Bit mask misuse (status vs command bits) can cause incorrect DMA state transitions.
  - Shared constants without type-safe wrappers increase accidental cross-use.
- **Study notes**:
  - Cross-check all `next_irqs` consumers to confirm one-to-one mapping with interrupt controller inputs.
  - Trace read/modify/write paths for DMA registers to ensure command bits produce expected status changes.

## `sources/virtualization-containers/qemu/include/hw/m68k/q800-glue.h`

- **Purpose**: Interface and state definition for Q800 “GLUE” interrupt/logic unit SysBus device.
- **Important symbols/config**:
  - `TYPE_GLUE` + `OBJECT_DECLARE_SIMPLE_TYPE(GLUEState, GLUE)`.
  - `struct GLUEState` fields:
    - `M68kCPU *cpu` CPU target.
    - `uint8_t ipr`, `auxmode` internal control/state registers.
    - `qemu_irq irqs[2]` outgoing IRQs.
    - `QEMUTimer *nmi_release` timer-driven NMI release behavior.
  - Input selectors: `GLUE_IRQ_IN_*` (VIA1/VIA2/SONIC/ESCC/NMI/ASC).
  - Output indices: `GLUE_IRQ_NUBUS_9`, `GLUE_IRQ_ASC`.
- **Dependencies**:
  - `hw/core/sysbus.h` and implied QEMU core types (`QEMUTimer`, `qemu_irq`, CPU type from included chain).
- **Integration role**: Central interrupt aggregation/translation block connecting legacy Mac peripherals to 68k interrupt signaling.
- **Risks**:
  - Incorrect input index constants can silently reroute interrupts.
  - Timer/NMI release logic is timing-sensitive; race-like behavior may cause guest instability.
  - `uint8_t` register truncation assumptions must match hardware behavior.
- **Study notes**:
  - Inspect GLUE MMIO/register implementation to map `ipr`/`auxmode` semantics.
  - Verify how `irqs[2]` correspond to CPU IPL lines or downstream buses.

## `sources/virtualization-containers/qemu/include/hw/m68k/q800.h`

- **Purpose**: Top-level machine-state definition for QEMU Macintosh Q800 (`m68k`) board model.
- **Important symbols/config**:
  - `struct Q800MachineState` embeds almost all major devices and memory regions directly.
  - Key configuration bit: `bool easc` (likely variant toggle for audio subsystem behavior).
  - Embedded components include CPU, ROM/aliases, GLUE, two VIAs, SONIC (`dp8393x`), ESCC (+ OR gate), ESP SCSI, SWIM floppy, NuBus bridge, framebuffer, memory controller, I/O subsystem, ASC audio.
  - Memory regions: `ramio`, `macio`, `macio_alias`, `machine_id`, `escc_alias`.
  - `TYPE_Q800_MACHINE` and QOM declaration macro.
- **Dependencies**:
  - Broad set of subsystem headers across core, net, char, SCSI, block, display, audio, misc.
- **Integration role**: Composition root for full machine bring-up; defines ownership/lifetime layout and cross-device connectivity surface.
- **Risks**:
  - High coupling: changes in any embedded device struct types propagate here.
  - Initialization order sensitivity (aliases, bus bridges, IRQ gates) can cause hard-to-debug boot failures.
  - Direct embedding (vs pointers) makes ABI/layout changes more invasive.
- **Study notes**:
  - Read machine init/reset path to understand exact wiring sequence for `glue`, VIAs, ESCC OR-IRQ, and memory aliases.
  - Build a dependency graph from this struct to identify critical boot path devices and optional peripherals.


