# Research: sources/virtualization-containers/qemu/hw/display/vhost-user-gpu-pci.c

Source group: `group-036237-739ca01cae27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/display/sm501.c`

- **Purpose**: Emulates Silicon Motion SM501 multimedia companion (display controller + 2D engine + I2C + partial peripherals) for both `sysbus-sm501` and PCI `sm501` devices.
- **Key symbols/config**:
  - `SM501State` holds MMIO register model, VRAM, console, I2C state, cursor/palette/2D registers.
  - Large register map constants (`SM501_*`) define system config, display, 2D, and sub-block offsets.
  - `x-pixman` property toggles pixman acceleration bits for fill/blit paths.
  - VRAM size normalized via `get_local_mem_size_index()` against allowed hardware-like sizes.
- **Dependencies**:
  - QEMU memory API (`MemoryRegion`, dirty logging/snapshots), display API (`qemu_graphic_console_create`), migration (`VMSTATE_*`), QOM type system.
  - I2C stack + DDC device (`i2c-ddc`), embedded OHCI sysbus child, serial-mm child.
  - Optional pixman fast paths under `CONFIG_PIXMAN`.
- **Integration role**:
  - Exposes VRAM + MMIO BARs/regions and drives screen refresh (`sm501_update_display`) from dirty-tracked local VRAM.
  - Implements register read/write semantics with masks and side effects (cursor invalidation, full redraw, 2D command execution).
  - Bridges internal I2C bus to DDC EDID endpoint at address `0x50`.
- **Risks / gaps**:
  - Many TODO/UNIMP areas: power/clock gating, some display/video features, big-endian mode, external memory modes.
  - 2D ROP coverage is partial; unimplemented ROPs fall back to copy semantics (behavioral mismatch risk).
  - Palette access casts `uint32_t*` onto byte array; alignment/endian assumptions are noted but not fully modeled.
  - Migration comment says “Added in version 2” for I2C fields but inner state version is `1` (needs careful compatibility review).
- **Study notes**:
  - Read flow: MMIO write to `SM501_2D_CONTROL` with start bit triggers `sm501_2d_operation()`.
  - Display source selection depends on CRT `SEL` bit; cursor and palette paths differ for panel vs CRT.
  - Dirty tracking is central: 2D ops and cursor movement explicitly mark VRAM dirty.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/ssd0303.c`

- **Purpose**: Emulates SSD0303 OLED controller (limited model for OSRAM 96x16 panel) as an I2C slave.
- **Key symbols/config**:
  - `ssd0303_state` keeps command/data mode, page/column pointers, display flags (`flash`, `inverse`, `enabled`), framebuffer `132*8`.
  - I2C control bytes: `0x80` enters command mode, `0x40` enters data mode.
  - `MAGNIFY=4` scales rendered output.
- **Dependencies**:
  - QEMU I2C slave callbacks (`send/recv/event`), display console APIs, VM state migration.
- **Integration role**:
  - Consumes I2C command/data stream, updates internal framebuffer, and redraws a magnified monochrome display surface.
  - Registers as type `ssd0303` (`TYPE_I2C_SLAVE`) with migration support.
- **Risks / gaps**:
  - Many commands are ignored or minimally handled; geometry/brightness/power behavior is incomplete.
  - `recv` path is unimplemented (logs error).
  - Mirror/start-line handling appears simplified (`start_line` command range sets to 0), likely diverging from hardware.
- **Study notes**:
  - Rendering maps only a window of controller RAM (`+36` column offset) to 96 visible columns.
  - `enabled` is tracked but not strongly enforced in drawing path; verify guest-visible semantics.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/ssd0323.c`

- **Purpose**: Emulates SSD0323 grayscale OLED controller for 128x64 display over SSI.
- **Key symbols/config**:
  - `ssd0323_state` tracks command assembly (`cmd_len`, `cmd`, `cmd_data[]`), row/column ranges, remap flags, framebuffer (`128*80/2` nybble-packed).
  - GPIO input `ssd0323_cd()` switches command/data mode.
  - `MAGNIFY=4` output scaling.
- **Dependencies**:
  - SSI peripheral framework, display console APIs, VM migration with `post_load` validation.
