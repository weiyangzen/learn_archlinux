# Research: sources/graphics/xserver/xkb/xkb.c

Source group: `group-022533-afd3264e78e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/xkb/xkb.c`

**Purpose**
- Main server-side implementation of the XKB extension request handlers in Xorg’s DIX layer.
- Parses XKB protocol requests, validates input, applies keyboard/map/indicator/geometry changes, and serializes replies/events.

**Important symbols and configuration**
- Globals: `XkbEventBase`, `XkbErrorBase`, `XkbReqCode`, `XkbKeyboardErrorCode`, `xkbDebugFlags`, `xkbDebugCtrls`, `RT_XKBCLIENT`.
- Dispatch/registration: `ProcXkbDispatch`, `XkbExtensionInit`, `XkbClientGone`.
- Validation macros/helpers: `CHK_*` macros, `_XkbCheckRequestBounds`, `_XkbSetMapCheckLength`.
- Major request handlers: `ProcXkbUseExtension`, `ProcXkbGet/SetMap`, `ProcXkbGet/SetCompatMap`, `ProcXkbGet/SetNames`, `ProcXkbGet/SetGeometry`, `ProcXkbGet/SetDeviceInfo`, `ProcXkbGetKbdByName`, indicator/state/control handlers.
- Internal two-phase apply patterns: dry-run/check then apply (`_XkbSetMapChecks` + `_XkbSetMap`, `_XkbSetCompatMap(..., dryRun)`, `_XkbCreateIndicatorMap(..., dryRun)`).

**Dependencies**
- X11 protocol headers (`X.h`, `Xproto.h`, `XI.h`, `XKMformat.h`) and X server internals (`inputstr.h`, `xkbsrv.h`, `xace.h`, extension init/types).
- Relies heavily on XKB core utilities: `Xkb*` alloc/resize/update/send functions, action recomputation, indicator update pipeline.
- Security/access via `XaceHookDeviceAccess` and `XaceHookServerAccess`.
- Uses global device graph (`inputInfo.devices`, master/slave relationships).

**Integration role**
- Central control point for XKB wire protocol in server runtime.
- Bridges client requests to per-device keymap/state mutation, including propagation from core keyboard to related slave/master devices.
- Emits protocol replies and XKB notifications (`State`, `Controls`, `Names`, `Compat`, `NewKeyboard`, `ExtensionDeviceNotify`) so clients stay synchronized.

**Risks and sharp edges**
- Very pointer-arithmetic heavy wire parsing; correctness depends on strict bound checks and length accounting.
- Endianness handling is pervasive; some checks swap request fields in-place during validation, so check/apply order matters.
- Complex multi-device propagation can lead to partial-application behavior by design (some loops intentionally ignore later per-device failures after initial checks).
- Memory churn in large map/geometry updates (`calloc/reallocarray/free`) makes allocation-failure paths important.
- Notable maintainability hazard: duplicated/legacy logic and dense macros obscure control flow; easy to regress with small edits.

**Study notes**
- Read by flow, not by function count: init/dispatch -> per-op handler -> check helpers -> set helpers -> notification side effects.
- For `SetMap`, trace: `_XkbSetMapCheckLength` -> `_XkbSetMapChecks` -> `_XkbSetMap` -> recompute/actions/notifications.
- For name/geometry paths, focus on atom validation (`ValidAtom`) and counted-string parsing (`_GetCountedString`, `XkbWriteCountedString`).
- For device-wide behavior, track `deviceSpec` handling (`XkbUseCoreKbd`, `XkbUseCorePtr`) and master/slave fan-out logic.

