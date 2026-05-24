# Research: sources/graphics/xserver/hw/kdrive/src/meson.build

Source group: `group-022366-c71358c390b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/kdrive/src/kcmap.c`
- **Purpose:** KDrive colormap/palette bridge between DIX colormap state and hardware DAC (`getColors`/`putColors` callbacks).
- **Important symbols/config:** `KdSetColormap` (full palette upload), `KdEnableColormap`/`KdDisableColormap` (save+restore system palette), install/uninstall/list/store entry points wired into `ScreenRec`. Guardrails: `KD_MAX_PSEUDO_DEPTH`, `KD_MAX_PSEUDO_SIZE`, `pScreenPriv->enabled`.
- **Dependencies:** DIX colormap APIs (`QueryColors`, `WalkTree`, `TellLostMap`, `TellGainedMap`, `dixLookupResourceByType`), fb helper `fbExpandDirectColors`, driver hooks via `KdCardFuncs`.
- **Integration role:** Called from screen enable/disable and from DIX colormap callbacks set in `kdrive.c`.
- **Risks:** Assumes `getColors` exists when `putColors` exists in `KdEnableColormap`; no explicit null-check for `getColors`. True/direct color hardware programming is intentionally bypassed for depth `> 8`.
- **Study notes:** Colormap lifecycle is: install -> `pInstalledmap` update -> hardware upload -> client notifications; uninstall falls back to default colormap if resolvable.

### `sources/graphics/xserver/hw/kdrive/src/kdrive.c`
- **Purpose:** Core KDrive screen/card lifecycle, CLI parsing, screen init/teardown, pixmap format negotiation, and global enable/disable/suspend behavior.
- **Important symbols/config:** `kdDepths`, globals (`kdEnabled`, `kdDumbDriver`, `kdSoftCursor`, `kdOrigin`, `kdGlobalXkb*`), `KdParseScreen`, `KdProcessArgument`, `KdScreenInit`, `KdInitOutput`, `KdEnableScreen`/`KdDisableScreen`.
- **Dependencies:** fb/mi/picture layers, RandR rotation flags, GLX vendor init, optional hotplug (`CONFIG_UDEV`/`CONFIG_HAL`), optional stubs for logind/GPU hotplug.
- **Integration role:** Central orchestrator: builds `ScreenRec`, installs colormap/input hooks, wraps `CloseScreen` and `CreateScreenResources`, and invokes per-driver `KdCardFuncs`.
- **Risks:** `KdAllocatePrivates(pScreen)` return value is ignored in `KdScreenInit` (possible null private deref path). Parsing is permissive/fail-silent for malformed `-screen` strings.
- **Study notes:** Good file to trace boot order: `KdInitOutput` -> `KdInitScreen` -> `KdAddScreen`/`AddScreen` -> `KdScreenInit`.

### `sources/graphics/xserver/hw/kdrive/src/kdrive.h`
- **Purpose:** Shared contract header for KDrive core, screen/card abstractions, input abstractions, and driver callback API.
- **Important symbols/config:** `KdCardInfo`, `KdScreenInfo`, `KdFrameBuffer`, `KdCardFuncs`, `KdPrivScreenRec`; input structs (`KdPointerInfo`, `KdKeyboardInfo`) and enums for DPMS and pointer emulation states.
- **Dependencies:** Broad Xserver internals (`dix`, `fb`, `shadow`, `randr`, `xkb`, MI input/pointer APIs).
- **Integration role:** Defines ABI-like interfaces that all kdrive source files and backend drivers rely on.
- **Risks:** Large mutable structs with manual ownership make lifetime bugs easy; callback table (`KdCardFuncs`) has many optional hooks requiring careful null handling.
- **Study notes:** Treat this as the map of subsystem boundaries and per-driver responsibilities.

### `sources/graphics/xserver/hw/kdrive/src/kinfo.c`
- **Purpose:** Allocation/list management for cards/screens and default constructors/destructors for pointer/keyboard objects.
- **Important symbols/config:** `kdCardInfo` global list, `KdCardInfoAdd/Dispose`, `KdScreenInfoAdd/Dispose`, `KdNewPointer`, `KdFreePointer`, `KdFreeKeyboard`.
- **Dependencies:** `calloc/free/strdup`, input option cleanup (`input_option_free_list`).
- **Integration role:** Utility layer used by argument processing and input/device setup paths.
- **Risks:** `KdNewPointer` initializes `map[1..KD_MAX_BUTTON-1]`, leaving `map[KD_MAX_BUTTON]` untouched; can produce incomplete button map initialization. `KdFreePointer` does not free `protocol` (allocated in pointer option parsing).
- **Study notes:** Simple ownership helpers, but they define defaults that influence later behavior significantly.