- **Integration role**:
  - Handles SPI/SSI transfers, executes subset of SSD0323 commands, writes packed grayscale pixels, redraws console.
  - Type `ssd0323` integrates as `TYPE_SSI_PERIPHERAL`.
- **Risks / gaps**:
  - Multiple command behaviors marked FIXME/TODO (remapping, display mode effects, power control).
  - `0xff` command is a protocol hack for chip-select limitations.
  - Rendering ignores full remap logic despite storing `remap`.
- **Study notes**:
  - Address auto-increment logic depends on `REMAP_VERTICAL`; useful focal point for correctness testing.
  - `post_load` does strict bounds checks, reducing migration-corruption risk.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/tcx.c`

- **Purpose**: Emulates Sun TCX framebuffer (8-bit pseudocolor + optional 24-bit/direct components), including DAC, cursor, and blit/stipple MMIO blocks.
- **Key symbols/config**:
  - `TCXState` contains many MMIO regions (`stip/blit/rstip/rblit/dac/thc/...`), VRAM planes (`vram`, `vram24`, `cplane`), cursor data, palette arrays.
  - Register constants for THC cursor and miscellaneous control (`TCX_THC_*`).
  - ROM support via `QEMU,tcx.bin` FCode image.
- **Dependencies**:
  - SysBus device framework, QEMU display APIs, ROM loader, migration, dirty bitmap snapshots.
- **Integration role**:
  - Exposes multiple sysbus MMIO windows matching TCX layout plus aliased VRAM planes.
  - Draw paths (`tcx_update_display`, `tcx24_update_display`) convert planes into 32-bit host surface.
  - DAC writes update palette and force full dirty invalidation.
- **Risks / gaps**:
  - Several blocks are dummy/no-op (`TEC`, `DHC`, `ALT`), limiting feature completeness.
  - 24-bit mode behavior relies on cplane flag checks and endian conversions; easy area for subtle pixel-format bugs.
  - Cursor validity/invalidation is line-local and manual; wrong updates can leave stale cursor artifacts.
- **Study notes**:
  - Distinguish stipple vs raw-stipple and blit vs raw-blit: raw variants also affect control plane in 24-bit mode.
  - `tcx_set_dirty()` mirrors dirty marking into 24-bit/cplane offsets when depth=24.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/trace-events`

- **Purpose**: Central tracepoint declarations for display subsystem components.
- **Key symbols/config**:
  - Defines event signatures/messages for many devices (VGA, QXL, virtio-gpu, sm501, etc.).
  - `sm501_*` events correspond directly to MMIO/palette/I2C register handlers in `sm501.c`.
- **Dependencies**:
  - QEMU tracing infrastructure (`docs/devel/tracing.rst` syntax), generated `trace/trace-hw_display.h`.
- **Integration role**:
  - Enables runtime observability for register accesses, mode changes, command processing.
- **Risks / gaps**:
  - Coverage is uneven across devices/features; no tracing for some hot paths may limit debugging.
  - Verbose tracing can affect performance when enabled.
- **Study notes**:
  - For debugging emulation mismatches, pair trace events with guest register writes and dirty-log behavior.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/trace.h`

- **Purpose**: Local trace include shim for display code.
- **Key symbols/config**: Includes generated `trace/trace-hw_display.h`.
- **Dependencies**: Generated trace header from `trace-events` build step.
- **Integration role**: Lets display source files call `trace_*` functions without per-file generated include paths.
- **Risks / gaps**: Build-time generation dependency; missing generated file breaks compilation.
- **Study notes**: Minimal file, but critical for consistent trace symbol visibility.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/vga-access.h`

- **Purpose**: Inline low-level VGA VRAM read helpers with masking/endian variants.
- **Key symbols/config**:
  - `vga_read_byte`, `vga_read_word_le/be`, `vga_read_dword_le`.
  - Uses `vbe_size_mask` for wrapping and alignment masks (`~1`, `~3`).
- **Dependencies**:
  - `VGACommonState`, QEMU load helpers (`lduw_*`, `ldl_*`).
- **Integration role**:
  - Performance-critical utilities used heavily by rendering functions in `vga-helpers.h` and `vga.c`.
- **Risks / gaps**:
  - Assumes valid `vram_ptr` and mask configuration from higher layers.
  - Only little-endian dword helper defined here; callers must choose correctly for mode/format.
