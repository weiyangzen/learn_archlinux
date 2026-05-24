# Research: sources/graphics/xserver/hw/xfree86/common/xf86VGAarbiterPriv.h

Source group: `group-022372-b8adc512fb0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/common/xf86Module.h`
- **Purpose:** Public loader/module ABI contract for XFree86/Xorg modules; intended as the only loader-facing header modules include.
- **Important symbols/config:** `ABI_CLASS_*`, `ABI_*_VERSION`, ABI version packing macros, `LoaderErrorCode`, `XF86ModuleVersionInfo`, `XF86ModReqInfo`, `XF86ModuleData`, `MODULESETUPPROTO`.
- **Dependencies:** X11 base typedef headers (`Xdefs.h`, `Xmd.h`) and exported loader entry points implemented elsewhere.
- **Integration role:** Driver/input/extension modules publish `XF86ModuleData` and version metadata; loader checks ABI class/version and calls setup/teardown.
- **Risks:** ABI constants are strict compatibility gates; wrong `abiclass`/`abiversion` causes load failure. `MODULE_VERSION_NUMERIC` packs into fixed bit-width fields.
- **Study notes:** Track where `LoaderShouldIgnoreABI()` is used and how module signatures/checksum fields are validated in loader code.

## `sources/graphics/xserver/hw/xfree86/common/xf86Opt.h`
- **Purpose:** Public option-processing API/types used by drivers and module setup code.
- **Important symbols/config:** `OptionValueType`, `OptFreqUnits`, `OptionInfoRec`, `ValueUnion`, helpers like `xf86Set*Option`, `xf86Check*Option`, `xf86ProcessOptions`, `xf86GetOptVal*`.
- **Dependencies:** `xf86Optionstr.h` option list type (`XF86OptionPtr`), X11 `Bool`.
- **Integration role:** Defines canonical parsing and typed retrieval for `Option "..."` entries and generated/default options.
- **Risks:** API mixes ownership styles (`xf86SetStrOption` returns allocated copy; many getters return borrowed values); callers must free where required.
- **Study notes:** Compare “Set” vs “Check” behavior (marks option used vs not), then inspect unused-option reporting paths.

## `sources/graphics/xserver/hw/xfree86/common/xf86Option.c`
- **Purpose:** Implementation of option collection, merge precedence, parsing, typed getters, and option usage tracking.
- **Important symbols/config:** `xf86CollectOptions`, `xf86CollectInputOptions`, `ParseOptionValue`, `xf86ProcessOptions`, `xf86GetOptValFreq`, `xf86NormalizeName`, replace helpers (`xf86Replace*Option`).
- **Dependencies:** Parser/list internals (`xf86opt*` lower-case functions), screen/input structs, logging, OutputClass merge hooks.
- **Integration role:** Central glue between parsed xorg.conf/backend options and driver-facing typed config retrieval.
- **Risks:**  
  - Numeric parsing accepts `strtoul` semantics (base auto-detect); malformed inputs only warned when `markUsed`.  
  - Frequency parsing guesses units if omitted, which can silently reinterpret values.  
  - Boolean `No<name>` inversion logic depends on normalized naming and can be surprising.
- **Study notes:** Validate real precedence in `xf86optionListMerge` implementation (commented precedence depends on merge semantics).

## `sources/graphics/xserver/hw/xfree86/common/xf86Optionstr.h`
- **Purpose:** Internal storage struct for option nodes.
- **Important symbols/config:** `_XF86OptionRec` fields (`opt_name`, `opt_val`, `opt_used`, `opt_comment`); `XF86OptionPtr` typedef to `_InputOption`.
- **Dependencies:** `list.h` generic list linkage.
- **Integration role:** Shared low-level representation used by parser and higher-level option APIs.
- **Risks:** Typedef indirection (`XF86OptionPtr` to `_InputOption`) can obscure actual concrete struct ownership/layout across modules.
- **Study notes:** Read `optionstr.h`/parser internals to map `_InputOption` vs `_XF86OptionRec` relationship.

