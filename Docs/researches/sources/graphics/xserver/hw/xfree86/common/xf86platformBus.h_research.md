# Research: sources/graphics/xserver/hw/xfree86/common/xf86platformBus.h

Source group: `group-022373-1dc524e2432b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xfree86/common/xf86fbman.c`
- **Purpose:** Implements the XFree86 offscreen framebuffer memory manager: a public dispatch layer plus a concrete region/linear allocator.
- **Important symbols/config:**
  - Global private keys: `xf86FBManagerKeyRec` (API dispatch), `xf86FBScreenKeyRec` (per-screen manager state).
  - Core state: `FBManager` (`InitialBoxes`, `FreeBoxes`, `UsedAreas`, `LinearAreas`, callbacks, `CloseScreen` hook).
  - Public API wrappers: `xf86AllocateOffscreenArea/Linear`, `xf86Free*`, `xf86Resize*`, `xf86QueryLargest*`, `xf86PurgeUnlockedOffscreenAreas`.
  - Init paths: `xf86InitFBManager`, `xf86InitFBManagerArea`, `xf86InitFBManagerRegion`, `xf86InitFBManagerLinear`.
- **Dependencies:** X server `dix` private storage, Region API (`RegionSubtract/Union/Append/Validate`), screen lifecycle hooks, `ScrnInfoRec` geometry (`virtualX/Y`, `displayWidth`).
- **Integration role:** Central allocator for pixmap cache/offscreen allocations used by 2D/video paths; exposes pluggable manager funcs while shipping a default implementation.
- **Risks/edge cases:**
  - `localResizeOffscreenLinear` has `/* TODO!!!! resize the linear area */` for non-XY linear allocations (feature gap).
  - `localRegisterFreeBoxCallback`: if second realloc (`devPrivates`) fails after callback array realloc succeeded, state is partially updated.
  - Heavily mutable linked-list/region logic; callback-triggered side effects can be subtle.
- **Study notes:** Track two allocation planes separately: XY region allocator vs linear heap; note fallback from linear to XY and wrapper callbacks (`LinearRemoveCBWrapper`).

### `sources/graphics/xserver/hw/xfree86/common/xf86fbman.h`
- **Purpose:** Public API/contracts for framebuffer offscreen manager.
- **Important symbols/config:**
  - Preference/priority enums-as-macros: `FAVOR_*`, `PRIORITY_*`.
  - Data structs: `FBArea`, `FBLinear`.
  - Vtable: `FBManagerFuncs` (area + linear alloc/free/resize/query + purge + callback registration).
  - Exported init/allocation/query APIs.
- **Dependencies:** `scrnintstr.h`, `regionstr.h`, Xorg export macros.
- **Integration role:** Interface boundary used by drivers and core code to consume offscreen memory services.
- **Risks/edge cases:** Header typo `xf86InitFBManagerArea(..., int PixalArea, ...)` (name mismatch only, but easy to propagate confusion).
- **Study notes:** Read alongside `xf86fbman.c` to map each exported function to implementation behavior.

### `sources/graphics/xserver/hw/xfree86/common/xf86noBus.c`
- **Purpose:** Minimal “no bus” entity claiming helper.
- **Important symbols/config:** `xf86ClaimNoSlot` allocates entity with `BUS_NONE`, binds driver/device, marks active/inUse.
- **Dependencies:** Entity allocation helpers and global entity table (`xf86AllocateEntity`, `xf86Entities`, `xf86AddDevToEntity`).
- **Integration role:** Supports drivers/devices that are not associated with PCI/SBUS/platform buses.
- **Risks/edge cases:** `chipset` parameter is ignored and `p->chipset` is set to `0`.
- **Study notes:** This is intentionally tiny; behavior mirrors PCI/SBUS claim flow but without bus identity checks.

### `sources/graphics/xserver/hw/xfree86/common/xf86pciBus.c`
- **Purpose:** PCI discovery, matching, slot claiming, config matching, and driver selection glue.
- **Important symbols/config:**
  - Class filters: `PCIINFOCLASSES`, `PCIALWAYSPRINTCLASSES`, `IS_VGA`.
  - Global state: `pciSlotClaimed`, `xf86IsolateDevice`, `primaryBus` interactions.
  - Major flows: `xf86PciProbe`, `xf86PciAddMatchingDev`, `xf86PciProbeDev`, `xf86MatchPciInstances`.
  - Driver mapping helpers: `xf86VideoPtrToDriverList`, Linux `xf86MatchDriverFromFiles`.
- **Dependencies:** `libpciaccess`, xorg entity/config machinery, driver `supported_devices`, `xorg.conf` device sections.
- **Integration role:** Main PCI bus backend feeding both autoconfig and explicit config probe paths.
- **Risks/edge cases:**
  - Legacy parsing (`xf86ParsePciBusString`) encodes domain into `bus` via `<< 8`; consumers must be consistent.
  - Linux `xchomp` checks `line[len - 1]` before `len > 0`, unsafe when `len == 0`.
  - File-based driver matching (`*.ids`) is heuristic and can diverge from symbol-based matching.
