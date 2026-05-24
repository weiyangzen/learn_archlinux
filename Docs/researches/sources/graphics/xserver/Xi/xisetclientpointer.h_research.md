# Research: sources/graphics/xserver/Xi/xisetclientpointer.h

Source group: `group-022335-7140cf2e5124`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/Xi/xiproperty.c`
- **Purpose:** Full XI device-property engine: create/read/update/delete properties, emit property events, run property handlers, and serve both XI1 (`X*DeviceProperty`) and XI2 (`XI*Property`) protocol requests.
- **Important symbols/config:** `dev_properties[]` (server-known atoms cache), `XIGetKnownProperty`, `XIResetProperties`, `XIRegisterPropertyHandler`/`XIUnregisterPropertyHandler`, `XIChangeDeviceProperty`, `XIGetDeviceProperty`, `XIDeleteDeviceProperty`, `XIPropToInt`, `XIPropToFloat`, `send_property_event`.
- **Dependencies:** DIX core (`dixLookupDevice`, `ValidAtom`, request macros), XI protocol structs (`XIproto.h`, `XI2proto.h`), event dispatch (`SendEventToAllWindows`, `GetEventFilter`), byte-swap helpers, atom subsystem (`MakeAtom`), device internals (`inputstr.h`).
- **Integration role:** Central bridge between driver/internal property state and external protocol clients; handlers allow subsystems/drivers to validate or lazily refresh property values.
- **Risks:** two-phase handler callbacks ignore non-checkonly failures by design (can hide runtime update failures); delete-on-`GetProperty(delete=1)` path manually unlinks property (careful with handler expectations); global `XIPropHandlerID` assumes single-threaded server model.
- **Study notes:** Compare with `randr/rrproperty.c` lineage; track property lifecycle via `XIPropertyCreated/Modified/Deleted` events; verify format/length math (`format >> 3`, offset in 4-byte units).

## `sources/graphics/xserver/Xi/xiproperty.h`
- **Purpose:** Public interface for XI property request handlers and swap reply/request entry points.
- **Important symbols/config:** Declares XI1 and XI2 proc/sproc/srep functions plus `XIResetProperties`.
- **Dependencies:** Depends on protocol reply structs (`xListDevicePropertiesReply`, `xXIGetPropertyReply`, etc.) being visible from including translation units.
- **Integration role:** Wiring contract used by extension dispatcher tables.
- **Risks:** Header only; mismatch risk if protocol structs/signatures drift.
- **Study notes:** Map each declaration to implementation in `xiproperty.c` to understand dispatch flow.

## `sources/graphics/xserver/Xi/xiquerydevice.c`
- **Purpose:** Implements `XIQueryDevice` reply construction, including per-device class serialization (button/key/valuator/scroll/touch/gesture).
- **Important symbols/config:** `ProcXIQueryDevice`, `ShouldSkipDevice`, `SizeDeviceInfo`, `ListDeviceInfo`, `ListDeviceClasses`, `GetDeviceUse`, class writers/swappers, `ShouldListGestureInfo` (XI 2.4 gate for gesture class).
- **Dependencies:** Device model (`inputstr.h`), XKB state, access control (`XaceHookDeviceAccess`), per-client XI version private (`XIClientPrivateKey`), protocol structs (`XI2proto.h`).
- **Integration role:** Main capability/introspection endpoint for XI2 clients; used heavily by toolkits/libinput consumers to discover device classes and current state.
- **Risks:** size accounting must exactly match serialized writes; gesture-class compatibility hack depends on accurate client version tracking; unknown scroll type logs bug and may leave partially meaningful data.
- **Study notes:** Follow two-pass pattern: compute total size then serialize; inspect access-dependent state suppression (`DixReadAccess` controls whether current button/valuator state is exposed).

## `sources/graphics/xserver/Xi/xiquerydevice.h`
- **Purpose:** Declarations for `XIQueryDevice` handlers and reusable class serialization helpers.
- **Important symbols/config:** Exposes `SizeDeviceClasses`, `ListDeviceClasses`, `ListButtonInfo`, `ListValuatorInfo`, etc.
- **Dependencies:** `XI2proto.h` class struct types.
- **Integration role:** Shared API for query-device implementation and potential reuse in nearby XI code.
- **Risks:** API surface includes low-level packers; callers must provide correctly sized buffers.
- **Study notes:** Pair with `xiquerydevice.c` for exact length units (bytes vs 4-byte words).

## `sources/graphics/xserver/Xi/xiquerypointer.c`
- **Purpose:** Implements `XIQueryPointer`: reports pointer position, child window, modifier/group state, and pressed button mask for a given XI device.
- **Important symbols/config:** `ProcXIQueryPointer`, XI2.2 behavior gate (`have_xi22`), `SRepXIQueryPointer`.
- **Dependencies:** device/window lookup, sprite/cursor state, XKB keyboard state, optional PANORAMIX adjustments, XI client version private.
- **Integration role:** Runtime pointer-state query endpoint for XI2 clients.
- **Risks:** button reply mask fixed to 256 bits (protocol-era limit); emulated touch-button behavior differs pre/post XI2.2 and can surprise mixed-version clients; strict device eligibility checks can return `BadDevice` for attached-slave keyboard/non-pointer contexts.
- **Study notes:** Check how `same_screen`, `child`, and fixed-point conversions (`fp1616`) are derived from sprite coordinates.

## `sources/graphics/xserver/Xi/xiquerypointer.h`
- **Purpose:** Minimal declarations for XIQueryPointer proc/sproc/srep handlers.
- **Important symbols/config:** `SProcXIQueryPointer`, `ProcXIQueryPointer`, `SRepXIQueryPointer`.
- **Dependencies:** Requires XI2 reply struct visibility in includers.
- **Integration role:** Dispatcher linkage.
- **Risks:** None beyond signature drift.
- **Study notes:** Legacy-style comment placeholders in params indicate old X server header style.

## `sources/graphics/xserver/Xi/xiqueryversion.c`
- **Purpose:** Negotiates XI2 version per client (`XIQueryVersion`) and stores negotiated values in client private state.
- **Important symbols/config:** `ProcXIQueryVersion`, `XIVersion` global, `version_compare`, special >=2.2 compatibility logic.
- **Dependencies:** XI client private (`XIClientPrivateKey`), extension version global from `getvers.c`.
- **Integration role:** Gatekeeper for all later XI2 feature behavior (e.g., gesture/class compatibility in other files).
- **Risks:** Stateful negotiation semantics are nontrivial; repeated calls with conflicting versions can yield `BadValue` depending on previous history.
- **Study notes:** Key rule: once both sides are >=2.2, server preserves backward compatibility promise and tracks highest requested internally.

## `sources/graphics/xserver/Xi/xiqueryversion.h`
- **Purpose:** Declarations for XIQueryVersion request/reply handlers.
- **Important symbols/config:** `SProcXIQueryVersion`, `ProcXIQueryVersion`, `SRepXIQueryVersion`.
- **Dependencies:** `XI2proto.h` reply type.
- **Integration role:** Extension dispatch interface.
- **Risks:** Header-only.
- **Study notes:** Include guard naming aligns with feature (`QUERYVERSION_H`).

## `sources/graphics/xserver/Xi/xiselectev.c`
- **Purpose:** Implements `XISelectEvents`/`XIGetSelectedEvents`; validates masks, enforces policy constraints, installs masks on windows, and returns selected masks.
- **Important symbols/config:** `check_for_touch_selection_conflicts`, `XICheckInvalidMaskBits`, `ProcXISelectEvents`, `ProcXIGetSelectedEvents`, `SRepXIGetSelectedEvents`.
- **Dependencies:** window input mask structures (`OtherInputMasks`, `InputClients`), XI mask helpers (`xi2mask_*`), access checks (`dixLookup*`, `Xace` indirectly), event constants from `XI2proto.h`.
- **Integration role:** Core subscription control plane for XI2 event delivery.
- **Risks:** complex validation matrix (raw events root-only, hierarchy event restrictions, all-or-nothing touch/gesture triplets) is easy to regress; exclusivity rule for touch/gesture has known edge case when floating device attachment changes (commented TODO).
- **Study notes:** Read validation pass vs apply pass separately; `XIAllDevices`/`XIAllMasterDevices` use dummy device ids when setting masks.

## `sources/graphics/xserver/Xi/xiselectev.h`
- **Purpose:** Declarations for select/get-selected XI2 event handlers.
- **Important symbols/config:** `ProcXISelectEvents`, `ProcXIGetSelectedEvents`, swapped variants and reply swapper.
- **Dependencies:** XI2 reply struct types.
- **Integration role:** Dispatch table contract.
- **Risks:** None beyond declaration sync.
- **Study notes:** Guard macro name and closing comment differ slightly stylistically (`XISELECTEVENTS_H` vs `_XISELECTEVENTS_H_`).

## `sources/graphics/xserver/Xi/xisetclientpointer.c`
- **Purpose:** Implements `XISetClientPointer`: assigns which master pointer a target client uses for ambiguous core requests.
- **Important symbols/config:** `ProcXISetClientPointer`, master-device enforcement, `SetClientPointer`.
- **Dependencies:** device lookup/access (`DixManageAccess`), client lookup by XID owner (`dixLookupClient`), master pairing helpers.
- **Integration role:** Per-client routing control in multi-pointer environments.
- **Risks:** only master devices accepted; callers providing wrong XID for target client get `BadWindow` path, which can be confusing.
- **Study notes:** Device is normalized to its master pointer (`GetMaster(..., MASTER_POINTER)`) even if a master keyboard id was passed.

## `sources/graphics/xserver/Xi/xisetclientpointer.h`
- **Purpose:** Declarations for XISetClientPointer proc/sproc.
- **Important symbols/config:** `SProcXISetClientPointer`, `ProcXISetClientPointer`.
- **Dependencies:** client types from server headers.
- **Integration role:** Dispatcher linkage.
- **Risks:** Header-only.
- **Study notes:** Legacy parameter comments only.

## `sources/graphics/xserver/Xi/xisetdevfocus.c`
- **Purpose:** Implements XI2 per-device focus set/get (`XISetFocus`, `XIGetFocus`).
- **Important symbols/config:** `ProcXISetFocus`, `ProcXIGetFocus`, `SetInputFocus`, focus special values mapping (`None`, `PointerRoot`, `FollowKeyboard`).
- **Dependencies:** device focus capability (`dev->focus`), access controls (`DixSetFocusAccess`/`DixGetFocusAccess`), window focus sentinels.
- **Integration role:** Device-specific keyboard/focus control for XI2.
- **Risks:** returns `BadDevice` for devices lacking focus class; correctness depends on shared core focus machinery behavior.
- **Study notes:** Set path always uses `RevertToParent`; get path translates internal sentinel windows to protocol constants.

## `sources/graphics/xserver/Xi/xisetdevfocus.h`
- **Purpose:** Declarations for XI set/get focus and reply swap handler.
- **Important symbols/config:** `ProcXISetFocus`, `ProcXIGetFocus`, `SRepXIGetFocus`.
- **Dependencies:** XI2 focus reply struct visibility.
- **Integration role:** Dispatch contract.
- **Risks:** None beyond signature maintenance.
- **Study notes:** Straightforward companion to `xisetdevfocus.c`.

## `sources/graphics/xserver/Xi/xiwarppointer.c`
- **Purpose:** Implements `XIWarpPointer`: moves an XI pointer device to a new location with optional source-region and destination-window constraints.
- **Important symbols/config:** `ProcXIWarpPointer`, source-region validation, screen bounds/physLimits confinement, shape confinement, `NewCurrentScreen`, `miPointerUpdateSprite`.
- **Dependencies:** device/window lookup, sprite/screen internals, pointer confinement helpers, optional screen callbacks (`CursorWarpedTo`).
- **Integration role:** Programmatic pointer repositioning for XI devices.
- **Risks:** explicit TODOs/FIXMEs: incomplete PanoramiX parity and missing generated event parity with core `XWarpPointer`; subtle coordinate clipping and region checks can produce no-op success.
- **Study notes:** fixed-point request coords are converted to integer pixels early; function updates `pDev->last.valuators` to avoid next-motion jump.

## `sources/graphics/xserver/Xi/xiwarppointer.h`
- **Purpose:** Declarations for XIWarpPointer proc/sproc handlers.
- **Important symbols/config:** `SProcXIWarpPointer`, `ProcXIWarpPointer`.
- **Dependencies:** client/server core types.
- **Integration role:** Request dispatch exposure.
- **Risks:** Header-only.
- **Study notes:** Minimal wrapper; all behavior is in `xiwarppointer.c`.

