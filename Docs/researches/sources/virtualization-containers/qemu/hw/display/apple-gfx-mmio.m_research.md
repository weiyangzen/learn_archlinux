# Research: sources/virtualization-containers/qemu/hw/display/apple-gfx-mmio.m

Source group: `group-036234-865043fb2eb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/display/Kconfig`
- **Purpose:** Build-time feature switches for QEMU display devices and shared display subsystems.
- **Important symbols/config:** `VGA*` variants, `QXL`, `VIRTIO_GPU/VIRTIO_VGA`, `BOCHS_DISPLAY`, `ATI_VGA`, `ARTIST`, `FRAMEBUFFER`, `EDID`, `DDC`, Apple PVG selectors (`MAC_PVG_MMIO`, `MAC_PVG_PCI`).
- **Dependencies:** Heavy `depends on`/`select` wiring (`PCI`, `I2C`, `SPICE`, `PIXMAN`, `VIRTIO`, `VHOST_USER`, `NUBUS`, `AARCH64`).
- **Integration role:** Defines which display models are compiled/enabled by board defaults; also ensures helper subsystems (EDID/DDC/framebuffer) are pulled in.
- **Risks:** `select` chains can silently enable subsystems; defaults vary by machine class (`PCI_DEVICES`, `PC_PCI`, `MIPS`), so test matrix differs by target.
- **Study notes:** Trace a device from `Kconfig` symbol to its `TypeInfo` registration in `hw/display/*.c`.

### `sources/virtualization-containers/qemu/hw/display/acpi-vga-stub.c`
- **Purpose:** Stub implementation of `build_vga_aml`.
- **Important symbols/config:** Empty `build_vga_aml(AcpiDevAmlIf *adev, Aml *scope)`.
- **Dependencies:** Includes ACPI AML interface and VGA internals but does no AML emission.
- **Integration role:** Link-time fallback when full VGA ACPI AML generation is not used.
- **Risks:** Guests get no VGA power-state AML methods from this unit.
- **Study notes:** Compare call-site selection against `acpi-vga.c` to see when stub is compiled in.

### `sources/virtualization-containers/qemu/hw/display/acpi-vga.c`
- **Purpose:** Emit ACPI AML power-state methods for VGA devices.
- **Important symbols/config:** `build_vga_aml`; `_S1D`, `_S2D`, `_S3D`; `qxl-vga` dynamic type check sets `_S3D=3`, otherwise `0`.
- **Dependencies:** ACPI AML builder APIs; QOM `object_dynamic_cast`.
- **Integration role:** Injected into ACPI tables for VGA devices so guest OS has device sleep-state descriptors.
- **Risks:** Behavior is intentionally minimal; only QXL gets special `_S3D`.
- **Study notes:** Follow how `build_vga_aml` is called in ACPI table construction paths.

### `sources/virtualization-containers/qemu/hw/display/apple-gfx-mmio.m`
- **Purpose:** Apple ParavirtualizedGraphics device as a SysBus/MMIO model (arm64-oriented).
- **Important symbols/config:** `AppleGFXMMIOState`, second MMIO window `iomem_iosfc`, dual IRQs (`irq_gfx`, `irq_iosfc`), `apple_iosfc_ops`, `apple_gfx_prepare_iosurface_host_device`.
- **Dependencies:** Shared core (`apple-gfx.h/.m`), ObjC `ParavirtualizedGraphics.framework`, libdispatch, QEMU AIO/BH/RCU/memory APIs.
- **Integration role:** Extends common Apple GFX with IOSurface host-device mapping/unmapping and interrupt bridge via callbacks.
- **Risks:** Sync waits around async dispatch (`AIO_WAIT_WHILE`) can stall if callback path regresses; map/unmap refcount correctness is critical.
- **Study notes:** Track MMIO call path `iosfc_read/write -> dispatch -> completion` and verify lock/BQL assumptions.

### `sources/virtualization-containers/qemu/hw/display/apple-gfx-pci.m`
- **Purpose:** Apple ParavirtualizedGraphics PCI endpoint variant (x86-focused).
- **Important symbols/config:** `AppleGFXPCIState`, `apple_gfx_pci_option_rom_path`, MSI setup (`msi_init`, `msi_notify`), BAR registration (`PG_PCI_BAR_MMIO`).
- **Dependencies:** PCI core + MSI APIs; ObjC PVG framework; shared Apple GFX common code.
- **Integration role:** Wraps common PVG engine in PCI transport, publishes ROM path from framework, forwards framework interrupts to MSI vectors.
- **Risks:** MSI-only notification path here; option ROM path initialization timing is intentionally deferred to avoid pre-fork ObjC execution.
- **Study notes:** Read with `apple-gfx.m` to separate transport-specific logic from shared rendering/memory logic.

