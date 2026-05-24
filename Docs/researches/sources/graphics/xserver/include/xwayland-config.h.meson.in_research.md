# Research: sources/graphics/xserver/include/xwayland-config.h.meson.in

Source group: `group-022504-d4061e719039`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/include/xkbsrv.h`

- **Purpose**: Internal X server (DIX/DDX) XKB service header. Declares server-side XKB state structs, device hooks, event/notification APIs, map allocation/update APIs, and keymap compilation/loading entry points.
- **Important symbols/config**:
  - Macro remaps `Xkb*` to `SrvXkb*` for many allocation/mutation functions (avoids symbol/name conflicts with libX11/libxkbcommon-style APIs).
  - Core server structs: `XkbInterestRec`, `XkbRadioGroupRec`, `XkbEventCauseRec`, `XkbFilterRec`, `XkbSrvInfoRec`, `XkbSrvLedInfoRec`, `xkbDeviceInfoRec`.
  - Process-input wrapping macros: `WRAP_PROCESS_INPUT_PROC`, `COND_WRAP_PROCESS_INPUT_PROC`, `UNWRAP_PROCESS_INPUT_PROC`.
  - Globals: `XkbReqCode`, `XkbEventBase`, `XkbKeyboardErrorCode`, `XkbBaseDirectory`, `XkbBinDirectory`, `xkbDebugFlags`.
  - AccessX/filter masks: `XkbAX_KRGMask`, `XkbAllFilteredEventsMask`.
- **Dependencies**:
  - Includes protocol/type and server internals: `X11/extensions/XKBproto.h`, `xkbstr.h`, `xkbrules.h`, `inputstr.h`, `events.h`, later `xkbfile.h`.
  - Uses X server core types (`DeviceIntPtr`, `ClientPtr`, `OsTimerPtr`, `Atom`, `WindowPtr`, etc.).
- **Integration role**:
  - Bridges key input pipeline to XKB semantics (`XkbProcessKeyboardEvent`, `XkbHandleActions`, AccessX filtering).
  - Connects XKB state changes to protocol events (`XkbSend*Notify`, LED update APIs).
  - Connects config/rules/keymap compilation and DDX loading (`XkbDDXLoadKeymapByNames`, `XkbCompileKeymap*`).
- **Risks**:
  - Heavy macro wrapping and stateful process-input hook logic can break invariants if misused.
  - Many raw pointers/timers/manual allocation APIs imply lifetime/order hazards.
  - Mixed DIX/DDX responsibilities in one interface increases coupling.
- **Study notes**:
  - Trace lifecycle: `XkbInitPrivates` -> `XkbSetExtension` -> event processing -> notification emission.
  - Focus on `XkbSrvInfoRec` fields for runtime behavior (repeat, slow keys, mouse keys, timers).
  - Audit callers of wrap/unwrap macros for freeze/enqueue invariants.

---

## `sources/graphics/xserver/include/xkbstr.h`

- **Purpose**: Canonical XKB data model/types header shared across client/server code paths for keyboard description, actions, controls, maps, indicators, names, and change tracking.
- **Important symbols/config**:
  - Core state/type structs: `XkbStateRec`, `XkbModsRec`, `XkbKeyTypeRec`, `XkbControlsRec`, `XkbServerMapRec`, `XkbClientMapRec`, `XkbDescRec`.
  - Action union and variants: `XkbAction` + `XkbModAction`, `XkbGroupAction`, `XkbPtrAction`, etc.
  - Change tracking: `XkbMapChangesRec`, `XkbControlsChangesRec`, `XkbIndicatorChangesRec`, `XkbNameChangesRec`, `XkbChangesRec`.
  - Numerous accessor/packing macros (`XkbKeySymEntry`, `XkbKeyActionEntry`, `Xkb2CharsToInt`, group-info helpers).
  - Notable FIXME comments around signed/width encoding fields and one macro bug note (`XkbSARedirectSetVMods` comment).
- **Dependencies**:
  - Includes `X11/Xdefs.h`, `X11/extensions/XKB.h`.
  - Relies on Xlib/X server scalar and atom/key symbol types.
- **Integration role**:
  - Structural backbone consumed by `xkbsrv.h` APIs and protocol conversion code.
  - Encodes both runtime keyboard state and declarative keymap components (types/symbols/compat/geometry).
- **Risks**:
  - Packed-byte fields and conversion macros are endian/signedness sensitive.
  - Macro-heavy field access can hide bounds assumptions (`key_acts`, symbol offsets).
  - Documented FIXME areas indicate historical technical debt.
- **Study notes**:
  - Build a map of `XkbDescRec` ownership (`ctrls/server/map/indicators/names/compat/geom`) before reading alloc/free paths.
  - Validate all key-indexed macro usage against `min_key_code/max_key_code`.
  - Treat `XkbAction` decoding as protocol ABI-critical.

---

## `sources/graphics/xserver/include/xorg-config.h.meson.in`

- **Purpose**: Internal-only Meson template for generated `xorg-config.h` used when building Xorg server/DDX internals.
- **Important symbols/config**:
  - Build identity/version: `XORGSERVER`, `XORG_VERSION_CURRENT`, `__XSERVERNAME__`, `__VENDORDWEBSUPPORT__`.
  - Paths/defaults: config/module/library/log/XDG state macros.
  - Feature toggles: DRI/DRI2, platform/console/backend capabilities, libdrm/libpciaccess, modesetting, fallback input driver.
- **Dependencies**:
  - Includes generated `dix-config.h` and `xkb-config.h`.
  - Values are Meson-substituted via `#mesondefine`.