## `sources/graphics/xserver/hw/xfree86/common/xf86PM.c`
- **Purpose:** Power-management event handling (suspend/resume/APM-like events) for screens and input devices.
- **Important symbols/config:** OS hook pointers `xf86PMGetEventFromOs`, `xf86PMConfirmEventToOs`; `xf86HandlePMEvents`; local `suspended` state; `suspend()/resume()/DoApmEvent()`.
- **Dependencies:** global screen/input lists (`xf86Screens`, `xf86InputDevs`), input lock/unlock, VT callbacks, saver reset.
- **Integration role:** Bridges OS PM notifications into DDX state transitions (disable FB/input on suspend, restore on resume).
- **Risks:** Global `suspended` boolean implies coarse state for multi-screen setups; handler behavior depends heavily on correct OS callback contract (`PM_WAIT/CONTINUE/FAILED`).
- **Study notes:** Check platform-specific `xf86PMGetEventFromOs` implementations for event ordering guarantees.

## `sources/graphics/xserver/hw/xfree86/common/xf86PciInfo.h`
- **Purpose:** Large legacy macro table of PCI vendor/device IDs used historically by drivers/scripts.
- **Important symbols/config:** `PCI_VENDOR_*`, `PCI_CHIP_*`, plus explicit deprecation warning pragma.
- **Dependencies:** Consumed by old drivers and helper scripts (`pciids2c.pl` lineage noted in comments).
- **Integration role:** Compile-time constants for chipset matching and legacy config-generation paths.
- **Risks:** Header is deprecated and stale by design; relying on it hurts portability and forward compatibility.
- **Study notes:** For modern paths, confirm drivers use local IDs or `pciaccess` runtime IDs instead of this global header.

## `sources/graphics/xserver/hw/xfree86/common/xf86Priv.h`
- **Purpose:** Private (non-driver) globals and prototypes for xf86 core runtime.
- **Important symbols/config:** many global flags (`xf86ConfigFile`, verbosity, module/log paths, `xf86Info`, `xf86NumScreens`, PM hooks); core bus/init/log function prototypes.
- **Dependencies:** `xf86Privstr.h`, property/input server internals.
- **Integration role:** Central internal API surface for common DDX subsystems and cross-file globals.
- **Risks:** High global-state coupling; initialization order and command-line flag interactions are easy regression points.
- **Study notes:** Pair with `xf86Globals.c` definitions to understand lifecycle and mutability of each exported global.

## `sources/graphics/xserver/hw/xfree86/common/xf86Privstr.h`
- **Purpose:** Private struct/type definitions backing `xf86Priv.h`.
- **Important symbols/config:** `xf86InfoRec` fields (VT behavior, extension toggles, hotplug policy, DRI2/autobind, ignoreABI, GLX visuals), `HAS_VT_ATOM_NAME`.
- **Dependencies:** `xf86str.h` and server core types.
- **Integration role:** Runtime policy/state container consumed throughout xf86 common code.
- **Risks:** Many booleans with overlapping semantics (`autoAddDevices`, `autoEnableDevices`, `forceInputDevices`, etc.) create subtle behavior matrix.
- **Study notes:** Map each field to config option or command-line source to avoid misinterpreting defaults.

## `sources/graphics/xserver/hw/xfree86/common/xf86RandR.c`
- **Purpose:** xf86-side RandR integration for mode/size/rotation management.
- **Important symbols/config:** `XF86RandRInfoRec` private state, `xf86RandRGetInfo`, `xf86RandRSetConfig`, `xf86RandRSetMode`, `xf86RandRInit`, `xf86RandRSetNewVirtualAndDimensions`.
- **Dependencies:** RandR core (`randrstr.h`), screen/scrn hooks (`SwitchMode`, `DriverFunc` with `RR_*` ops), pointer/input APIs.
- **Integration role:** Registers RandR callbacks, translates RandR requests to driver mode switches/rotation, updates dimensions/viewport/cursor.
- **Risks:**  
  - Rotation path requires driver `RR_SET_CONFIG`; without it rotation fails.  
  - Cursor restore logic depends on device IDs and current screen assumptions.  
  - Mode-set rollback must keep screen/scrn dimensions consistent.
- **Study notes:** Compare with `xf86RandR12.c` for newer multi-output behavior and duplicated cursor/viewpoint logic noted in comments.

