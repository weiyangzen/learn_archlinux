# Research: sources/virtualization-containers/qemu/hw/display/ramfb-standalone.c

Source group: `group-036236-359657396781`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/display/imx6ul_lcdif.c`
- **Purpose:** SysBus emulation of i.MX6UL LCDIF, with MMIO registers, framebuffer fetch, console rendering, and frame-done IRQ behavior.
- **Important symbols/config:** `LCDIF_MMIO_SIZE`, `LCDIF_RESET_CTRL1`, `FRAME_PERIOD_NS` (16 ms), register defs (`CTRL`, `CTRL1`, `V4_TRANSFER_COUNT`, `V4_CUR_BUF`, `V4_NEXT_BUF`, `AS_NEXT_BUF`), `REG_SET/CLR/TOG`.
- **Dependencies:** QEMU IRQ/timer APIs, framebuffer helpers (`framebuffer_update_*`), graphic console API, VMState migration.
- **Integration role:** Provides display output for i.MX6UL machines; supports RUN state transitions, buffer switches (`V4_NEXT_BUF`), and frame completion signaling.
- **Risks:** Only supports `WORD_LENGTH` 16/24 (RGB565, XRGB8888-ish path); other formats are ignored; fixed frame cadence may diverge from hardware timing; partial modeling of LCDIF register semantics.
- **Study notes:** Good reference for modern QEMU-style registerfield macros plus timer-driven interrupt emulation and incremental framebuffer invalidation.

### `sources/virtualization-containers/qemu/hw/display/jazz_led.c`
- **Purpose:** Emulates a simple Jazz LED/seven-segment display as a 1-byte MMIO device with graphical and text console output.
- **Important symbols/config:** `segments` bitfield, redraw state flags (`REDRAW_SEGMENTS`, `REDRAW_BACKGROUND`), `led_ops` (1-byte access).
- **Dependencies:** SysBus MMIO, `ui/console`, pixel conversion helpers, VMState for `segments`.
- **Integration role:** Low-complexity board peripheral that visualizes status via segment drawing and a dot LED.
- **Risks:** Very permissive MMIO behavior (address/size mostly unused); rendering is hand-drawn per pixel format and easy to regress.
- **Study notes:** Useful minimal example of hybrid gfx/text console hooks in `GraphicHwOps`.

### `sources/virtualization-containers/qemu/hw/display/macfb.c`
- **Purpose:** Macintosh DAFB-like framebuffer emulation (SysBus and NuBus variants), including mode detect, sense lines, palette, VRAM rendering, and VBL IRQ.
- **Important symbols/config:** Sense/mode tables (`macfb_sense_table`, `macfb_mode_table`), DAFB register offsets, `DAFB_INTR_VBL_PERIOD_NS`, palette/LUT handling.
- **Dependencies:** SysBus + NuBus frameworks, dirty bitmap snapshots on VRAM, timers, VMState migration, QEMU console.
- **Integration role:** Main video device for classic Mac machine models; maps ctrl/VRAM differently for SysBus vs NuBus but shares core `MacfbState` logic.
- **Risks:** Hardware behavior is table-driven/partial; mode matching depends on exact register values; sense emulation is subtle and guest-sensitive.
- **Study notes:** Strong example of sharing a common emulation core across two bus frontends with separate class wiring.

### `sources/virtualization-containers/qemu/hw/display/meson.build`
- **Purpose:** Build graph for `hw/display`, selecting source files/modules by `CONFIG_*` and dependency presence.
- **Important symbols/config:** `system_ss`, `stub_ss`, conditional module source sets (`hw_display_modules`), QXL/virtio-gpu optional module wiring.
- **Dependencies:** Meson conditionals (`config_all_devices`, feature probes like `virgl`, `rutabaga`, `opengl`, `spice`, `pixman`).
- **Integration role:** Determines which display devices are compiled-in, stubbed, or emitted as loadable modules.
- **Risks:** Misconfigured feature gates can silently exclude device support; module split increases runtime dependency sensitivity.
- **Study notes:** Central map for “why a device file is or isn’t in a given build.”

### `sources/virtualization-containers/qemu/hw/display/next-fb.c`
- **Purpose:** NeXT Cube/Station framebuffer emulation with fixed geometry and grayscale-like 2-bit packed pixel expansion.
- **Important symbols/config:** Hardcoded `cols=1120`, `rows=832`, RAM size `0x1CB100`, `nextfb_draw_line()` palette expansion.
- **Dependencies:** SysBus RAM region, framebuffer helper APIs, console updates.
- **Integration role:** Simple display device for NeXT machine emulation.
- **Risks:** Minimal state model (no reset/migration state); fixed mode only; drawing assumptions are format-specific and not runtime-negotiated.
- **Study notes:** Very compact framebuffer device showing direct `framebuffer_update_display` usage.

### `sources/virtualization-containers/qemu/hw/display/omap_lcdc.c`
- **Purpose:** OMAP LCD controller model tied to OMAP DMA channels and panel timing/control registers.
- **Important symbols/config:** `omap_lcd_panel_s` state, palette-based format selection via palette header bits, MMIO regs `LCD_CONTROL/TIMING/STATUS/SUBPANEL`.
- **Dependencies:** OMAP DMA channel struct (`omap_dma_lcd_channel_s`), physical memory reads, IRQ APIs, console/framebuffer helpers.
- **Integration role:** Consumes DMA frame addresses, decodes framebuffer format, raises panel and DMA-related interrupts.
- **Risks:** Legacy/non-QOM style; correctness heavily depends on external DMA state validity; several modes/subpanel behaviors are partial.
- **Study notes:** Good for understanding older ARM board models where display and DMA are tightly coupled.

### `sources/virtualization-containers/qemu/hw/display/pl110.c`
- **Purpose:** Arm PrimeCell PL110/PL111 CLCDC emulation with register MMIO, palette conversion, framebuffer rendering, and vblank interrupts.
- **Important symbols/config:** control bits (`PL110_CR_*`), IRQ bits (`PL110_IE_*`), version enum (`PL110`, `VERSATILE`, `PL111`), `pl110_draw_fn_32[]`.
- **Dependencies:** Generated converters from `pl110_template.h`, SysBus, timers, VMState, framebuffer memory link property.
- **Integration role:** Generic LCD controller used by several ARM boards; supports variant-specific register behavior and muxed 16-bit format handling.
- **Risks:** Broad invalidation on register writes; version-dependent register swaps are easy to mishandle; depends on externally provided framebuffer memory region.
- **Study notes:** Canonical QEMU pattern for one device family with multiple silicon/board variants.

### `sources/virtualization-containers/qemu/hw/display/pl110_template.h`
- **Purpose:** Macro-templated pixel conversion implementations for PL110/PL111 draw paths across endian/pixel-order combinations.
- **Important symbols/config:** `ORDER`, `BORDER`, `RGB`, `SWAP_WORDS`, `SWAP_PIXELS`, generated functions for 1/2/4/8/12/16/16_555/32 bpp.
- **Dependencies:** Included multiple times by `pl110.c` with different macro settings.
- **Integration role:** Eliminates runtime branching by generating specialized converters selected via function table.
- **Risks:** Macro-heavy code is hard to audit; relies on word reads and host-endian assumptions; mistakes can produce subtle color/ordering bugs.
- **Study notes:** Key file for understanding why PL110 rendering logic looks table-driven in `pl110.c`.

### `sources/virtualization-containers/qemu/hw/display/qxl-logger.c`
- **Purpose:** Debug logging for QXL command streams (draw/surface/cursor), primarily to `stderr`.
- **Important symbols/config:** enum-to-name tables, `qxl_log_command()`, command-specific helpers (`qxl_log_cmd_draw*`, `qxl_log_cmd_surface`, `qxl_log_cmd_cursor`).
- **Dependencies:** QXL structs/APIs (`qxl_phys2virt`), timer clock for timestamps.
- **Integration role:** Optional introspection path gated by `qxl->cmdlog`/debug flows.
- **Risks:** Parsing guest-provided structures can fail; verbose logging can impact performance; string tables must track enum growth.
- **Study notes:** Practical map of QXL command payload shapes without reading full render pipeline first.

### `sources/virtualization-containers/qemu/hw/display/qxl-render.c`
- **Purpose:** Local rendering/cursor handling for QXL when displaying through QEMU display backends (SDL/VNC/etc.), including async Spice update completion paths.
- **Important symbols/config:** `qxl_render_update()`, `qxl_render_update_area_unlocked()`, `qxl_blit()`, `qxl_unpack_chunks()`, `qxl_render_cursor()`.
- **Dependencies:** QXL core state (`PCIQXLDevice`), Spice callbacks/cookies, BH scheduling, mutex-protected display state.
- **Integration role:** Bridges guest primary surface updates and cursor commands into host-visible display updates.
- **Risks:** Multi-threaded interactions across Spice/server/io threads; chunk traversal has safety cap and can truncate malformed chains.
- **Study notes:** Read together with `qxl.c` async cookie flow and `ssd.lock` comments for thread model clarity.

### `sources/virtualization-containers/qemu/hw/display/qxl.c`
- **Purpose:** Main QXL PCI device implementation: mode control (VGA/compat/native), memslot management, ring I/O, Spice interface callbacks, migration, and BAR setup.
- **Important symbols/config:** `qxl_modes[]`, IO handlers (`QXL_IO_*`), ring helpers, guest bug reporting, ROM/RAM initializers, async tracking (`current_async`).
- **Dependencies:** VGA core, PCI infra, Spice display APIs, migration VMState, timers/BHs/mutexes, zlib CRC.
- **Integration role:** Central orchestrator between guest driver ABI (QXLRam/QXLRom/rings), Spice worker, and local rendering path.
- **Risks:** High complexity and cross-thread behavior; guest-triggered malformed ring/slot data paths; async IO state machine correctness is critical.
- **Study notes:** Best approached by flow: realize/reset → IO commands → Spice callbacks → migration pre/post load replay.

### `sources/virtualization-containers/qemu/hw/display/qxl.h`
- **Purpose:** Shared QXL declarations: `PCIQXLDevice` state layout, modes/constants, and cross-file function prototypes.
- **Important symbols/config:** `enum qxl_mode`, `QXL_NUM_DIRTY_RECTS`, memslot/guest surface tracking structs, render/spice helper prototypes.
- **Dependencies:** PCI/VGA internals, Spice display interfaces, QEMU threading.
- **Integration role:** Contract binding `qxl.c`, `qxl-render.c`, and `qxl-logger.c`.
- **Risks:** Large mutable shared struct increases coupling; macro correctness matters (`QXL_PAGE_SIZE` macro includes trailing semicolon).
- **Study notes:** Use as the state-field index while navigating qxl source files.

### `sources/virtualization-containers/qemu/hw/display/ramfb-standalone.c`
- **Purpose:** Standalone SysBus wrapper that exposes RAMFB as a display device and optional migratable state carrier.
- **Important symbols/config:** `RAMFBStandaloneState`, `x-migrate` and `use-legacy-x86-rom` properties, `wrapper_ops`.
- **Dependencies:** `ramfb_setup()` / `ramfb_display_update()` APIs from `ramfb.h`, console API, VMState conditional `needed`.
- **Integration role:** Lets RAMFB run independently from other GPU models.
- **Risks:** Thin wrapper with placeholder branch for native-driver path (`if (0)`), so behavior is intentionally narrow.
- **Study notes:** Useful when tracing how generic RAMFB is surfaced as a concrete device type.

### `sources/virtualization-containers/qemu/hw/display/ramfb-stubs.c`
- **Purpose:** Stub implementation used when RAMFB support is unavailable in build config.
- **Important symbols/config:** empty `ramfb_vmstate`, `ramfb_setup()` always errors, `ramfb_display_update()` no-op.
- **Dependencies:** selected via Meson `stub_ss`.
- **Integration role:** Allows callers to compile regardless of `CONFIG_FW_CFG_DMA`, failing cleanly at runtime.
- **Risks:** Runtime error path must be handled by users of `ramfb_setup()`.
- **Study notes:** Standard QEMU stub pattern for feature-gated subsystems.

### `sources/virtualization-containers/qemu/hw/display/ramfb.c`
- **Purpose:** Implements early-boot RAM framebuffer configured through `fw_cfg` (`etc/ramfb`) using guest RAM as scanout.
- **Important symbols/config:** packed `RAMFBCfg` (big-endian fields), `ramfb_fw_cfg_write()`, `ramfb_create_display_surface()`, `ramfb_vmstate`.
- **Dependencies:** fw_cfg DMA availability, physical memory map/unmap APIs, pixman format conversion (`qemu_drm_format_to_pixman`), console surface APIs.
- **Integration role:** Provides firmware/bootloader-visible display before native GPU drivers.
- **Risks:** Strict format/size checks can silently ignore bad configs; relies on guest-provided address/stride correctness.
- **Study notes:** Good example of zero-copy display surface from guest memory with explicit unmap destroy hook.

### `sources/virtualization-containers/qemu/hw/display/sii9022.c`
- **Purpose:** Minimal SiI9022 HDMI bridge emulation sufficient for chip-ID probing and DDC handoff so guest can read EDID.
- **Important symbols/config:** register pointer state (`ptr`, `addr_byte`), DDC request flags (`ddc_req`, `ddc`), key regs `SYS_CTRL_DATA`, `CHIPID`, `INT_STATUS`.
- **Dependencies:** I2C slave framework; instantiates `i2c-ddc` child at address `0x50`; VMState migration of internal flags.
- **Integration role:** Compatibility shim enabling display bring-up paths expecting SiI9022 presence.
- **Risks:** Intentionally hollow; most control writes are acknowledged but ignored, so behavior diverges from full hardware.
- **Study notes:** Clear example of “probe-compatible” device emulation where only boot-critical register semantics are modeled.

