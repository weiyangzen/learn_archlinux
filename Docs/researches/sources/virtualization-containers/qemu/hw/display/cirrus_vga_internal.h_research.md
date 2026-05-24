# Research: sources/virtualization-containers/qemu/hw/display/cirrus_vga_internal.h

Source group: `group-036235-6a7c90b83871`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/display/cirrus_vga.c`
- **Purpose:** Main Cirrus CLGD54xx VGA emulation implementation (PCI/ISA behavior, registers, blitter/bitblt engine, MMIO/PIO paths, banked+linear VRAM access, hardware cursor, migration/reset wiring).
- **Important symbols/configuration:** `CirrusVGAState` usage; blit mode bits (`CIRRUS_BLTMODE_*`, `CIRRUS_BLT_*`); ROP maps (`rop_to_index`, `cirrus_fwd_rop`, `cirrus_bkwd_rop`, pattern/color-expand tables); memory access switching (`cirrus_update_memory_access`); cursor flags (`CIRRUS_CURSOR_*`); device type `TYPE_PCI_CIRRUS_VGA`.
- **Dependencies:** QEMU VGA core (`vga_*` callbacks/state), MemoryRegion APIs, PCI/QOM/device model, console update APIs, migration VMState, `cirrus_vga_internal.h`, macro-generated ROP code from `cirrus_vga_rop.h`.
- **Integration role:** Central glue between guest-visible VGA/Cirrus registers and host display updates; installs I/O regions, low-memory bank aliases, linear BAR mappings, and realizes Cirrus PCI VGA device.
- **Risks:** Large legacy code surface with many mode combinations; partial/unimplemented features (`video->cpu bitblt`, `linear bitblt`, incomplete destination write-mask support); many address/pitch arithmetic paths where wrap/overflow bugs are easy; macro-generated behavior is harder to audit.
- **Study notes:** Trace `cirrus_bitblt_start()` decision tree first, then `cirrus_update_memory_access()` mapping policy, then SR/GR/CR handlers and MMIO mirrors; confirm how dirty tracking and `qemu_console_update` interact.

## FILE: `sources/virtualization-containers/qemu/hw/display/cirrus_vga_internal.h`
- **Purpose:** Internal Cirrus VGA definitions and shared state structure for Cirrus display source files.
- **Important symbols/configuration:** `CIRRUS_ID_*` device IDs; `cirrus_bitblt_rop_t`; `CIRRUS_BLTBUFSIZE`; full `CirrusVGAState` layout (register shadows, bank pointers, blit state, cursor tracking, memory regions).
- **Dependencies:** Includes `vga_int.h`; exports `vmstate_cirrus_vga` and `cirrus_init_common()`.
- **Integration role:** ABI contract between `cirrus_vga.c`, ISA wrapper, and macro-generated ROP helpers.
- **Risks:** State struct is dense and mutable from many code paths; incorrect field assumptions can break migration/reset compatibility.
- **Study notes:** Use this header as the field map when reading blitter, banking, and mapping logic in `.c` files.

## FILE: `sources/virtualization-containers/qemu/hw/display/cirrus_vga_isa.c`
- **Purpose:** ISA-bus device wrapper for Cirrus VGA core.
- **Important symbols/configuration:** `TYPE_ISA_CIRRUS_VGA`; `ISACirrusVGAState`; realize path validates `vgamem_mb` (4/8/16), calls `vga_common_init`, `cirrus_init_common(..., is_pci=0)`, attaches VGA BIOS.
- **Dependencies:** ISA bus APIs, QOM/type system, Cirrus internal header, console APIs.
- **Integration role:** Exposes Cirrus emulation as ISA device variant (CLGD5430 ID).
- **Risks:** Notes indicate missing ISA-LFB support; behavior parity with PCI path may diverge in edge cases.
- **Study notes:** Compare with PCI realize path in `cirrus_vga.c` to understand bus-specific differences.

## FILE: `sources/virtualization-containers/qemu/hw/display/cirrus_vga_rop.h`
- **Purpose:** Macro-template generator for Cirrus bitblt ROP functions (forward/backward, transparent variants, pixel widths).
- **Important symbols/configuration:** `ROP_NAME`/`ROP_FN` contract; primitive ops (`rop_8_`, `rop_16_`, `rop_32_`); generated entry points like `cirrus_bitblt_rop_fwd_*`, `*_bkwd_*`, `*_transp_*`; includes `cirrus_vga_rop2.h` for DEPTH-specialized operations.
- **Dependencies:** Requires `CirrusVGAState` and source-fetch helpers from `cirrus_vga.c`; heavy preprocessor `glue()` usage.
- **Integration role:** Supplies the function tables consumed by blit dispatch logic in `cirrus_vga.c`.
- **Risks:** Macro expansion complexity obscures control flow; subtle alignment/address assumptions in 16/32-bit ops.
- **Study notes:** Read alongside one concrete `ROP_NAME` expansion in `cirrus_vga.c` to map generated symbol names to runtime dispatch tables.

## FILE: `sources/virtualization-containers/qemu/hw/display/cirrus_vga_rop2.h`
- **Purpose:** DEPTH-parameterized implementations for pattern fill, color expansion, transparent color expansion, and solid fill operations.
- **Important symbols/configuration:** `PUTPIXEL` per `DEPTH`; generated functions `cirrus_patternfill_*`, `cirrus_colorexpand_*`, `cirrus_fill_*`; uses `GR2F` skip-left semantics and modeext inversion flags.
- **Dependencies:** Included only through `cirrus_vga_rop.h`; depends on ROP macros and `cirrus_src*` helpers.
- **Integration role:** Implements high-level blit modes selected in `cirrus_bitblt_start()`.
- **Risks:** Packed 24bpp skip/bit alignment handling is easy to break; source/destination skip logic differs by depth.
- **Study notes:** Validate skip-left behavior for 24bpp separately; this code is where most blit visual correctness issues hide.

## FILE: `sources/virtualization-containers/qemu/hw/display/dm163.c`
- **Purpose:** Emulates DM163 LED driver with GPIO-driven shift/latch behavior and rendered 8x8 RGB matrix visualization.
- **Important symbols/configuration:** Shift registers `bank0_shift_register`/`bank1_shift_register`; GPIO handlers (`dck`, `lat_b`, `en_b`, `rst_b`, `selbk`, `sin`, row lines); persistence model (`ROW_PERSISTENCE`, `buffer_idx_of_row`); VMState `vmstate_dm163`.
- **Dependencies:** QEMU GPIO/qdev framework, console/display surface APIs, migration, tracing.
- **Integration role:** Device-level LED sink model for board simulations using DM163-style matrix driving.
- **Risks:** Timing-sensitive GPIO edge logic can be misused by guests; visual persistence model is an approximation, not electrical-accurate PWM.
- **Study notes:** Follow edge-triggered paths (`dck` rising, `lat_b` falling) and then `dm163_propagate_outputs()` to understand dataflow to pixels.

## FILE: `sources/virtualization-containers/qemu/hw/display/dpcd.c`
- **Purpose:** Simple DisplayPort AUX slave exposing DPCD register space for sink capability/status emulation.
- **Important symbols/configuration:** `DPCD_READABLE_AREA` = `0x600`; readable/writable byte array `dpcd_info`; reset initializes revision/link/lane/status defaults.
- **Dependencies:** AUX bus (`AUXSlave`), MemoryRegion I/O, VMState, logging/tracing.
- **Integration role:** Provides a minimal DP sink control-data endpoint used by DP source models.
- **Risks:** Only small prefix is meaningful; out-of-range accesses log guest errors and return 0; capability set is static/simplified.
- **Study notes:** Check reset defaults to confirm negotiated link behavior assumptions in upstream DP controller models.

## FILE: `sources/virtualization-containers/qemu/hw/display/edid-generate.c`
- **Purpose:** Programmatic EDID (and optional CTA extension + DisplayID extension) generator from `qemu_edid_info`.
- **Important symbols/configuration:** `modes[]` capability list; `generate_timings`; descriptor builders (`edid_desc_*`); extension logic (`edid_ext_dta`, `qemu_displayid_generate`); exported `qemu_edid_generate()`, `qemu_edid_size()`, `qemu_edid_dpi_to_mm()`.
- **Dependencies:** `hw/display/edid.h`, endian helpers (`stw_*`), standard C string/number utilities.
- **Integration role:** Shared utility used by display-facing devices (e.g., DDC slaves) to expose monitor identity/modes.
- **Risks:** Timing values are synthetic (“realistic-looking”, not standards-derived); large-resolution path relies on extension availability; malformed user fields (vendor/name/serial) are sanitized but still limited.
- **Study notes:** Understand block layout: base 128-byte EDID, optional CTA at +128, optional DisplayID at +256 for “large_screen”.

## FILE: `sources/virtualization-containers/qemu/hw/display/edid-region.c`
- **Purpose:** Wraps an EDID byte blob as a read-only `MemoryRegion` I/O device.
- **Important symbols/configuration:** `edid_region_ops` with byte-granular implementation; exported `qemu_edid_region_io()`.
- **Dependencies:** Memory subsystem and EDID declarations.
- **Integration role:** Lightweight adapter when devices want MMIO-style EDID reads instead of I2C DDC transport.
- **Risks:** No bounds checks in read helper beyond region sizing; writes are silently ignored.
- **Study notes:** Very thin shim; correctness mostly depends on provided EDID buffer and size.

## FILE: `sources/virtualization-containers/qemu/hw/display/exynos4210_fimd.c`
- **Purpose:** Full emulation of Samsung Exynos4210 FIMD display controller (MMIO registers, multi-window composition, palette/pixel format conversion, blending, IRQs, migration).
- **Important symbols/configuration:** Massive register map constants; per-window state `Exynos4210fimdWindow`; blending pipeline (`exynos4210_fimd_blend_pixel`, `fimd_update_get_alpha`); draw-line macro generators; framebuffer mapping (`fimd_update_memory_section`); update loop `exynos4210_fimd_update`.
- **Dependencies:** SysBus/qdev/IRQ, RAM mapping APIs, dirty bitmap snapshotting, console/display surface ops, VMState.
- **Integration role:** Board-level LCD controller model consuming guest framebuffers from system RAM and rendering composited output.
- **Risks:** Large state machine and many register interdependencies; potential out-of-bounds/invalid config handling complexity; performance sensitivity in per-line composition; blending/alpha math edge cases.
- **Study notes:** Read in layers: register write handlers -> mode/pixel-function selection -> memory mapping -> frame update/blend -> IRQ generation.

## FILE: `sources/virtualization-containers/qemu/hw/display/framebuffer.c`
- **Purpose:** Generic helper utilities for framebuffer-backed display devices (memory section tracking + dirty-driven row redraw).
- **Important symbols/configuration:** `framebuffer_update_memory_section()` and `framebuffer_update_display()`; `drawfn` callback contract.
- **Dependencies:** Display surface APIs and MemoryRegion dirty logging/snapshots.
- **Integration role:** Reusable infrastructure to reduce boilerplate in simple framebuffer devices.
- **Risks:** Caller must pass coherent geometry/pitches; wrong `src_width` or pitch signs can corrupt render mapping.
- **Study notes:** Critical behavior is dirty snapshot range and coordinate/pitch normalization for rotated/inverted layouts.

## FILE: `sources/virtualization-containers/qemu/hw/display/framebuffer.h`
- **Purpose:** Public header for framebuffer helper API.
- **Important symbols/configuration:** `drawfn` typedef; function declarations with parameter semantics documented in comments.
- **Dependencies:** `system/memory.h`.
- **Integration role:** Shared contract for device implementations using the helper.
- **Risks:** API is low-level; misuse likely if caller ignores row/column pitch semantics.
- **Study notes:** Comments here are the authoritative usage guide for `framebuffer_update_display()` arguments.

## FILE: `sources/virtualization-containers/qemu/hw/display/g364fb.c`
- **Purpose:** Emulator for G364 framebuffer controller with palette-based 8bpp rendering and hardware cursor overlay.
- **Important symbols/configuration:** Register map (`REG_*`), control bits (`CTLA_FORCE_BLANK`, `CTLA_NO_CURSOR`), VRAM+CTRL memory regions, draw paths (`g364fb_draw_graphic8`, blanking), VMState, sysbus device type `TYPE_G364`.
- **Dependencies:** SysBus/IRQ/MMIO, console surface APIs, pixel conversion helpers, dirty bitmap snapshots, migration.
- **Integration role:** Standalone framebuffer device model for platforms using G364-like controller behavior.
- **Risks:** Rendering currently guest-depth-limited (only 8bpp path implemented for display); cursor composition tied to palette paths; register coverage partly “ignore”.
- **Study notes:** Key runtime path is `g364fb_update_display()` + dirty-page loop in `g364fb_draw_graphic8()`.

## FILE: `sources/virtualization-containers/qemu/hw/display/i2c-ddc.c`
- **Purpose:** Minimal I2C DDC slave that serves EDID data to guest display controllers.
- **Important symbols/configuration:** Transaction state (`firstbyte`, `reg`); EDID blob generated at init via `qemu_edid_generate`; `recv`/`send` handlers implement pointer-then-read semantics.
- **Dependencies:** I2C slave framework, EDID generator module, qdev properties (`DEFINE_EDID_PROPERTIES`), VMState.
- **Integration role:** Provides standard monitor EDID over I2C for devices that probe DDC.
- **Risks:** Simplified behavior (wraps pointer, ignores write payload except first byte); no runtime EDID regeneration after property changes.
- **Study notes:** Confirm how the attached bus master sequences START/write offset/read burst; this model expects that canonical pattern.