## `sources/graphics/xserver/hw/xfree86/common/xf86VGAarbiter.c`
- **Purpose:** Wraps many screen/GC/sprite/render ops with kernel VGA-arbiter lock/unlock for multi-VGA legacy resource serialization.
- **Important symbols/config:** init/fini/lock/unlock APIs, `xf86VGAarbiterWrapFunctions`, large set of `VGAarbiter*` wrappers, `vga_no_arb` fallback flag.
- **Dependencies:** `pciaccess` vgaarb API, xf86 screen/entity lists, mi pointer, render picture screen hooks, wrapper macros from private header.
- **Integration role:** Interposes on hot paths when multiple VGA devices detected to avoid conflicting legacy VGA decode access.
- **Risks:** Very invasive function wrapping; any missed unwrap/rewrap or lock imbalance can deadlock or corrupt dispatch tables. Performance overhead on many rendering paths.
- **Study notes:** Audit registration timing and one-time private-key setup inside per-screen loop; verify behavior when picture/sprite subsystems absent.

## `sources/graphics/xserver/hw/xfree86/common/xf86VGAarbiter.h`
- **Purpose:** Public interface for VGA arbiter subsystem.
- **Important symbols/config:** lifecycle APIs, wrapping control, DRI eligibility check, decode control API.
- **Dependencies:** `xf86.h`, screen types.
- **Integration role:** Used by xf86 core/drivers to enable arbitration and query constraints.
- **Risks:** API exposes low-level decode toggling (`DeviceDecodes`) that can desync expected kernel-side arbitration policy.
- **Study notes:** Trace callers of `xf86VGAarbiterAllowDRI()` to understand when DRI is intentionally disabled.

## `sources/graphics/xserver/hw/xfree86/common/xf86VGAarbiterPriv.h`
- **Purpose:** Internal macros, structs, and prototypes for arbiter wrapping implementation.
- **Important symbols/config:** wrap/unwrap macros (`WRAP_SCREEN`, `GC_WRAP`, `SPRITE_PROLOG`, etc.), `VGAGet/VGAPut`, `VGAarbiterScreenRec`, `VGAarbiterGCRec`.
- **Dependencies:** deep server internals (GC, screen, pixmap, pointer sprite, render).
- **Integration role:** Provides the dispatch-table interposition mechanics used by `xf86VGAarbiter.c`.
- **Risks:** Macro-heavy mutation of function pointers is fragile and hard to reason about; lock scope in macros can hide ordering bugs.
- **Study notes:** Expand macros mentally for one wrapper path (e.g., GC op) to verify prolog/epilog invariants.

## `sources/graphics/xserver/hw/xfree86/common/xf86VidMode.c`
- **Purpose:** Adapter layer exposing xf86 mode/gamma/viewport operations to the XF86VidMode extension.
- **Important symbols/config:** `xf86VidModeInit`, `XFree86VidModeExtensionInit`, function table assignments (`Get*Modeline`, `SwitchMode`, `SetGammaRamp`, etc.).
- **Dependencies:** `vidmodestr` extension API, xf86 core mode functions, cmap gamma APIs (`xf86cmap`), extension init framework.
- **Integration role:** Shields extension code from direct access to private xf86 structs; delegates to existing mode/cmap helpers.
- **Risks:** Feature is compile-time gated (`#ifdef XF86VIDMODE`); mode list manipulations and `currentMode` forcing must maintain list integrity.
- **Study notes:** Check policy gates `xf86GetVidModeEnabled()` and `xf86GetVidModeAllowNonLocal()` for security posture.

## `sources/graphics/xserver/hw/xfree86/common/xf86Xinput.c`
- **Purpose:** Core xf86 input-device lifecycle, InputClass matching/merge, runtime option application, and event posting helpers.
- **Important symbols/config:**  
  - Device bring-up: `xf86NewInputDevice`, `NewInputDeviceRequest`, `xf86ActivateDevice`, `xf86DeleteInput`.  
  - InputClass: `InputClassMatches`, `MergeInputClasses`, `IgnoreInputClass`.  
  - Runtime settings: `ApplyAccelerationSettings`, `ApplyTransformationMatrix`, `ApplyAutoRepeat`.  
  - Event APIs: `xf86Post*Event*` for motion/button/key/touch/gestures.  
  - Deferred probing list for logind-paused fds (`new_input_devices_list`, `xf86InputEnableVTProbe`).
