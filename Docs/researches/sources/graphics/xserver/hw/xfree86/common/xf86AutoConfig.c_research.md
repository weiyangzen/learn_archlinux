# Research: sources/graphics/xserver/hw/xfree86/common/xf86AutoConfig.c

Source group: `group-022370-67538d8de82d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/common/.gitignore`
- **Purpose:** Ignores generated files in this subtree.
- **Important entries:** `xf86Build.h`, `xf86DefModeSet.c`.
- **Dependencies/role:** Tied to build-time generation (not source logic).
- **Integration role:** Prevents generated artifacts from polluting VCS state.
- **Risks:** If generation changes path/name, ignore rules may drift.
- **Study notes:** Cross-check with `meson.build` custom targets that emit these files.

## `sources/graphics/xserver/hw/xfree86/common/compiler.h`
- **Purpose:** Cross-architecture low-level compiler/CPU abstraction layer for XFree86 drivers (inline support, barriers, port I/O, MMIO helpers).
- **Important symbols/config:** `mem_barrier()`, `write_mem_barrier()`, `barrier()`, `outb/outw/outl`, `inb/inw/inl`, `MMIO_IN*`/`MMIO_OUT*`, `MMIO_IS_BE`, `slowbcopy_*`.
- **Dependencies:** `<X11/Xfuncproto.h>`, `<pixman.h>`, arch/compiler defines (`__GNUC__`, `__i386__`, `__powerpc__`, etc.), some OS-specific headers/libs.
- **Integration role:** Installed SDK header used by many DDX/video drivers for safe register and port access.
- **Risks:** Architecture-specific inline asm fragility; some platforms fall back to no-op barriers; endianness/misaligned access mistakes can cause subtle hardware bugs.
- **Study notes:** Read by architecture branch; verify which `MMIO_*` path your target platform actually compiles.

## `sources/graphics/xserver/hw/xfree86/common/dgaproc.h`
- **Purpose:** Public DGA interface/flags and mode structure.
- **Important symbols/config:** DGA capability flags (`DGA_*`), flip/status flags, `XDGAModeRec`, DDX hooks (`DGAScreenAvailable`, `DGASteal*Event`, etc.).
- **Dependencies:** `X11/Xproto.h`, `pixmap.h`, core server types (`ScreenPtr`, `DeviceIntPtr`).
- **Integration role:** Shared contract between DGA core and driver/DDX implementations.
- **Risks:** ABI sensitivity of `XDGAModeRec`; flag misinterpretation can break direct rendering/input behavior.
- **Study notes:** Compare with `xf86.h` DGA prototypes under `XFreeXDGA`.

## `sources/graphics/xserver/hw/xfree86/common/extramodes`
- **Purpose:** Additional default modelines beyond baseline VESA.
- **Important symbols/config:** Large `ModeLine/Modeline` table (classic + CVT-generated 16:9/16:10, including very high resolutions).
- **Dependencies:** Consumed by `modeline2c.awk`.
- **Integration role:** Input data for generated `xf86DefModeSet.c` default mode list.
- **Risks:** Timings may exceed real display/GPU limits; legacy comments imply some lines may be approximate.
- **Study notes:** Treat as seed defaults; runtime mode validation still required.

## `sources/graphics/xserver/hw/xfree86/common/meson.build`
- **Purpose:** Build wiring for `xorg_common` static library and SDK header installation.
- **Important symbols/config:** `srcs_xorg_common`, `xorg_sdk_headers`, option-gated sources (`build_dga`, `build_xv`, `build_udev`, `pciaccess`), `fallback_input_driver`, `custom_target('xf86DefModeSet.c', awk...)`.
- **Dependencies:** Meson options, `awk`, other deps (`dbus`, `pciaccess`, `libdrm`).
- **Integration role:** Determines which common code and headers exist in a given build/ABI.
- **Risks:** Feature flags change ABI surface and behavior; generation step failure breaks defaults.
- **Study notes:** Start here when reconciling missing symbols or conditional compilation.

