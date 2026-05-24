# Research: sources/graphics/xserver/hw/xfree86/fbdevhw/fbdevhwstub.c

Source group: `group-022386-6e36e5a5e599`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/hw/xfree86/fbdevhw/README`
- **Purpose:** Describes `fbdevhw` as a Linux framebuffer helper submodule for XFree86/Xorg chipset drivers, analogous to `vgahw`.
- **Important symbols/config:** No code symbols; functional scope is mode save/restore/set, palette updates, and helper hooks into `ScrnInfoRec`.
- **Dependencies:** Linux fbdev stack (`/dev/fb*`, fb ioctls) and consuming Xorg video drivers.
- **Integration role:** Mid-layer between generic drivers and fbdev kernel interfaces; `../drivers/fbdev` is cited as a simple hardware-independent consumer.
- **Risks:** Historical doc only; may not reflect current kernel/Xorg behavior or platform constraints.
- **Study notes:** Use as intent/context, then verify behavior in `fbdevhw.c` and build selection in `meson.build`.

### FILE: `sources/graphics/xserver/hw/xfree86/fbdevhw/fbdevhw.c`
- **Purpose:** Full Linux implementation of the `fbdevhw` module: probing/opening framebuffer devices, mode conversion/validation/set, VT lifecycle, mmap of VRAM/MMIO, palette, DPMS/screen blanking, and weak-hook exports for driver wiring.
- **Important symbols/configuration:**
- `fbdevHWRec` holds device path/fd, mapped memory, `fb_fix_screeninfo`, `fb_var_screeninfo`, saved mode, builtin mode, unsupported-ioctl flags.
- `fbdev_open_pci()` resolves fb node via `/sys/bus/pci/.../graphics/fbN`; `fbdev_open()` handles explicit path/`FRAMEBUFFER`/`/dev/fb0` and intentionally rejects PCI path in that branch.
- Timing/layout converters: `xfree2fbdev_*`, `fbdev2xfree_timing`, `fbdev_modes_equal`.
- Mode pipeline: `fbdevHWSetMode` (`FB_ACTIVATE_TEST` for validation), `fbdevHWModeInit`, `fbdevHWSetVideoModes`, builtin-mode fallback.
- Memory mapping: `fbdevHWMapVidmem`, `fbdevHWMapMMIO`, page alignment via `PAGE_MASK`.
- Power/blanking: `fbdevHWDPMSSet`, `fbdevHWSaveScreen` with retry on `EINTR`/`ERESTART` and feature-disable on unsupported `FBIOBLANK`.
- **Dependencies:** Xorg server internals (`xf86.h`, `xf86Modes.h`, `xf86Pci.h`, colormap/DPMS APIs), Linux syscalls (`open/ioctl/mmap/readlink`), fb ioctl/struct definitions from local `fbpriv.h`.
- **Integration role:** Provides reusable fbdev backend for drivers; exposes direct callback-compatible functions plus `*Weak()` accessors for `ScrnInfoRec` function pointers.
- **Risks:**
- fd leak paths in `fbdev_open()` on early failure after open (e.g., symlink resolution/ioctl error paths return without `close(fd)`).
- Uses legacy fbdev interfaces and local copied headers; potential divergence from modern kernel UAPI.
- MMIO mapping assumes fb and mmio adjacency semantics (`mmap(..., offset=fPtr->fbmem_len)`), which can be fragile across drivers.
- Mode equality is strict; kernel-adjusted timings can reject otherwise usable modes.
- **Study notes:** Track call graph from driver entrypoints (`Probe`/`Init`/`ModeInit`/VT hooks), then verify all error-path resource handling and modern-kernel compatibility assumptions.

### FILE: `sources/graphics/xserver/hw/xfree86/fbdevhw/fbdevhw.h`
- **Purpose:** Public interface for the `fbdevhw` helper module.
- **Important symbols/configuration:**
- Declares framebuffer type constants (`FBDEVHW_PACKED_PIXELS`, etc.).
- Declares full operational API: probe/init, capability getters, mmap/unmap, mode management, palette/DPMS/screen save, and weak hook accessors.
- **Dependencies:** Xorg types (`ScrnInfoPtr`, `DisplayModePtr`, `VisualPtr`, `ScreenPtr`, callback typedefs) and PCI device type.
- **Integration role:** Contract consumed by drivers and/or static server components to bind fbdev-backed operations.
- **Risks:** API surface is broad and C-style; misuse ordering (init before map/mode ops) can cause runtime failures.
- **Study notes:** Pair each declaration with implementation or stub counterpart to understand platform behavior differences.

### FILE: `sources/graphics/xserver/hw/xfree86/fbdevhw/fbdevhwstub.c`
- **Purpose:** Non-Linux/static-server fallback stubs when fbdev is unavailable.
- **Important symbols/configuration:** Mirrors full API but returns failure/null/no-op; logs explicit error in `fbdevHWInit`.
- **Dependencies:** Xorg core headers and `fbdevhw.h` ABI.
- **Integration role:** Keeps link-time/API compatibility on unsupported platforms while making runtime failure explicit.
- **Risks:** Callers must handle negative/null returns robustly; otherwise downstream crashes are possible (intentionally “spectacular” `-1` line length comment).
- **Study notes:** Useful for identifying required error handling in consumers; any caller assuming success is a portability bug.

### FILE: `sources/graphics/xserver/hw/xfree86/fbdevhw/fbpriv.h`
- **Purpose:** Local copy of historical Linux framebuffer UAPI definitions (`linux 2.2.4` era), trimmed for userspace use.
- **Important symbols/configuration:**
- ioctl constants (`FBIOGET/PUT_*`, `FBIOPAN_DISPLAY`, `FBIOBLANK`), framebuffer types/visuals/accel enums.
- Core structs: `fb_fix_screeninfo`, `fb_var_screeninfo`, `fb_cmap`, plus cursor-related preliminary structs/constants.
- **Dependencies:** `asm/types.h`; consumed directly by `fbdevhw.c`.
- **Integration role:** Decouples module from system `<linux/fb.h>` include/version mismatches by pinning expected ABI declarations in-tree.
- **Risks:**
- Potential drift from current kernel headers and semantics.
- Legacy field typing (e.g., pointer-typed physical addresses) may be architecture-sensitive.
- Duplicated UAPI definitions increase maintenance burden and mismatch risk.
- **Study notes:** Compare against target kernel’s `<linux/fb.h>` when debugging ioctl/struct incompatibilities.

### FILE: `sources/graphics/xserver/hw/xfree86/fbdevhw/meson.build`
- **Purpose:** Build/install rules for `fbdevhw`.
- **Important symbols/configuration:**
- Linux builds `fbdevhw.c`; non-Linux builds `fbdevhwstub.c`.
- Produces shared module `fbdevhw`, links with `xorg_server`, installs to `module_dir`.
- Installs SDK header `fbdevhw.h` and man page (`fbdevhw.4` via configured template).
- **Dependencies:** Meson variables (`inc`, `xorg_inc`, `common_dep`, `xorg_c_args`, `module_dir`, `xorgsdkdir`, `manpage_config`).
- **Integration role:** Encodes platform split and ensures both runtime module and developer-facing headers/docs are shipped.
- **Risks:** Platform gate is coarse (`host_machine.system() == 'linux'`); cross-build or nonstandard Linux-like targets may get wrong implementation.
- **Study notes:** Confirm packaging includes module + header + man page, since consumers may rely on installed SDK header.

