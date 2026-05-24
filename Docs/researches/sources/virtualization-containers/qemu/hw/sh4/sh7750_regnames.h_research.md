# Research: sources/virtualization-containers/qemu/hw/sh4/sh7750_regnames.h

Source group: `group-036325-8ca470e7ee67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/sh4/Kconfig`
- Purpose: Declares SH4 board/device build options for this subtree.
- Important config: `R2D` defaults on when `SH4`; implies PCI/test/NIC device availability; selects `IDE_MMIO`, `PFLASH_CFI02`, `PCI`, `SM501`, `SH7750`, `SH_PCI`.
- Important config: `SH7750` selects core SH blocks (`SH_INTC`, `SH_SCI`, `SH_TIMER`).
- Dependencies/integration: This is the feature gate that makes `r2d.c` and `sh7750.c` usable and ensures their required devices are enabled.
- Risks: `imply` is weaker than `select`; some optional devices may still be absent in unusual configs.

### `sources/virtualization-containers/qemu/hw/sh4/meson.build`
- Purpose: Wires SH4 source files into the build via Meson source sets.
- Important symbols: `sh4_ss`, `CONFIG_SH7750` -> `sh7750.c` + `sh7750_regnames.c`; `CONFIG_R2D` -> `r2d.c`.
- Integration role: Registers SH4 arch source set in `hw_arch`.
- Risks: Build/feature mismatch if Kconfig symbols and Meson `when:` guards diverge.

### `sources/virtualization-containers/qemu/hw/sh4/r2d.c`
- Purpose: Machine model for Renesas SH7751R R2D-PLUS board (`DEFINE_MACHINE("r2d", ...)`).
- Important symbols/config: Memory map constants (`FLASH_BASE/SIZE`, `SDRAM_BASE/SIZE`), boot offsets (`LINUX_LOAD_OFFSET`, `INITRD_LOAD_OFFSET`, `BOOT_PARAMS_OFFSET`), FPGA register offsets (`PA_*`), IRQ enum/table (`irqtab`), packed `boot_params`.
- Key behaviors: Initializes CPU/reset vector, SDRAM region, SH7750 SoC, FPGA IRQ aggregator/MMIO block, PCI host (`sh_pci`), SM501, CF IDE (`mmio-ide`), NOR flash (`pflash_cfi02_register`), NIC(s), USB keyboard; loads kernel/initrd and writes boot params blob.
- Dependencies: SH CPU model, SH7750 device (`sh7750_init`, `sh7750_irl`), sysbus/qdev, PCI, IDE MMIO, flash, USB, loader, byte-swap (`tswap32`).
- Integration role: Top-level board composition point connecting SoC IRQ line semantics to board peripherals.
- Risks: Many hardcoded addresses/assumptions; unsupported/partial board regs (`TODO` note); shutdown and reset paths are board-specific; errors call `exit(1)` on image load failure.
- Study notes: Trace IRQ flow from peripheral -> `fpga->irq[]` -> `update_irl()` -> SH7750 IRL; trace boot path when `-kernel/-initrd/-append` are used.

### `sources/virtualization-containers/qemu/hw/sh4/sh7750.c`
- Purpose: Emulates SH7750-family on-chip functionality (MMIO regs, interrupt controller setup, serial, timers, TLB/cache mapped windows).
- Important symbols/config: `SH7750State`; MMIO read/write dispatch (`sh7750_mem_*`), MMCT handlers (`sh7750_mmct_*`), interrupt source enums/tables (`vectors`, `groups`, `prio_registers`, family-specific DMA/TMU/PCI/IRLM tables), `sh7750_init`, `sh7750_irl`.
- Key behaviors: Maps aliases for P4/A7-like regions, installs INTC and sources per CPU ID, instantiates SCI/SCIF and TMU devices, handles selected register semantics (MMUCR/PTEH/TLB flush behavior, GPIO port line computation, CCR storage).
- Dependencies: `sh7750_regs.h` address constants, `sh7750_regnames` for diagnostics, SH INTC framework, SH serial/TMU devices, CPU env/TLB helpers.
- Integration role: SoC core used by board models (notably `r2d.c`), providing interrupt endpoints and register-visible behavior to guest software.
- Risks: Numerous unimplemented accesses abort or print-and-ignore; behavior fidelity depends on CPU feature/id checks; some registers are stubs.
- Study notes: Focus first on `sh7750_init` mapping/registration flow, then on MMU/TLB-related writes (`MMUCR`, `PTEH`) and IRL export (`sh7750_irl`).

### `sources/virtualization-containers/qemu/hw/sh4/sh7750_regnames.c`
- Purpose: Address-to-name lookup table for SH7750 register diagnostics.
- Important symbols: `regnames[]`, `regname(uint32_t addr)`.
- Dependencies: Register constants from `sh7750_regs.h`.
- Integration role: Used by `sh7750.c` error/ignore access logging for readable messages.
- Risks: Linear lookup; table must be manually kept in sync with register definitions.

### `sources/virtualization-containers/qemu/hw/sh4/sh7750_regnames.h`
- Purpose: Public declaration for `regname()`.
- Important symbols: `const char *regname(uint32_t addr);`
- Integration role: Small glue header used by SH7750 implementation.
- Risks: Minimal; correctness depends on including a visible `uint32_t` type from prior includes.

### `sources/virtualization-containers/qemu/hw/sh4/sh7750_regs.h`
- Purpose: Large macro catalog of SH7750 register addresses/bitfields/events used by emulation code.
- Important symbols/config: P4/A7 base macros, MMU/cache/exception/event codes, BSC/DMAC/RTC/IO/INTC register offsets and bit masks; QEMU-added defines (`SH7750_BCR3_A7`, `SH7750_BCR4_A7`).
- Dependencies: Consumed across SH4 device code (`sh7750.c`, regname table, board setup constants like `SH7750_BCR1/BCR2` writes).
- Integration role: Single source of hardware constants driving decode and behavior.
- Risks: Very large legacy header; duplicate/typo-prone macros can silently skew emulation; comments indicate mixed provenance and partial additions.

### `sources/virtualization-containers/qemu/hw/sh4/trace-events`
- Purpose: Defines SH4 tracepoints compiled into QEMU tracing backend.
- Important symbols: `sh7750_porta`, `sh7750_portb`.
- Integration role: Supports observing GPIO port state transitions from `sh7750.c`.
- Risks: Limited coverage (only port changes); no direct tracepoints for many other critical paths.

### `sources/virtualization-containers/qemu/hw/sh4/trace.h`
- Purpose: Local trace include wrapper for this subtree.
- Important symbols: Includes generated `trace/trace-hw_sh4.h`.
- Integration role: Enables use of trace macros in `sh7750.c`.
- Risks: Build-time dependency on trace codegen naming/path consistency.

