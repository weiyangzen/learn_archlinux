# Research: sources/graphics/xserver/hw/xfree86/vgahw/vgaHWmodule.c

Source group: `group-022412-852b472c2118`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/vgahw/meson.build`

- **Purpose**: Builds the `vgahw` Xorg video-driver helper as a loadable shared module and installs its public header.
- **Important symbols/config**:
  - `shared_module('vgahw', ['vgaHW.c', 'vgaHWmodule.c'], ...)`
  - Uses `common_dep`, `xorg_c_args`, includes `inc` and `xorg_inc`.
  - Installs module into `module_dir`.
  - `install_data('vgaHW.h', install_dir: xorgsdkdir)` exposes SDK header to other drivers.
- **Dependencies**: Build-time coupling to common Xorg Meson variables (`common_dep`, include dirs, ABI/compiler flags).
- **Integration role**: Packaging boundary for VGA helper APIs used by legacy/low-level Xorg video drivers.
- **Risks**:
  - ABI mismatch risk if module versioning/header consumers diverge.
  - Header install path means external consumers may compile against symbols that differ across server versions.
- **Study notes**:
  - Check top-level Meson for how `module_dir` and `xorgsdkdir` are versioned.
  - Validate whether `common_dep` pulls PCI access libs needed by `vgaHW.c`.

## `sources/graphics/xserver/hw/xfree86/vgahw/vgaHW.c`

- **Purpose**: Core VGA hardware abstraction/utility layer: register I/O, mode save/restore, font/text plane save/restore, colormap handling, DPMS, DDC speed tweaks, and legacy clock probing.
- **Important symbols/config**:
  - Private storage: `vgaHWPrivateIndex`, `VGAHWPTR` indirection.
  - Two access backends:
    - Port I/O backend via `vgaHWSetStdFuncs()` (`pci_io_read8/write8`, `pci_legacy_open_io`).
    - MMIO backend via `vgaHWSetMmioFuncs()` (`MMIO_IN8/OUT8`, `MMIOBase/MMIOOffset`).
  - State operations:
    - `vgaHWSave()` / `vgaHWRestore()` with flags `VGA_SR_MODE`, `VGA_SR_FONTS`, `VGA_SR_CMAP`.
    - Font/text plane preservation uses `SAVE_TEXT`, `SAVE_FONT1`, `SAVE_FONT2`, `TEXT_AMOUNT`, `FONT_AMOUNT`.
  - Mode programming:
    - `vgaHWInit()` fills `vgaRegRec` from `DisplayModePtr` timing and depth.
    - Overscan/KGA compatibility helpers: `vgaHWHBlankKGA()`, `vgaHWVBlankKGA()`.
  - Resource lifecycle:
    - `vgaHWGetHWRec()` allocates per-screen struct + default regs.
    - `vgaHWFreeHWRec()` closes IO/maps/frees buffers.
    - `vgaHWMapMem()`/`vgaHWUnmapMem()` map legacy VGA window (`0xA0000`, 64 KiB default).
  - Display management:
    - `vgaHWProtect`, `vgaHWBlankScreen`, `vgaHWDPMSSet`, `vgaHWHandleColormaps`.
  - DDC/clock legacy:
    - `vgaHWddc1SetSpeed()` fast/slow register retiming for EDID reads.
    - `xf86GetClocks()` legacy vertical-sync counting clock estimation.
- **Dependencies**:
  - Xorg server internals (`ScrnInfoPtr`, `DisplayModePtr`, colormap/DPMS/DDC helpers).
  - PCI/legacy VGA I/O APIs (`pci_io_*`, `pci_device_map_legacy`, `pci_device_unmap_legacy`).
  - Compiler/MMIO macros and xf86 option/logging infrastructure.
- **Integration role**:
  - Shared low-level substrate for multiple video drivers that still need VGA-compatible bring-up/restore paths.
  - Centralizes fragile register sequencing and palette/attribute flip-flop handling.
- **Risks**:
  - Hardware-facing race/timing fragility (attribute flip-flop, DAC delays, reset sequencing).
  - Legacy assumptions (ET4000 colormap fallback, KGA behavior) may be wrong on unusual VGA clones.
  - Partial DPMS support: generic path only fully supports On/Off semantics.
  - Memory/cleanup correctness depends on balanced map/unmap and ddc fast/slow pairing.
  - `xf86GetClocks()` is heuristic and timeout-driven; can return invalid clocks on nonconforming hardware.
- **Study notes**:
  - Trace call sites of `vgaHWSetStdFuncs` vs `vgaHWSetMmioFuncs` per driver.
  - Audit transitions that temporarily force color IO base (`VGA_IOBASE_COLOR`) during save/restore.
  - Review interaction between `ShowOverscan` option, DAC init, and KGA blank-end fixes.

## `sources/graphics/xserver/hw/xfree86/vgahw/vgaHW.h`

- **Purpose**: Public interface for the `vgahw` module: register constants, data structures, flags/macros, and exported function prototypes.
- **Important symbols/config**:
  - Port/register constants (`VGA_*`, `VGA_IOBASE_*`, offsets).
  - Core structs:
    - `vgaRegRec`: register arrays + DAC + per-block register counts.
    - `vgaHWRec`: mapped memory, IO/MMIO function pointers, saved state buffers, palette/DDC/device handles.
  - Access/utility macros:
    - `VGAHWPTR(p)`, `DACDelay(hw)`, `OVERSCAN`, KGA flags, save/restore flags.
  - Public API prototypes for setup, save/restore, colormaps, DDC, clock probing.
- **Dependencies**:
  - X server core headers (`scrnintstr.h`, `xf86str.h`, `xf86DDC.h`, DPMS constants, PCI structs).
- **Integration role**:
  - Contract consumed by video drivers and possibly external modules built against Xorg SDK headers.
- **Risks**:
  - ABI sensitivity: struct layout and function signatures must stay compatible with compiled drivers.
  - Exposes many hardware-level details; misuse by drivers can break mode restore or power handling.
- **Study notes**:
  - Compare exported prototypes with actual symbol visibility from module build/link.
  - Track which fields in `vgaHWRec` are expected to be driver-set (`MMIOBase`, `MapPhys`, etc.) vs internally managed.

## `sources/graphics/xserver/hw/xfree86/vgahw/vgaHWmodule.c`

- **Purpose**: Xorg module metadata declaration for `vgahw`.
- **Important symbols/config**:
  - `XF86ModuleVersionInfo VersRec`:
    - module name `vgahw`, version `0.1.0`
    - ABI class/version: `ABI_CLASS_VIDEODRV` / `ABI_VIDEODRV_VERSION`
    - binds to `XORG_VERSION_CURRENT`.
  - Exported entry: `_X_EXPORT XF86ModuleData vgahwModuleData`.
- **Dependencies**:
  - `xf86Module.h` module loader/types.
- **Integration role**:
  - Enables runtime discovery/loading and ABI gate checks by Xorg module loader.
- **Risks**:
  - ABI/version metadata mismatch can prevent module loading.
- **Study notes**:
  - If debugging load failures, inspect this metadata against server ABI at runtime (`Xorg.0.log`).

