# Research: sources/virtualization-containers/qemu/include/hw/display/imx6ul_lcdif.h

Source group: `group-036380-609bf911d0f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/display/bcm2835_fb.h`
- **Purpose**: Declares Raspberry Pi BCM2835 framebuffer device state/config and helper APIs for sizing/reconfiguration.
- **Important symbols/config**: `BCM2835FBConfig` (resolution, virtual resolution, offsets, `bpp`, base, pixel order/alpha fields), `BCM2835FBState`, `UPPER_RAM_BASE`, `TYPE_BCM2835_FB`; inline helpers `bcm2835_fb_get_pitch()` and `bcm2835_fb_get_size()`.
- **Dependencies**: SysBus/QOM (`SysBusDevice`, `OBJECT_DECLARE_SIMPLE_TYPE`), memory/address-space types, console and IRQ plumbing.
- **Integration role**: Used by mailbox/property interface handling and display update path; bridges guest-programmed FB config to host console memory mapping.
- **Risks**: Arithmetic overflow in pitch/size for large guest values; malformed guest configs (bad `bpp`, offsets) must be sanitized by `bcm2835_fb_validate_config()`.
- **Study notes**: Follow `bcm2835_fb_reconfigure()` and validation implementation to see clamping rules and how `fbsection`/DMA address space are updated.

### `sources/virtualization-containers/qemu/include/hw/display/bochs-vbe.h`
- **Purpose**: Defines Bochs VBE register interface constants plus QEMU PCI-VGA MMIO extension layout.
- **Important symbols/config**: `VBE_DISPI_INDEX_*`, `VBE_DISPI_ID*`, enable flags (`VBE_DISPI_LFB_ENABLED`, `VBE_DISPI_NOCLEARMEM`), max limits (`MAX_XRES/YRES/BPP`), MMIO offsets (`PCI_VGA_*`), endian extension register values.
- **Dependencies**: Pure macro contract header; consumed by VGA device implementations and firmware/guest drivers.
- **Integration role**: Shared ABI surface between guest software and QEMU VGA backends (ISA and PCI variants).
- **Risks**: ABI break if offsets/indexes change; subtle mismatches in endian/MMIO extension handling can break non-x86 guests.
- **Study notes**: Cross-check with device code handling index/data ports and BAR2 map to confirm read-only semantics like `VIDEO_MEMORY_64K`.

### `sources/virtualization-containers/qemu/include/hw/display/dm163.h`
- **Purpose**: State definition for DM163 LED driver emulation with 8x8 RGB matrix visualization.
- **Important symbols/config**: `DM163State` shift registers (`bank0/1_shift_register`), `latched_outputs`, `outputs`, control pins (`sin`, `dck`, `rst_b`, `lat_b`, `selbk`, `en_b`), matrix constants (`RGB_MATRIX_NUM_ROWS/COLS`, `COLOR_BUFFER_SIZE`), persistence buffers.
- **Dependencies**: QOM/qdev device model, IRQ line for serial out, console for rendered matrix.
- **Integration role**: Emulates serial LED driver behavior and renders perceived matrix state in QEMU UI.
- **Risks**: Timing-sensitive pin/clock semantics may be approximated; row persistence simulation can diverge from hardware behavior.
- **Study notes**: Inspect source for edge-trigger behavior on `dck/lat_b` and how `buffer_idx_of_row` + `row_persistence_delay` shape visual output.

### `sources/virtualization-containers/qemu/include/hw/display/dpcd.h`
- **Purpose**: Defines DisplayPort Configuration Data (DPCD) register addresses/bitfields used by DP sink emulation.
- **Important symbols/config**: Revision/link capability fields (`DPCD_REVISION`, `MAX_LINK_RATE`, `MAX_LANE_COUNT`), downstream port capability values, lane status registers (`0x202-0x205`) and done/lock bits.
- **Dependencies**: QOM type declaration (`TYPE_DPCD`, `DPCDState` forward type usage).
- **Integration role**: Common constants for AUX/DP controller models (e.g., Xilinx DP) and emulated sink capability/status reporting.
- **Risks**: Spec-version drift (only 1.0/1.1 constants shown) may limit newer guest expectations; naming typo comments (`DCPD`) hint maintenance debt.
- **Study notes**: Map these macros to concrete DPCD storage/read handlers to verify which bits are static vs dynamically updated during link training.

### `sources/virtualization-containers/qemu/include/hw/display/edid.h`
- **Purpose**: EDID generation and exposure API for display devices.
- **Important symbols/config**: `qemu_edid_info` (vendor/name/serial, physical size, preferred/max modes, refresh), APIs `qemu_edid_generate`, `qemu_edid_size`, `qemu_edid_region_io`, helper `qemu_edid_dpi_to_mm`, property macro `DEFINE_EDID_PROPERTIES`.
- **Dependencies**: Relies on memory-region and object types in implementations; used by display and DDC devices.
- **Integration role**: Central path to build guest-visible monitor identity/timings and publish via I2C-DDC or MMIO-backed EDID regions.
- **Risks**: Invalid vendor/name lengths or inconsistent mode fields can produce non-compliant EDID blobs and guest mode-detection failures.
- **Study notes**: Review checksum/block-generation logic and how defaults are applied when properties are zero.