- **Integration role**:
  - Central compile-time switchboard for server-internal code and DDX components.
- **Risks**:
  - Mis-set Meson options change ABI/behavior at compile time without runtime guardrails.
  - Platform-specific defines can silently diverge across distros/targets.
- **Study notes**:
  - Compare generated header in build dir against this template to understand active feature matrix.
  - Track overlap vs exported SDK header (`xorg-server.h`).

---

## `sources/graphics/xserver/include/xorg-server.h.meson.in`

- **Purpose**: Meson template for installed SDK header exposed to external modules/drivers; exports selected server build capabilities.
- **Important symbols/config**:
  - Extension feature macros: `RANDR`, `RENDER`, `XINPUT`, `GLXEXT`, `DRI2/3`, `PRESENT`, `XTEST`, etc.
  - Environment/build traits: `X_BYTE_ORDER`, `_XSERVER64`, `XSERVER_PLATFORM_BUS`, `XSERVER_LIBPCIACCESS`.
  - Guard to prevent misuse during server-internal build: `#ifdef HAVE_XORG_CONFIG_H` error.
- **Dependencies**:
  - No direct includes beyond own guards/macros; relies on generated defines from Meson config stage.
- **Integration role**:
  - Contract header for out-of-tree modules to compile against exactly what the server exports.
- **Risks**:
  - Drift between this exported surface and internal config can break third-party modules.
  - Duplicate/overlapping knobs with internal headers require synchronization discipline.
- **Study notes**:
  - When debugging module build issues, inspect this generated header first for missing capability macros.
  - Keep in sync policy with `xorg-config.h` is explicitly documented in comments.

---

## `sources/graphics/xserver/include/xserver-properties.h`

- **Purpose**: String constants for server-managed X input/device properties and standard labels (atoms/property names).
- **Important symbols/config**:
  - Core properties: `XI_PROP_ENABLED`, `XI_PROP_XTEST_DEVICE`, `XI_PROP_PRODUCT_ID`, `XI_PROP_TRANSFORM`, `XI_PROP_DEVICE_NODE`.
  - Pointer accel property names (`ACCEL_PROP_*`), axis label property and canonical axis names, button label property and canonical button names.
  - Float atom type name: `XATOM_FLOAT`.
- **Dependencies**:
  - No includes; pure macro string catalog consumed by property/atom handling code.
- **Integration role**:
  - Provides stable shared naming so server, drivers, and clients refer to identical property/label atoms.
- **Risks**:
  - Renaming strings is effectively protocol/user-space API breakage.
  - Large fixed label catalog may lag newer kernel/input semantics if not maintained.
- **Study notes**:
  - Cross-reference with XI2 property handlers to see which are mandatory vs optional.
  - Useful anchor when mapping `xinput list-props` output back to server code paths.

---

## `sources/graphics/xserver/include/xwayland-config.h.meson.in`

- **Purpose**: Meson template for Xwayland-specific build feature defines.
- **Important symbols/config**:
  - `XWL_HAS_GLAMOR`, `XWL_HAS_LIBDECOR`, `XWL_HAS_XWAYLAND_EXTENSION`, `XWL_HAS_EI`, `XWL_HAS_EI_PORTAL`.
- **Dependencies**:
  - Includes `dix-config.h`; values set by Meson.
- **Integration role**:
  - Compile-time feature gates for Xwayland codepaths (rendering stack, decor integration, input emulation/portal).
- **Risks**:
  - Feature mismatch vs runtime environment (e.g., compiled in/out) can surprise packaging/testing.
- **Study notes**:
  - Check generated header in target build to confirm exactly which optional Xwayland paths are active.

---

## `sources/graphics/xserver/include/xwin-config.h.meson.in`

- **Purpose**: Meson template for Windows/Cygwin XWin DDX compile-time configuration.
- **Important symbols/config**:
  - `HAS_WINSOCK`, `HAS_DEVWINDOWS`, `ENABLE_DEBUG`, `DEFAULT_LOGDIR`, `RELOCATE_PROJECTROOT`.
- **Dependencies**:
  - Includes `dix-config.h`; Meson-defined toggles.
- **Integration role**:
  - Encapsulates platform-specific switches for XWin backend behavior and diagnostics.
- **Risks**:
  - Wrong defaults for relocation/logging/network stack can cause platform-specific startup/runtime failures.
- **Study notes**:
  - Validate generated config against target deployment model (portable vs installed, debug vs production).

