# Research: sources/graphics/xserver/hw/xfree86/common/xf86MatchDrivers.h

Source group: `group-022371-0910b1e8cbb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/common/xf86DGA.c`
- **Purpose:** Core DGA (Direct Graphics Access) implementation for XFree86/Xorg DDX, including mode switching, framebuffer exposure, DGA event path, and protocol dispatch (DGA2 plus legacy DGA1 compatibility).
- **Important symbols/config:** `DGAScreenRec`, `DGAInit()`, `xf86SetDGAMode()`, `DGAReInitModes()`, `DGAHandleEvent()`, `ProcXDGADispatch()`, `XFree86DGAExtensionInit()`, `DGA_PROTOCOL_OLD_SUPPORT`, `noXFree86DGAExtension`.
- **Dependencies:** DIX event/resource machinery (`mieq*`, `TryClientEvents`, `AddResource`, `dixLookupResourceByType`), screen hooks (`CloseScreen`, colormap ops), input/XKB state, extension protocol structs (`xf86dgaproto.h`), and driver callbacks in `DGAFunctionPtr`.
- **Integration role:** Bridges driver-provided low-level DGA ops (`SetMode`, `OpenFramebuffer`, blit/fill/sync/viewport) to extension requests, tracks per-screen DGA ownership, and routes stolen keyboard/pointer events to DGA clients or active grabs.
- **Risks:** Large, mixed-responsibility file; extensive mutable global/per-screen state; manual memory/resource lifetime (`fakedVisuals`, per-client private comment “Need to look into freeing this”); subtle VT/input interactions; legacy protocol path increases maintenance/security surface.
- **Study notes:** Follow lifecycle in order: `DGAInit` → `ProcXDGASetMode`/`xf86SetDGAMode` → input routing (`DGASteal*`, `DGAProcess*`) → teardown (`DGAClientStateChange`, mode 0). Verify ownership checks (`DGA_GETCLIENT`) on every privileged request.

## `sources/graphics/xserver/hw/xfree86/common/xf86DPMS.c`
- **Purpose:** Thin DDX-side DPMS glue enabling per-screen power-state transitions via driver callback.
- **Important symbols/config:** `xf86DPMSInit()`, internal `xf86DPMS()`, options/flags: `"dpms"` config option and `DPMSDisabledSwitch`.
- **Dependencies:** Compiled only with `DPMSExtension`; uses `ScrnInfoPtr->DPMSSet`, `pScreen->DPMS`, VGA arbiter lock/unlock when available.
- **Integration role:** Registers DPMS handler during screen init and gates actual DPMS transitions on `vtSema` and callback presence.
- **Risks:** If driver `DPMSSet` behavior is inconsistent, screen power transitions can fail silently; behavior depends on compile-time `DPMSExtension`.
- **Study notes:** Check how command-line/config toggles map to `enabled_from` logging and ensure driver sets `DPMSSet` before calling init.

## `sources/graphics/xserver/hw/xfree86/common/xf86Events.c`
- **Purpose:** Central XFree86 event/VT infrastructure: input processing, VT switch enter/leave logic, and fd handler registration.
- **Important symbols/config:** `ProcessInputEvents()`, `xf86ProcessActionEvent()`, `xf86VTLeave()`, `xf86VTEnter()`, `xf86VTSwitch()`, `IHRec`/`InputHandlers`, `xf86AddInputHandler()`/remove/enable/disable.
- **Dependencies:** mieq/input thread, DGA (`DGAVTSwitch()`), DPMS (`DPMSSet`), systemd-logind session control, screen hooks (`LeaveVT`, `EnterVT`, `EnableDisableFBAccess`), root window properties (`HAS_VT`).
- **Integration role:** Coordinates safe handoff of devices/framebuffer and handlers across VT ownership changes; executes action hotkeys (zap, mode switch, VT switch).
- **Risks:** VT path is highly stateful and failure-sensitive (`switch_failed` rollback); locking/order errors can wedge input; assumes uniform screen VT state; mixed input/general handler linked list must stay coherent.
- **Study notes:** Trace ordering guarantees: disable handlers/devices before `LeaveVT`, re-enable after successful `EnterVT`; inspect logind-managed vs non-logind split paths.