### `sources/virtualization-containers/qemu/hw/display/apple-gfx.h`
- **Purpose:** Shared types/state/prototypes for Apple GFX MMIO and PCI variants.
- **Important symbols/config:** `AppleGFXState`, `AppleGFXDisplayMode`, type names `TYPE_APPLE_GFX_MMIO/PCI`, property descriptor `qdev_prop_apple_gfx_display_mode`.
- **Dependencies:** QEMU memory, qdev properties, surface/console types, ObjC forward declarations (`PGDevice`, `PGDisplay`, Metal protocols).
- **Integration role:** Contract layer between variant transports and common implementation.
- **Risks:** Mixed synchronization model documented in struct comments (mutex/BQL/atomic); misuse can cause race bugs.
- **Study notes:** Use field comments as authoritative thread-safety map.

### `sources/virtualization-containers/qemu/hw/display/apple-gfx.m`
- **Purpose:** Core Apple PVG implementation: MMIO handlers, task memory mapping, rendering pipeline, cursor handling, display-mode property parsing.
- **Important symbols/config:** `apple_gfx_common_init/realize`, `apple_gfx_host_ptr_for_gpa_range`, `PGTask_s`, `apple_gfx_task_map_memory`, `apple_gfx_render_new_frame`, `qdev_prop_apple_gfx_display_mode`.
- **Dependencies:** QEMU DMA/memory/address-space APIs, migration blocker API, Metal + PVG framework + dispatch + Mach VM (`mach_vm_remap`), console APIs.
- **Integration role:** Shared engine used by both MMIO and PCI wrappers; owns device<->guest memory bridge and frame production.
- **Risks:** Migration explicitly blocked; Mach-VM remap assertions can hard-fail; async callback/BQL interactions are deadlock-sensitive; frame dropping logic (`pending_frames`) may hide overload symptoms.
- **Study notes:** Start from `apple_gfx_common_realize`, then follow callback registration (`desc.*Handler`) and memory mapping lifecycle.

### `sources/virtualization-containers/qemu/hw/display/artist.c`
- **Purpose:** Emulation of HP Artist graphics hardware (sysbus framebuffer-style device).
- **Important symbols/config:** `ARTISTState`, large register enum (`artist_reg_t`), raster ops (`artist_rop8`), block move/fill/line/font paths, cursor composition, VMState.
- **Dependencies:** QEMU sysbus/memory/console/framebuffer/migration infrastructure.
- **Integration role:** Provides legacy HPPA graphics model with VRAM/register MMIO, dirty tracking, cursor, and 2D primitives.
- **Risks:** Many unsupported/unimplemented paths logged only (`LOG_UNIMP`); manual byte-lane combine helpers are fragile; behavior includes hardware-guess workarounds.
- **Study notes:** Build a register-to-operation map from `artist_reg_write` first; that is the execution hub.

### `sources/virtualization-containers/qemu/hw/display/ati.c`
- **Purpose:** Main ATI Rage128/RV100 VGA device model (PCI + VGA + MMIO regs + partial 2D).
- **Important symbols/config:** `ATIVGAState`, mode switch (`ati_vga_switch_mode`), MMIO dispatcher (`ati_mm_read/write`), cursor paths, DDC via bitbang I2C, VBlank IRQ timer.
- **Dependencies:** VGA core (`vga_int`, VBE ioports), PCI, i2c-ddc, ATI register tables, 2D helpers (`ati_2d_blt`, host-data functions).
- **Integration role:** Central control plane for ATI emulation; translates register writes into VGA mode, blits, cursor, IRQ, DDC behavior.
- **Risks:** File explicitly states incomplete hardware coverage; many registers ignored/no-op; guest compatibility depends on limited implemented subset.
- **Study notes:** Focus on write-trigger registers (`DP_*`, `DST_*`, `CRTC_*`, cursor regs) and where they call into rendering paths.

### `sources/virtualization-containers/qemu/hw/display/ati_2d.c`
- **Purpose:** ATI 2D acceleration operations and HOST_DATA blit flow.
- **Important symbols/config:** `ATI2DCtx`, `setup_2d_blt_ctx`, `ati_2d_do_blt`, ROP3 support (`SRCCOPY`, `PATCOPY`, `BLACKNESS`, `WHITENESS`), `ati_host_data_flush/finish`.
- **Dependencies:** ATI state/registers, QEMU rect utilities, pixel ops, optional pixman acceleration (`CONFIG_PIXMAN`).
- **Integration role:** Called from `ati.c` when drawing-engine registers define a blit; handles clipping, directionality, host-data expansion, dirty marking.
- **Risks:** Partial ROP coverage; 24bpp limits on some operations; bounds checks reject out-of-VRAM cases rather than emulating wrap/tiling details.
- **Study notes:** Track `dp_mix`, `dp_datatype`, `dp_cntl`, `src/dst pitch+offset` to predict blit behavior.