## `sources/graphics/xserver/hw/xfree86/common/modeline2c.awk`
- **Purpose:** Converts textual modeline files to C `DisplayModeRec` array source.
- **Important symbols/config:** `flagsdict` mapping sync/interlace tokens to `V_*` bits; emits `xf86DefaultModes[]` and `xf86NumDefaultModes`; auto-adds half-width `V_DBLSCAN` variants.
- **Dependencies:** AWK runtime; input format from `vesamodes`/`extramodes`; expects `xf86` structs/macros in generated C includes.
- **Integration role:** Generator used by Meson custom target.
- **Risks:** String-based flag parsing is brittle to format variation; unknown flag combos map to empty/default.
- **Study notes:** If default modes look wrong, inspect generated `xf86DefModeSet.c` first, then this script’s regex/flag mapping.

## `sources/graphics/xserver/hw/xfree86/common/vesamodes`
- **Purpose:** Canonical baseline VESA/industry modelines.
- **Important symbols/config:** Standard mode timing table (640x350 through 1920x1440 etc., multiple refresh rates).
- **Dependencies:** Parsed by `modeline2c.awk`.
- **Integration role:** Core data source for default mode generation.
- **Risks:** Legacy timing set; modern displays may prefer EDID/CVT-RB timings.
- **Study notes:** Use alongside `extramodes` to understand complete built-in default mode pool.

## `sources/graphics/xserver/hw/xfree86/common/xaarop.h`
- **Purpose:** Defines XA/XAA raster operation constants.
- **Important symbols/config:** Full `ROP_*` opcode table (`0x00..0xFF` semantics) and helper `NO_SRC_ROP(rop)`.
- **Dependencies:** Uses GX op constants (from X rendering/op headers included elsewhere).
- **Integration role:** Shared ROP translation constants for acceleration paths.
- **Risks:** Magic-number table is easy to misuse; mismatched ROP mapping causes rendering corruption.
- **Study notes:** Keep a mapping reference to GX ops when debugging accel blits/fills.

## `sources/graphics/xserver/hw/xfree86/common/xf86.h`
- **Purpose:** Primary public API header for video drivers against xf86 DDX.
- **Important symbols/config:** Global server knobs (`xf86DoConfigure`, `xorgHWAccess`, etc.), bus/device/screen management APIs, mode/randr/input/logging APIs, many conditional blocks (`RANDR`, `XSERVER_LIBPCIACCESS`, DGA).
- **Dependencies:** `xf86str.h`, `xf86Opt.h`, X11 headers, `propertyst.h`, plus many types from DIX/DDX.
- **Integration role:** Driver-facing contract and exported symbols.
- **Risks:** Large conditional API surface; build flags change available functions/macros.
- **Study notes:** Treat as index into implementation files (`xf86Bus.c`, `xf86Mode.c`, etc.).

## `sources/graphics/xserver/hw/xfree86/common/xf86AutoConfig.c`
- **Purpose:** Builds and applies automatic/built-in configuration when explicit config is missing/incomplete.
- **Important symbols/config:** Built-in section string templates, `xf86AutoConfig()`, `listPossibleVideoDrivers()`, `xf86AddMatchedDriver()`, `autoConfigDevice()`, `copyScreen()`.
- **Dependencies:** Parser/config modules, platform/pci/sbus matching helpers, OS-specific probes (`__sun` VIS path).
- **Integration role:** Fallback path feeding `xf86HandleConfigFile(TRUE)` with generated config lines; also assigns autoconfigured drivers to layout/device.
- **Risks:** Driver match ordering affects runtime behavior; multiple-screen cloning logic has TODO/multi-screen caveats.
- **Study notes:** Track matched-driver list construction order to explain driver selection outcomes.

## `sources/graphics/xserver/hw/xfree86/common/xf86Bus.c`
- **Purpose:** Core bus/entity orchestration: probe flow, screen-device matching, entity lifecycle and sharing flags.
- **Important symbols/config:** `xf86CallDriverProbe`, `xf86BusConfig`, `xf86BusProbe`, `StringToBusType`, `xf86Entities` array management, entity private index APIs.
- **Dependencies:** `xf86Bus.h`, OS proc layer, platform/pci/sbus modules, VGA arbiter.
- **Integration role:** Bridge between discovered hardware and configured `ScrnInfo` screens.
- **Risks:** Global mutable state (`xf86Entities`, counters) is sensitive to probe order and cleanup correctness; shared-entity flags can be misapplied.
- **Study notes:** Follow 3-step probe sequence in `xf86BusConfig()` when debugging “no screens” or config mismatch removal.