- **Study notes:** `xf86MatchPciInstances` is the most complex function; study in phases: detect -> attach Device sections -> validate chipset overrides -> claim entities.

### `sources/graphics/xserver/hw/xfree86/common/xf86pciBus.h`
- **Purpose:** Public declarations/macros for PCI bus subsystem.
- **Important symbols/config:** Probe/match/config API prototypes, `MATCH_PCI_DEVICES` macro, driver-list helpers.
- **Dependencies:** `xf86MatchDrivers.h`, `pci_device` types.
- **Integration role:** Cross-module contract used by common bus logic and platform integration.
- **Risks/edge cases:** `MATCH_PCI_DEVICES` compares domain/bus/dev/func only; assumes identical identity semantics across call sites.
- **Study notes:** Use as quick index into `xf86pciBus.c` entrypoints.

### `sources/graphics/xserver/hw/xfree86/common/xf86platformBus.c`
- **Purpose:** Platform-bus device management (hotplug-style DRM/platform devices), OutputClass matching, probing/claiming, GPU screen add/remove.
- **Important symbols/config:**
  - Global arrays/counters: `xf86_platform_devices`, `xf86_num_platform_devices`, `platformSlotClaimed`.
  - Device record ops: `xf86_add_platform_device`, `xf86_remove_platform_device`, `xf86_find_platform_device_by_devnum`.
  - Probe/match flows: `xf86platformProbe`, `xf86platformProbeDev`, `xf86PlatformMatchDriver`, `probeSingleDevice`, `doPlatformProbe`.
  - Runtime hotplug: `xf86platformAddDevice`, `xf86platformRemoveDevice`, `xf86platformVTProbe`.
- **Dependencies:** `XSERVER_PLATFORM_BUS`, `libpciaccess`, config OutputClass structures, logind FD handling, RandR GPU attach APIs.
- **Integration role:** Bridges OS-discovered devices to Xorg entities/screens, including multi-GPU auto-add/bind behavior.
- **Risks/edge cases:**
  - Many policy branches (PrimaryGPU, seat0/non-seat0 fallbacks, special DRM driver names) can produce non-obvious device selection.
  - Dynamic add/remove path touches screen lifecycle and RandR; failure cleanup paths are intricate.
- **Study notes:** First map lifecycle: discover -> primary selection -> driver probe -> optional hotplug add/remove -> VT reprobe.

### `sources/graphics/xserver/hw/xfree86/common/xf86platformBus.h`
- **Purpose:** Platform bus API/types plus compatibility attribute helpers.
- **Important symbols/config:**
  - `struct xf86_platform_device` and flags (`XF86_PDEV_UNOWNED`, `XF86_PDEV_SERVER_FD`, `XF86_PDEV_PAUSED`).
  - APIs for probing, GPU add/remove, OutputClass option merging, bus-ID checks.
  - External-build legacy attribute macros and typed accessor macros (`xf86_get_platform_device_attrib/int_attrib`).
- **Dependencies:** `hotplug.h`, optional `XSERVER_PLATFORM_BUS`.
- **Integration role:** Shared header for server internals and external consumers requiring platform-device attribute access.
- **Risks/edge cases:** Macro type-check tricks are compile-time only and can be brittle in nonstandard toolchains.
- **Study notes:** The `#ifdef XSERVER_PLATFORM_BUS` split is important for understanding no-op fallbacks.

### `sources/graphics/xserver/hw/xfree86/common/xf86sbusBus.c`
- **Purpose:** SBUS-specific probe/match/claim/config path and SBUS colormap handling.
- **Important symbols/config:**
  - Probe path: `xf86SbusProbe`, `CheckSbusDevice`, PROM augmentation via `sparcProm*`.
  - Matching/claiming: `xf86MatchSbusInstances`, `xf86ClaimSbusSlot`, `xf86CheckSbusSlot`.
  - Utilities: `xf86SbusUseBuiltinMode`, entity lookup helpers, SBUS bus-string parsing.
  - Palette private: `sbusPaletteKeyRec`, `xf86SbusHandleColormaps`.
- **Dependencies:** SPARC/SBUS OS ioctls (`FBIO*`), PROM interface, Xorg entity/config core.
- **Integration role:** Legacy architecture backend for Sun SBUS graphics devices, including fallback built-in mode and colormap restore on close.
- **Risks/edge cases:**
  - Architecture-specific code paths and ioctls are hard to test on non-SPARC environments.
  - Bus ID parsing supports multiple formats (`fbN`, `nameN`, PROM path), increasing ambiguity/maintenance burden.
- **Study notes:** Understand dual identification sources: `/dev/fb*` probing plus PROM node enrichment.

### `sources/graphics/xserver/hw/xfree86/common/xf86sbusBus.h`
- **Purpose:** SBUS constants, structures, and exported APIs.
- **Important symbols/config:** SBUS device IDs, `sbusDevice`/`sbus_devtable`, PROM helper exports, mapping/cursor/colormap APIs.
- **Dependencies:** `xf86str.h` and SBUS/PROM implementation units.
- **Integration role:** Public SBUS contract for drivers and common bus code.
- **Risks/edge cases:** Large API surface with many platform-specific functions can drift from active usage.
- **Study notes:** Pair with `xf86Sbus.h` and PROM implementation files for full device-table + node mapping context.