## `sources/graphics/xserver/hw/xfree86/common/xf86Extensions.c`
- **Purpose:** Registers DDX-specific extension modules and applies extension-related config options from `extmod`.
- **Important symbols/config:** `extensionModules[]`, `load_extension_config()`, `xf86ExtensionInit()`, `EnableDisableExtension("omit ...")`.
- **Dependencies:** extension framework (`LoadExtensionList`), parsed config tree (`xf86configptr->conf_modules`), optional SELinux extension settings.
- **Integration role:** Early init step that toggles/loads XF86VIDMODE, XFree86-DGA, DRI/DRI2 based on build flags and config.
- **Risks:** Runtime behavior depends on compile-time flags and string-matched option keys; mis-typed `omit` options may silently not apply.
- **Study notes:** Validate interaction between `noXFree86*Extension` globals and `LoadExtensionList` startup decisions.

## `sources/graphics/xserver/hw/xfree86/common/xf86Extensions.h`
- **Purpose:** Public header declaring extension-disable globals and init entry points for xf86 common extensions.
- **Important symbols/config:** `noXFree86DRIExtension`, `noDRI2Extension`, `noXFree86VidModeExtension`, `noXFree86DGAExtension`, corresponding `*ExtensionInit()` declarations.
- **Dependencies:** Conditional declarations via `#ifdef XF86DRI/DRI2/XF86VIDMODE/XFreeXDGA`.
- **Integration role:** Shared compile-time contract between extension init code and users (e.g., dispatcher/init paths).
- **Risks:** Build-flag mismatch across translation units can cause missing symbols/behavior divergence.
- **Study notes:** Treat as ABI/control-surface header for extension toggles, not logic.

## `sources/graphics/xserver/hw/xfree86/common/xf86Globals.c`
- **Purpose:** Defines global mutable state for XFree86 DDX (screens, input devices, command-line/config flags, runtime info).
- **Important symbols/config:** `xf86Screens`, `xf86GPUScreens`, `xf86Info`, `xf86Config*`, `xf86DriverList`, `xf86InputDriverList`, command-line flags (`xf86Depth`, `xf86FbBpp`, `xf86Gamma`, etc.), `byte_reversed[]`.
- **Dependencies:** Widely consumed across DDX modules via `xf86.h`/`xf86Priv.h`.
- **Integration role:** Shared state backbone for init, mode setting, input, extension policy, and logging behavior.
- **Risks:** Heavy global-state coupling; initialization order is critical; accidental cross-module mutation can be hard to reason about.
- **Study notes:** Map which fields are command-line only vs runtime-updated (`xf86Info`), and watch for duplicated “allow mouse open fail” style flags.

## `sources/graphics/xserver/hw/xfree86/common/xf86Helper.c`
- **Purpose:** Broad helper layer for driver/input registration, screen allocation/deletion, visual/depth/gamma/DPI setup, logging, module loading, and assorted utility APIs.
- **Important symbols/config:** `xf86AddDriver()/xf86AddInputDriver()`, `xf86AllocateScreen()/xf86DeleteScreen()`, `xf86SetDepthBpp()`, `xf86SetWeight()`, `xf86SetGamma()`, `xf86SetDpi()`, `xf86SetBackingStore()`, `xf86SetSilkenMouse()`, logging functions `xf86DrvMsg*`.
- **Dependencies:** Loader/module subsystem, config parser structures, screen/input globals, EDID/DDC monitor data, server logging.
- **Integration role:** Shared service API used by drivers and core init paths; normalizes option precedence (cmdline > config > defaults/probed).
- **Risks:** Very high responsibility concentration; many global side effects; screen deletion/index compaction can break stale references; option precedence bugs propagate widely.
- **Study notes:** For debugging bring-up, focus on `xf86SetDepthBpp` and related format setup first, then color/visual/gamma/DPI chain.