## `sources/graphics/xserver/hw/xfree86/common/xf86Bus.h`
- **Purpose:** Private bus/entity structure definitions for xf86 bus core.
- **Important symbols/config:** `EntityRec` fields, entity property flags (`ACCEL_IS_SHARABLE`, `IS_SHARED_ACCEL`, `SA_PRIM_INIT_DONE`), externs (`xf86Entities`, `primaryBus`).
- **Dependencies:** `xf86pciBus.h`, `xf86sbusBus.h` (arch-conditional), `xf86platformBus.h`.
- **Integration role:** Internal data contract for `xf86Bus.c` and related bus code.
- **Risks:** Marked private; accidental driver-side inclusion couples against unstable internals.
- **Study notes:** Use for understanding entity memory layout and property semantics.

## `sources/graphics/xserver/hw/xfree86/common/xf86Config.c`
- **Purpose:** Main config ingestion pipeline: locate/read config, parse sections, apply server/layout/device/input/monitor/module policies.
- **Important symbols/config:** Path search macros (`ALL_CONFIGPATH`, restricted variants), module defaults, `xf86HandleConfigFile`, `configLayout/configScreen/configMonitor/configDevice/configServerFlags`, default mode injection via `xf86DefaultModes`.
- **Dependencies:** Parser, loader, extension/XKB/picture subsystems, OS file checks/stat, bus helpers.
- **Integration role:** Converts parsed XF86Config structures into runtime `xf86ConfigLayout` and global xf86Info settings.
- **Risks:** Complex fallback logic (implicit layout, input auto/hotplug, option precedence) can produce surprising behavior; many global side effects.
- **Study notes:** For behavior issues, inspect precedence: command line > config > defaults; then trace section-specific helpers.

## `sources/graphics/xserver/hw/xfree86/common/xf86Config.h`
- **Purpose:** Public interface for config handling/autoconfig APIs.
- **Important symbols/config:** `ConfigStatus` enum, `ModuleDefault` struct, prototypes (`xf86HandleConfigFile`, `xf86AutoConfig`, `autoConfigDevice`, module/driver list helpers), `xf86configptr` export.
- **Dependencies:** parser/option/xf86 structs headers.
- **Integration role:** Shared declarations used across common code and possibly modules.
- **Risks:** Exposes global parser result pointer; callers must respect lifecycle.
- **Study notes:** Minimal surface; jump to `xf86Config.c`/`xf86AutoConfig.c` for logic.

## `sources/graphics/xserver/hw/xfree86/common/xf86Configure.c`
- **Purpose:** Implements `Xorg -configure` and `-showopts` flows.
- **Important symbols/config:** `DevToConfigRec`, `xf86AddBusDeviceToConfigure`, `DoConfigure`, `DoShowOptions`, input defaults (`DFLT_MOUSE_DEV/PROTO`), driver list generation/sorting.
- **Dependencies:** driver loader, probe APIs, DDC/monitor handling, parser write routines.
- **Integration role:** Generates an initial config file by probing hardware/drivers, then refines with DDC.
- **Risks:** Legacy assumptions (mouse device/protocol, one-to-one screen mapping) and fragile probe ordering; writes user config file directly.
- **Study notes:** Useful for understanding historical config generation, less central in modern hotplug-heavy setups.

## `sources/graphics/xserver/hw/xfree86/common/xf86Cursor.c`
- **Purpose:** Cursor/screen navigation, viewport panning, mode-switch frame handling, multihead edge topology.
- **Important symbols/config:** `xf86InitViewport`, `xf86SetViewport`, `xf86SwitchMode`, `xf86ZoomViewport`, `xf86InitOrigins`, edge graph (`xf86EdgeRec`, `AddEdge`, `FillOutEdge`), pointer screen funcs.
- **Dependencies:** input subsystem (`miPointer`, device list/locks), screen layout config (`xf86ConfigLayout`), DGA guard.
- **Integration role:** Runtime glue between pointer movement, mode geometry, and multi-screen placement.
- **Risks:** Multi-pointer/multi-screen corner cases; old-style vs new-style layout branches; lock/warp sequencing is delicate.
- **Study notes:** Debug pointer crossing issues by tracing edge-list construction in `xf86InitOrigins()` and `xf86CursorOffScreen()`.