### `sources/graphics/xserver/hw/xfree86/common/xf86str.h`
- **Purpose:** Core public XFree86 data types and driver-facing ABI structures.
- **Important symbols/config:**
  - Fundamental records: `DriverRec`, `ScrnInfoRec`, `GDevRec`, `BusRec`, `PciChipsets`, mode/gamma/range structs.
  - Bus type enum (`BUS_PCI`, `BUS_SBUS`, `BUS_PLATFORM`, etc.).
  - Driver callbacks (`Probe`, `PreInit`, `ScreenInit`, power/video hooks, `driverFunc` ops like `SUPPORTS_SERVER_FDS`).
- **Dependencies:** Core DIX/MI headers, display mode and module/option systems.
- **Integration role:** Central ABI contract between Xorg core and video drivers.
- **Risks/edge cases:**
  - ABI-sensitive; field ordering and semantics are compatibility-critical.
  - `memType` special-case for PowerPC mixed-width environments reflects portability pitfalls.
- **Study notes:** Treat as reference schema; bus and probing files largely populate or consume these structures.

### `sources/graphics/xserver/hw/xfree86/common/xf86xv.c`
- **Purpose:** DDX-side XVideo (Xv) integration: adaptor init, port lifecycle, clip/reput logic, VT/screen hook wrapping, helper blit/clip utilities.
- **Important symbols/config:**
  - Private keys: `XF86XVWindowKeyRec`, `XF86XVScreenPrivateKey`, offscreen image private key.
  - Entrypoints: `xf86XVScreenInit`, generic adaptor registration/listing, offscreen image register/query.
  - Core behavior: reput/reget paths (`xf86XVReputVideo`, `xf86XVRegetVideo`, `xf86XVReputImage`), window enlist/remove, clip tracking.
  - Hook wrapping: replaces `DestroyWindow`, `WindowExposures`, `ClipNotify`, `CloseScreen`, and ScrnInfo VT/frame callbacks.
- **Dependencies:** Xv DIX (`xvdix.h`), Region/window/GC internals, X server resource system.
- **Integration role:** Converts driver-provided `XF86VideoAdaptorRec` callbacks into live Xv adaptors with robust clipping and screen lifecycle behavior.
- **Risks/edge cases:**
  - Heavy statefulness per-port/per-window; stale clip/composite clip ownership bugs are easy to introduce.
  - Many paths intentionally return `Success` while VT is inactive (`!vtSema`), requiring drivers to handle deferred visibility correctly.
- **Study notes:** Trace one end-to-end path (`PutVideo` -> enlist -> copy clip -> reput -> stop/reput on clip changes) to understand the model.

### `sources/graphics/xserver/hw/xfree86/common/xf86xv.h`
- **Purpose:** Public XFree86 Xv API for drivers.
- **Important symbols/config:**
  - Feature flags: `VIDEO_OVERLAID_IMAGES`, `VIDEO_OVERLAID_STILLS`, `VIDEO_CLIP_TO_VIEWPORT`.
  - Driver callback typedefs (`PutVideo`, `PutImage`, `ReputImage`, attribute and query hooks).
  - Driver-facing structs: `XF86VideoAdaptorRec`, `XF86OffscreenImageRec`, `XF86SurfaceRec`.
  - Exported helpers (`xf86XVScreenInit`, key fill helpers, clip and pixel copy helpers).
- **Dependencies:** `xvdix.h`, `xf86str.h`.
- **Integration role:** Main contract used by DDX drivers to expose Xv ports/images/surfaces to core.
- **Risks/edge cases:** Header explicitly warns `VIDEO_CLIP_TO_VIEWPORT` can cause inconsistent reput behavior.
- **Study notes:** Match each callback typedef here to call sites in `xf86xv.c` for invocation semantics.

### `sources/graphics/xserver/hw/xfree86/common/xf86xvmc.c`
- **Purpose:** XvMC bridge layer connecting driver-provided `XF86MCAdaptorRec` operations to DIX XvMC adaptor interfaces.
- **Important symbols/config:**
  - Screen private `xf86XvMCScreenRec` and key `XF86XvMCScreenKeyRec`.
  - Wrappers: create/destroy context/surface/subpicture forwarding to selected adaptor by `adapt_num`.
  - Init/teardown: `xf86XvMCScreenInit`, `xf86XvMCCloseScreen`, adaptor alloc/free helpers.
- **Dependencies:** Requires Xv/XvMC screen state (`XF86XvScreenKey` from Xv layer), `ScrnInfoRec`, resource/private infrastructure.
- **Integration role:** Adds hardware motion-compensation extension support on top of existing Xv adaptor naming/linkage.
- **Risks/edge cases:**
  - `xf86XvMCScreenInit` matches adaptors by name string; name mismatches fail initialization.
  - If `XvMCScreenInit` fails after allocations, cleanup relies on surrounding paths; review for leak safety when modifying.
- **Study notes:** Read after `xf86xv.c`; XvMC depends on the Xv adaptor list already being initialized.