## `sources/graphics/xserver/hw/xfree86/common/xf86InPriv.h`
- **Purpose:** Internal header exposing input-driver global list/count to xf86 internals.
- **Important symbols/config:** `xf86InputDriverList`, `xf86NumInputDrivers`.
- **Dependencies:** Tied to definitions in `xf86Globals.c`.
- **Integration role:** Minimal cross-file visibility shim for internal input-driver management.
- **Risks:** Direct global exposure encourages tight coupling.
- **Study notes:** No behavior here; track usages to understand input driver enumeration lifecycle.

## `sources/graphics/xserver/hw/xfree86/common/xf86Init.c`
- **Purpose:** Main DDX startup/shutdown and argument-processing path: output/input init, module/config loading, screen creation, VT/session integration, and cleanup.
- **Important symbols/config:** `InitOutput()`, `InitInput()`, `ddxGiveUp()`, `ddxProcessArgument()`, `ddxUseMsg()`, `xf86LoadModules()`, `xf86GetPixFormat()`, globals `xorgHWOpenConsole`, `formats[]`.
- **Dependencies:** Config parser/autoconfig, loader, bus probing, systemd-logind/dbus, VGA arbiter, extension init, RandR fallback, mieq/input threading.
- **Integration role:** Orchestrates full server bring-up sequence (config → module load → probe/preinit → AddScreen/AddGPUScreen → handlers/callbacks) and teardown.
- **Risks:** Very long control flow with many early returns; partial-init failure paths are complex; privilege-sensitive argument handling; generation-dependent behavior (`serverGeneration == 1` vs reset path).
- **Study notes:** Read `InitOutput` in phases; confirm where state flips (`xf86Initialising`, `xf86Resetting`, `vtSema`, IO enable) and where callbacks are registered.

## `sources/graphics/xserver/hw/xfree86/common/xf86MatchDrivers.h`
- **Purpose:** Declares small API/data structure for collecting matched platform drivers.
- **Important symbols/config:** `MATCH_DRIVERS_LIMIT`, `XF86MatchedDrivers`, `xf86AddMatchedDriver()`, `xf86PlatformMatchDriver()`.
- **Dependencies:** Consumers in platform-driver matching code.
- **Integration role:** Header contract for bounded list of candidate driver names.
- **Risks:** Fixed `MATCH_DRIVERS_LIMIT` can truncate candidates if many match.
- **Study notes:** Look for deduplication/order behavior in implementation (not shown here).

## `sources/graphics/xserver/hw/xfree86/common/xf86Mode.c`
- **Purpose:** Core mode-validation and selection engine: maps requested/display modes to hardware/monitor constraints, clock ranges, virtual size, and driver checks.
- **Important symbols/config:** `xf86ValidateModes()`, `xf86LookupMode()`, `xf86CheckModeForMonitor()`, `xf86CheckModeForDriver()`, `xf86SetCrtcForModes()`, `xf86PruneDriverModes()`, `xf86ModeStatusToString()`, helpers `scanLineWidth()`, `LCM()`.
- **Dependencies:** `ScrnInfoRec` mode/clock fields, monitor ranges/EDID/DDC, driver callbacks (`ValidMode`), pixmap format constraints, clock-range lists.
- **Integration role:** Produces final validated circular mode list and virtual geometry (`virtualX/Y`, `displayWidth`) consumed by screen init/runtime mode management.
- **Risks:** Algorithmic complexity and legacy semantics (built-in/default/user/driver mode precedence); many edge-condition paths around clock scaling/div2, memory fit, inferred virtual size, and monitor tolerance defaults.
- **Study notes:** Study pipeline in order: initial monitor/clock normalization → modePool construction → per-request lookup/validation → virtual/pitch adjustment → final pruning/circularization. Track status transitions via `ModeStatus` for root-cause debugging.