### `sources/graphics/xserver/hw/kdrive/src/kinput.c`
- **Purpose:** Input subsystem implementation: driver registration, device parsing/creation, event enqueue, pointer transform, middle-button emulation state machine, and hotplug request handling.
- **Important symbols/config:** Global device lists (`kdKeyboards`, `kdPointers`), parser paths (`KdParsePointer`, `KdParseKeyboard`), DIX procs (`KdPointerProc`, `KdKeyboardProc`), event entry points (`KdEnqueuePointerEvent`, `KdEnqueueKeyboardEvent`), emulation table `kdInputMachine`.
- **Dependencies:** XKB server APIs, XI/XI2 labels/properties, mieq queue, input thread lock/unlock, optional HAL/UDev hotplug.
- **Integration role:** Feeds DIX input events, manages runtime add/remove (`NewInputDeviceRequest`/`DeleteInputDeviceRequest`), and provides block/wakeup hooks consumed by `kdrive.c`.
- **Risks:**  
  - Potential OOB write: `KdPointerProc` allocates `btn_labels` with `pi->nButtons` but fills indices based on `pi->nAxes` (up to index 6).  
  - Pointer map parser bug: in `{...}` mapping branch of `KdParsePointer`, index `i` never increments, so mapping is effectively broken.  
  - Driver list removal helpers do not correctly handle removing list head (`KdRemovePointerDriver`, `KdRemoveKeyboardDriver`).  
  - Reassigning XKB strings in `KdParseKbdOptions` without freeing prior defaults leaks memory.
- **Study notes:** This file is behavior-heavy; verify state-machine transitions and parser correctness before any refactor.

### `sources/graphics/xserver/hw/kdrive/src/kshadow.c`
- **Purpose:** Shadow framebuffer allocation/free and shadow update hook attach/detach.
- **Important symbols/config:** `KdShadowFbAlloc`, `KdShadowFbFree`, `KdShadowSet`, `KdShadowUnset`; uses fb padding macros (`FB_MASK`, `FB_SHIFT`).
- **Dependencies:** Shadow extension (`shadowAdd`, `shadowRemove`), screen pixmap access.
- **Integration role:** Utility used by drivers needing shadow buffers (rotation/software rendering paths).
- **Risks:** `pixelStride = paddedWidth * 8 / bpp` assumes nonzero `bpp`; callers must ensure framebuffer format is initialized.
- **Study notes:** Small but critical for memory layout; stride math correctness drives rendering stability.

### `sources/graphics/xserver/hw/kdrive/src/kxv.c`
- **Purpose:** KDrive-side Xv extension glue: adaptor registration, port/resource setup, clip management, and reput/reget flows on expose/clip events.
- **Important symbols/config:** `KdXVScreenInit`, `KdXVInitAdaptors`, screen wrappers (`KdXVDestroyWindow`, `KdXVWindowExposures`, `KdXVClipNotify`, `KdXVCloseScreen`), per-operation dispatchers (`KdXVPutVideo/GetVideo/PutImage/...`).
- **Dependencies:** Xv DIX internals (`XvScreenInit`, `XvGetScreenKey`, `XvFreeAdaptor`, `XvGetRTPort`), region math APIs, window/screen private keys.
- **Integration role:** Optional media pipeline layer used by drivers exposing `KdVideoAdaptorRec`.
- **Risks:** Complex ownership across adaptor/port privates and wrapped callbacks makes leak/use-after-free bugs plausible if any error path diverges. Requires strict validity of driver-provided function table.
- **Study notes:** Focus on clip recomputation (`KdXVUpdateCompositeClip`) and window enlist/remove logic; that controls correctness during expose/obscure/move.

### `sources/graphics/xserver/hw/kdrive/src/kxv.h`
- **Purpose:** Public KDrive Xv interface for drivers plus private structs used by `kxv.c`.
- **Important symbols/config:** `KdVideoAdaptorRec` with all callback typedefs, flags (`VIDEO_OVERLAID_IMAGES`, `VIDEO_OVERLAID_STILLS`, `VIDEO_CLIP_TO_VIEWPORT`), port/screen private structs.
- **Dependencies:** Xv and core Xserver drawable/GC/region types.
- **Integration role:** Driver contract for plugging video/still/image operations into Xv core.
- **Risks:** Many callback pointers are semantically mandatory in combinations; partial implementations can register but fail at runtime if not filtered exactly as `KdXVInitAdaptors` expects.
- **Study notes:** Read together with `KdXVInitAdaptors` to understand which fields are required vs optional in practice.

### `sources/graphics/xserver/hw/kdrive/src/meson.build`
- **Purpose:** Build definition for `kdrive` static library.
- **Important symbols/config:** `srcs_kdrive` source list, conditional `if build_xv` inclusion of `kxv.c`, static library target `kdrive`, link to `libxserver_miext_shadow`.
- **Dependencies:** `common_dep`, include dir `inc`, shadow extension library.
- **Integration role:** Controls whether Xv layer compiles in and bundles core kdrive sources into one static lib.
- **Risks:** Build-time option `build_xv` must stay aligned with compile-time feature macros used in C sources (`#ifdef XV`) to avoid configuration skew.
- **Study notes:** Good checkpoint for feature gating and link dependencies when debugging missing symbols/features.