- **Study notes**:
  - These helpers enforce alignment truncation semantics that affect emulated fetch behavior.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/vga-helpers.h`

- **Purpose**: Rendering templates/helpers for VGA text and graphics scanline conversion to 32-bit output.
- **Key symbols/config**:
  - Glyph renderers: `vga_draw_glyph8/9/16`, bitwise branchless pixel fill.
  - Planar/packed scanline renderers: `vga_draw_line2/4/8/.../32` with LE/BE variants.
  - Uses tables `expand2`, `expand4`, `expand4to8`, and `last_palette`.
- **Dependencies**:
  - Inline memory access helpers from `vga-access.h`, VGA register state, pixel conversion API.
- **Integration role**:
  - Included into `vga.c`; powers mode-specific scanline drawing selection.
- **Risks / gaps**:
  - Highly performance-tuned bit manipulation is hard to verify; regressions are easy during refactors.
  - Some comments note missing plane-mask support in 256-color paths.
- **Study notes**:
  - Horizontal pel panning handling differs between planar and 256-color paths; worth targeted tests.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/vga-isa.c`

- **Purpose**: ISA wrapper device for core VGA emulation (`VGACommonState`).
- **Key symbols/config**:
  - `ISAVGAState` embeds common VGA + two `PortioList`s (VGA + optional VBE).
  - Property `vgamem_mb` (default 8).
- **Dependencies**:
  - ISA bus APIs, shared VGA core (`vga_int.h`, `vga_common_init`, `vga_init_io`), VGA BIOS loading.
- **Integration role**:
  - Maps VGA ports (`0x3b0`, `0x1ce`), lowmem window at `0xA0000`, linear framebuffer at VBE LFB address, and creates console.
- **Risks / gaps**:
  - Inherits all core VGA behavior complexity; wrapper is thin.
  - Legacy address-space overlaps can conflict if platform mapping assumptions change.
- **Study notes**:
  - Good entry point for “classic PC VGA” instantiation path.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/vga-mmio.c`

- **Purpose**: SysBus/MMIO-oriented VGA wrapper exposing register and memory windows without ISA/PCI port model.
- **Key symbols/config**:
  - `VGAMmioState` with `it_shift` property for register index translation (`addr >> it_shift`).
  - MMIO regions: control (`0x100000`), lowmem (`0x20000`), VRAM region from core VGA.
- **Dependencies**:
  - SysBus APIs, `vga_ioport_read/write`, `vga_mem_ops`, shared VGA core init/reset.
- **Integration role**:
  - Adapts port-style VGA register access to MMIO machines/SoCs.
- **Risks / gaps**:
  - Endianness note (`/* XXX: endianness? */`) indicates unresolved portability concern for lowmem mapping.
  - `it_shift` misconfiguration can remap register semantics incorrectly.
- **Study notes**:
  - Useful for non-PC platforms needing VGA compatibility via memory-mapped register access.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/vga-pci.c`

- **Purpose**: PCI VGA devices: primary standard VGA (`VGA` type) and `secondary-vga`, with optional MMIO register block, QEMU extension regs, and EDID.
- **Key symbols/config**:
  - `PCIVGAState` embeds `VGACommonState`, flags bitmap, EDID config/data, MMIO region/subregions.
  - Flags: `mmio`, `qemu-extended-regs`, `edid`.
  - QOM property `big-endian-framebuffer` exposed.
- **Dependencies**:
  - PCI core, VGA core, EDID helpers, ACPI AML interface.
- **Integration role**:
  - Registers VRAM BAR and optional MMIO BAR; maps remapped VGA ports + Bochs DISPI + qext + EDID.
  - Primary VGA path also initializes legacy VGA IO routing via `vga_init`.
- **Risks / gaps**:
  - Multiple deployment modes (primary/secondary, flags on/off) increase configuration matrix.
  - QEXT byte-order switching affects rendering semantics; migration/guest compatibility must be validated.