### `sources/virtualization-containers/qemu/hw/display/ati_dbg.c`
- **Purpose:** Debug register-name lookup table for ATI MMIO tracing.
- **Important symbols/config:** `ati_reg_names[]`, `ati_reg_name(int)`; gated by `DEBUG_ATI`.
- **Dependencies:** `ati_int.h`; compile-time macro controls inclusion.
- **Integration role:** Improves trace readability in `ati.c` by mapping numeric offsets to symbols.
- **Risks:** Table drift risk if register set evolves and list is not updated.
- **Study notes:** Useful as a quick index of expected MMIO offsets during trace analysis.

### `sources/virtualization-containers/qemu/hw/display/ati_int.h`
- **Purpose:** Internal ATI device definitions and cross-file API.
- **Important symbols/config:** `ATIVGARegs`, `ATIHostDataState`, `ATIVGAState`, device IDs, aperture sizes, function prototypes for 2D/host-data helpers.
- **Dependencies:** PCI/VGA/timer/bitbang-i2c/i2c-ddc/QOM headers.
- **Integration role:** Shared structural contract for `ati.c`, `ati_2d.c`, `ati_dbg.c`.
- **Risks:** State packing choices directly affect behavior/migration expectations in code that reads/writes these fields.
- **Study notes:** Use this header as canonical map of mutable device state before reading implementation files.

### `sources/virtualization-containers/qemu/hw/display/ati_regs.h`
- **Purpose:** ATI register offsets and bitfield constants for Rage128/Radeon-style MMIO programming model.
- **Important symbols/config:** Address map (`MM_INDEX`, `CRTC_*`, `DP_*`, `HOST_DATA*`, etc.), control bits (CRTC, DAC, IRQ, DP/ROP).
- **Dependencies:** Included by ATI emulation units.
- **Integration role:** Encodes hardware ABI used by guest drivers and by emulator register decode.
- **Risks:** Misdefined constants can silently break guest driver interactions.
- **Study notes:** Keep this open while reading `ati_mm_read/write`; almost every case maps directly to these defines.

### `sources/virtualization-containers/qemu/hw/display/bcm2835_fb.c`
- **Purpose:** Raspberry Pi framebuffer/mailbox display emulation.
- **Important symbols/config:** `BCM2835FBState`, mailbox registers (`MBOX_AS_DATA/PENDING`), config validation/reconfigure, `draw_line_src16` conversion path.
- **Dependencies:** DMA address space access, mailbox definitions, QEMU framebuffer/console/migration APIs.
- **Integration role:** Consumes guest mailbox FB config structs, updates emulated framebuffer geometry/base/pitch, renders into QEMU console.
- **Risks:** Pixel conversion is per-pixel and palette fetches are memory reads; performance-sensitive at high resolutions; config clipping can mask guest bugs.
- **Study notes:** Read `bcm2835_fb_mbox_push` and `bcm2835_fb_validate_config` first for guest-visible semantics.

### `sources/virtualization-containers/qemu/hw/display/bochs-display.c`
- **Purpose:** PCI Bochs/QEMU display adapter with VBE-like registers and linear VRAM scanout.
- **Important symbols/config:** `BochsDisplayState`, VBE register array `vbe_regs`, QEXT byte-order register, `bochs_display_get_mode`, optional EDID region.
- **Dependencies:** PCI device core, bochs-vbe constants, EDID generation, pixman surface formats, dirty bitmap snapshot APIs.
- **Integration role:** Simple modern-ish framebuffer device used by generic guests/firmware (`vgabios-bochs-display.bin`).
- **Risks:** Mode validation is strict (min dimensions, VRAM bounds); unsupported BPP/modes silently result in no active display.
- **Study notes:** Mode derivation in `bochs_display_get_mode` is key to debugging blank screen issues.

### `sources/virtualization-containers/qemu/hw/display/cg3.c`
- **Purpose:** Sun cgthree framebuffer device emulation with palette DAC and optional VSYNC interrupt signaling.
- **Important symbols/config:** `CG3State`, DAC regs (`CG3_REG_BT458_*`), FBC control/status regs, palette arrays `r/g/b`, FCode ROM loading.
- **Dependencies:** SysBus, RAM/MMIO regions, BIOS loader, QEMU console dirty tracking, VMState migration.
- **Integration role:** Legacy SPARC display path with VRAM + register windows + PROM region.
- **Risks:** Register coverage is partial; unsupported accesses log `LOG_UNIMP`; palette writes force full redraw.
- **Study notes:** Start at `cg3_reg_write` for DAC/state behavior, then `cg3_update_display` for scanout and interrupt side effects.