### `sources/virtualization-containers/qemu/include/hw/display/i2c-ddc.h`
- **Purpose**: Declares a simple I2C slave that returns EDID bytes over DDC.
- **Important symbols/config**: `I2CDDCState` with `I2CSlave` parent, `firstbyte`, register pointer `reg`, embedded `qemu_edid_info`, fixed `edid_blob[128]`, `TYPE_I2CDDC`.
- **Dependencies**: I2C subsystem, EDID helpers, QOM.
- **Integration role**: Plug-in monitor-identification endpoint for GPU/display controllers needing DDC over I2C.
- **Risks**: Fixed 128-byte blob implies base EDID only (no extension blocks) unless implementation layers extra handling.
- **Study notes**: Confirm I2C transaction semantics (offset write then sequential read) and whether hotplug/EDID regeneration is supported.

### `sources/virtualization-containers/qemu/include/hw/display/imx6ul_lcdif.h`
- **Purpose**: State declaration for i.MX6UL LCDIF controller emulation (newer addition, 2026 copyright).
- **Important symbols/config**: `IMX6ULLCDIFState` contains MMIO region, framebuffer section, IRQ, console, frame timer, FB geometry (`fb_base`, `src_width`, `rows`, `src_bpp`), `invalidate`, register array sized by `IMX6UL_LCDIF_REGS_NUM`.
- **Dependencies**: SysBus, QOM, timers, console.
- **Integration role**: SoC display controller model driving periodic frame updates from guest-configured FB registers.
- **Risks**: Register coverage may be partial; timer-driven refresh and invalidation correctness are key for guest UI stability/perf.
- **Study notes**: Check source for register map completeness (`0x230` span), interrupt conditions, and pixel format conversions.

### `sources/virtualization-containers/qemu/include/hw/display/macfb.h`
- **Purpose**: Macintosh framebuffer/card emulation definitions for both SysBus and NuBus variants.
- **Important symbols/config**: `MacfbDisplayType` and `MacFbMode` for monitor/depth/mode metadata; `MacfbState` (VRAM/control regions, palette, geometry/depth/type, registers, VBL timer, IRQ); type declarations for `sysbus-macfb` and `nubus-macfb`.
- **Dependencies**: Memory, IRQ, NuBus, SysBus, console, timers.
- **Integration role**: Shared core state reused by two bus frontends; supports classic Mac display mode behavior and VBL-driven interrupts.
- **Risks**: Mode table/register interpretation bugs can break guest video init; palette/depth handling has high regression risk across legacy modes.
- **Study notes**: Trace mode-selection logic (`mode_ctrl*`, `offset`, `stride`) and VBL timer interrupt cadence vs expected Mac OS behavior.

### `sources/virtualization-containers/qemu/include/hw/display/ramfb.h`
- **Purpose**: Minimal public interface for RAM framebuffer setup/update and migration state.
- **Important symbols/config**: Opaque `RAMFBState`, `ramfb_display_update()`, `ramfb_setup(bool romfile, Error **errp)`, exported `ramfb_vmstate`, and standalone device type name `TYPE_RAMFB_DEVICE`.
- **Dependencies**: Migration VMState framework; console/error types in implementation.
- **Integration role**: Lightweight generic framebuffer often used for firmware/boot displays and simple GPU-less presentation paths.
- **Risks**: Opaque state hides assumptions; migration compatibility relies on stable `ramfb_vmstate`.
- **Study notes**: Inspect `ramfb.c` and `ramfb-standalone.c` for initialization source (ROM/config), dirty tracking, and migration field versioning.

### `sources/virtualization-containers/qemu/include/hw/display/vga.h`
- **Purpose**: Tiny shared VGA globals/type constants for module coordination.
- **Important symbols/config**: `extern bool have_vga`, `enum vga_retrace_method { DUMB, PRECISE }`, `extern vga_retrace_method`, `TYPE_VGA_MMIO`.
- **Dependencies**: None beyond common C/QEMU globals.
- **Integration role**: Lets modules gate VGA-dependent behavior and select retrace emulation policy.
- **Risks**: Global mutable state can create ordering/coupling issues between machine init and display modules.
- **Study notes**: Find write sites for `have_vga`/`vga_retrace_method` to understand machine defaults and CLI/property overrides.

### `sources/virtualization-containers/qemu/include/hw/display/xlnx_dp.h`
- **Purpose**: Full state layout for Xilinx DisplayPort controller model, including video planes, AUX/DDC, DMA, and audio paths.
- **Important symbols/config**: Register-bank offsets/sizes (`CORE/AVBUF/VBLEND/AUDIO`), `XlnxDPState` memory regions and register arrays, planes (`g_plane`, `v_plane`, `bout_plane`), audio buffers (`AUD_CHBUF_MAX_DEPTH`), FIFOs, linked `XlnxDPDMAState`, AUX bus, embedded sink-side components (`DPCDState`, `I2CDDCState`), vblank ptimer.
- **Dependencies**: SysBus, console/pixman surface handling, AUX bus, I2C/DDC, DPCD constants, FIFO, units, DPDMA, audio backend, ptimer, QOM.
- **Integration role**: Composite DP endpoint/controller integrating display scanout, blending, link-side management, and audio output in one device model.
- **Risks**: Complex multi-subsystem synchronization (DMA/video/audio/vblank/AUX); buffer size/index handling and IRQ signaling are high-risk for bugs.
- **Study notes**: Prioritize register write handlers, plane format selection, and audio flow (`audio_data_available`, `byte_left`, `data_ptr`) when reading implementation.