- **Study notes**:
  - `pci_std_vga_mmio_region_init()` is the composition point for MMIO subregions and EDID injection.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/vga.c`

- **Purpose**: Core VGA/VBE emulation engine: register model, memory access logic, mode setting, rasterization, retrace emulation, migration state.
- **Key symbols/config**:
  - Global tables/masks: `sr_mask`, `gr_mask`, `mask16`, `expand*`.
  - Core interfaces: `vga_ioport_read/write`, `vga_mem_readb/writeb`, VBE port handlers, `vga_update_display`.
  - Mode/render pipeline: text (`vga_draw_text`), graphics (`vga_draw_graphic`), blank.
  - Retrace implementations: dumb vs precise (`vga_retrace_method` controlled).
- **Dependencies**:
  - QEMU display and memory APIs (dirty logging/snapshots), timer/clock, machine type checks, reset framework, tracing.
  - Includes templated helpers (`vga-access.h`, `vga-helpers.h`).
- **Integration role**:
  - Shared backend used by ISA VGA, PCI VGA, MMIO VGA and other VGA-derived devices.
  - Handles both legacy VGA and Bochs VBE extensions with compatibility constraints.
- **Risks / gaps**:
  - High complexity and many hardware corner cases (chain4, odd/even, word/dword addressing, line compare split) are regression-prone.
  - Wrap-around VRAM rendering path forces slower/safer behavior; potential performance cliffs.
  - Some behavior intentionally approximate (text blink timing, retrace options).
- **Study notes**:
  - For correctness work, focus on interactions among `vbe_fixup_regs()`, `vbe_update_vgaregs()`, and `vga_update_memory_access()`.
  - Dirty-region strategy and shared-surface vs shadow-surface selection is central to performance.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/vga_int.h`

- **Purpose**: Internal VGA definitions, state struct, and shared function declarations for VGA subsystem.
- **Key symbols/config**:
  - `VGACommonState` full internal model (register files, VBE state, rendering caches, cursor hooks, retrace info).
  - Constants: `CH_ATTR_SIZE`, `VGA_MAX_HEIGHT`, retrace/status bits.
  - Function pointers for mode-dependent logic (`get_bpp`, `get_params`, `cursor_*`, retrace handlers).
- **Dependencies**:
  - Console, I/O port, memory APIs; Bochs VBE and ACPI interface headers.
- **Integration role**:
  - Contract between `vga.c` core and wrappers (`vga-isa.c`, `vga-pci.c`, `vga-mmio.c`) plus device-specific extensions.
- **Risks / gaps**:
  - Large mutable struct increases risk of state drift and migration sensitivity.
  - Hardcoded sizes (`last_ch_attr`) can constrain unusual text modes.
- **Study notes**:
  - Use this as the field map when tracing migration bugs or rendering-state inconsistencies.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/vga_regs.h`

- **Purpose**: Register/bit definitions for standard VGA hardware programming model.
- **Key symbols/config**:
  - Port addresses (`VGA_CRT_*`, `VGA_ATT_*`, `VGA_SEQ_*`, etc.).
  - Register indices and bit masks for CRTC/ATC/SEQ/GFX blocks.
- **Dependencies**: Included by VGA implementation files for symbolic register access.
- **Integration role**:
  - Canonical constant set used by `vga.c` state machine and mode logic.
- **Risks / gaps**:
  - Wrong constant usage can silently break emulation semantics.
  - Header origin includes Linux/SVGAlib heritage; must keep compatibility assumptions explicit.
- **Study notes**:
  - Best reference when mapping guest register writes to emulator behavior in `vga_ioport_write()`.

---

## FILE: `sources/virtualization-containers/qemu/hw/display/vhost-user-gpu-pci.c`

- **Purpose**: PCI wrapper for `vhost-user-gpu` virtio device.
- **Key symbols/config**:
  - `VhostUserGPUPCI` extends `VirtIOGPUPCIBase` and embeds `VhostUserGPU`.
  - Init wires `vgpu` pointer and aliases `chardev` property.
- **Dependencies**:
  - Virtio GPU PCI base, vhost-user GPU backend type, QOM/module registration.
- **Integration role**:
  - Registers `vhost-user-gpu-pci` type so QEMU can expose vhost-user backed GPU over PCI.
- **Risks / gaps**:
  - Functionality depends heavily on external vhost-user backend correctness/availability.
  - Thin wrapper: most behavior/debugging lives outside this file.
- **Study notes**:
  - This file is mostly object composition and type registration; inspect virtio/vhost-user GPU core for data-path behavior.