- **Dependencies:** XI/XI2 internals, DIX input queue APIs, parser options, loader/module APIs, systemd-logind integration, DGA hooks.
- **Integration role:** Primary bridge between config/backends (udev/hal/wscons), input drivers, and X server input event machinery.
- **Risks:**  
  - Complex ownership and unwind paths (driver/module/options/fd) are error-prone.  
  - InputClass matching semantics (negation groups, per-line “AND” behavior) can surprise admins.  
  - Event posting paths include DGA stealing and acceleration flags; wrong mask construction can alter behavior.
- **Study notes:** Follow one full auto-added device path (`_source=server/udev`) through class merge, logind fd handling, activation, and VT-probe retry.

## `sources/graphics/xserver/hw/xfree86/common/xf86Xinput.h`
- **Purpose:** Public xf86 input API and core data structures for input drivers/common code.
- **Important symbols/config:** `InputDriverRec`, `_InputInfoRec`, capability/flag constants (`XI86_*`), exported posting/config helpers, driver registry APIs.
- **Dependencies:** XI protocol headers, xf86 base types, `inputstr.h`.
- **Integration role:** Contract between input drivers and xf86 common runtime.
- **Risks:** Struct fields are broad and mostly mutable; misuse of callbacks/flags can break device state transitions.
- **Study notes:** Keep header and implementation synchronized, especially event helper signatures and capability flags.

## `sources/graphics/xserver/hw/xfree86/common/xf86cmap.c`
- **Purpose:** Colormap/gamma management wrapper layer around screen methods, including palette loading and overscan handling.
- **Important symbols/config:** `xf86HandleColormaps`, `xf86ColormapAllocatePrivates`, `CMap*` wrappers, gamma APIs (`xf86ChangeGamma*`, `xf86GetGammaRamp*`), flags (`CMAP_*` behavior).
- **Dependencies:** DIX colormap/resource internals, Scrn hooks (`LoadPalette`, `SetOverscan`, `EnterVT`, `SwitchMode`), RandR12 gamma path, optional DGA.
- **Integration role:** Interposes screen colormap lifecycle to keep hardware palette and gamma state coherent across mode switches/VT changes.
- **Risks:**  
  - Heavy reliance on wrapped function pointers and per-colormap privates.  
  - Overscan “closest to black” heuristic may change border color unexpectedly after palette edits.  
  - Gamma correctness depends on driver initializing `pScrn->gamma` (explicit warning path).
- **Study notes:** Inspect interplay with RandR CRTC gamma (`xf86RandR12LoadPalette`) for modern multi-CRTC servers.

## `sources/graphics/xserver/hw/xfree86/common/xf86cmap.h`
- **Purpose:** Public declarations/flags for xf86 colormap and gamma APIs.
- **Important symbols/config:** `CMAP_PALETTED_TRUECOLOR`, `CMAP_RELOAD_ON_MODE_SWITCH`, `CMAP_LOAD_EVEN_IF_OFFSCREEN`; exported gamma ramp functions.
- **Dependencies:** `xf86str.h`, colormap types.
- **Integration role:** Driver-facing entry points to enable cmap wrapping and gamma control.
- **Risks:** Flag combinations materially change when palettes are pushed (e.g., offscreen/VT behavior).
- **Study notes:** Verify driver calls with correct `maxCol/sigRGBbits` and a valid `LoadPalette` implementation.

## `sources/graphics/xserver/hw/xfree86/common/xf86fbBus.c`
- **Purpose:** Minimal bus-entity support for framebuffer “BUS_NONE” slot claiming.
- **Important symbols/config:** `xf86ClaimFbSlot`, `xf86GetFbInfoForScreen`, global `fbSlotClaimed`.
- **Dependencies:** entity management in xf86 bus core and compile-time bus backends (platform/pci/sbus claim flags).
- **Integration role:** Lets framebuffer-style drivers register an entity when no specific hardware bus backend is used.
- **Risks:** Global claimed-state checks are coarse; mixed-bus environments rely on other claim flags being accurate.
- **Study notes:** Cross-check with `xf86Bus.c` entity allocation and claim policy to understand multi-driver conflict handling.

